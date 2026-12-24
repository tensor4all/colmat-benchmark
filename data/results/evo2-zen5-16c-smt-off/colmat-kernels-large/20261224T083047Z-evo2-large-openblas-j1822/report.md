# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T08:40:14.572893Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.17%, worst 322.13% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 45 of 348 engine cells exceed 5% and carry `!`; median within-process relative SD 0.63%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.93536 ± 0.0108907 (W 0.00948693) | 32.3753 ± 0.348318 (W 0.426625) | - | 🔵 colmat 11.03× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 7.12452 ± 0.0282923 (W 0.0200306) | 15.3515 ± 0.699208 (W 4.64957) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.29021 ± 0.0112281 (W 0.0578264) | 84.211 ± 3.89569 (W 9.20852) | - | 🔵 colmat 10.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1 [api-inclusive]` | 18.5928 ± 0.183772 (W 0.0741116) | 34.7369 ± 0.0767037 (W 4.16225) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.251362 ± 0.00101007 (W 0.00173168) | 0.553782 ± 0.00830343 (W 0.0139163) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.410107 ± 0.00188062 (W 0.00202975) | 0.421126 ± 0.0144684 (W 0.0140102) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.201443 ± 0.00032078 (W 0.00136026) | 0.544423 ± 0.0149755 (W 0.0244147) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.415297 ± 0.00392635 (W 0.00217238) | 0.377608 ± 0.008609 (W 0.0190682) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.670968 ± 0.00473916 (W 0.00325848) | 2.16903 ± 0.0399508 (W 0.0635202) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.63752 ± 0.00445716 (W 0.00547027) | 1.87632 ± 0.00992284 (W 0.0384388) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.709997 ± 0.00172494 (W 0.00260065) | 2.18645 ± 0.0161541 (W 0.0495831) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.61912 ± 0.00542742 (W 0.00473152) | 1.38486 ± 0.0484708 (W 0.044313) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.55918 ± 0.0114741 (W 0.00585243) | 3.23821 ± 0.0192508 (W 0.400771) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.16722 ± 0.0987891 (W 0.00861642) | 5.87201 ± 0.00443708 (W 0.0529377) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 3.74067 ± 0.0072953 (W 0.0100269) | 6.28609 ± 0.0850214 (W 1.33426) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 5.74002 ± 0.271642 (W 0.0534893) | 14.0589 ± 0.0738209 (W 0.0657243) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.091958 ± 0.000491732 (W 0.000764732) | 0.296271 ± 0.00574505 (W 0.0350898) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.109026 ± 0.00124809 (W 0.000322988) | 0.193034 ± 0.00110469 (W 0.0147631) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083098 ± 0.000316128 (W 0.000399928) | 0.30916 ± 0.0265045 (W 0.0276421) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.103987 ± 0.00183303 (W 0.000759719) | 0.181104 ± 0.0217455 (W 0.0222538) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.279501 ± 0.000661567 (W 0.00149709) | 0.804414 ± 0.0135438 (W 0.0356502) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.375388 ± 0.00185766 (W 0.00138183) | 0.64541 ± 0.00598132 (W 0.0292544) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.270061 ± 0.000742226 (W 0.00185664) | 0.857793 ± 0.0231765 (W 0.0408055) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.434046 ± 0.000653937 (W 0.00146614) | 0.592181 ± 0.0105908 (W 0.0291303) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.82053 ± 0.0133559 (W 0.0092761) | 25.8655 ± 1.0946 (W 3.94393) | - | 🔵 colmat 9.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 4.63169 ± 0.0578988 (W 0.0600174) | 14.6246 ± 1.54023 (W 0.628915) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 8.49164 ± 0.0677766 (W 0.0787581) | 62.185 ± 0.752807 (W 4.06691) | - | 🔵 colmat 7.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 12.7498 ± 0.027036 (W 0.0729389) | 33.7362 ± 0.23227 (W 6.60222) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.196733 ± 0.000542808 (W 0.00092233) | 0.549212 ± 0.0141161 (W 0.00855795) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.246792 ± 0.00157121 (W 0.00148467) | 0.353589 ± 0.0146906 (W 0.0155674) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.199744 ± 0.00181811 (W 0.00151776) | 0.554392 ± 0.00660572 (W 0.0173292) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.416807 ± 0.00199328 (W 0.0015408) | 0.373608 ± 0.0250263 (W 0.0200118) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.649689 ± 0.00164369 (W 0.00155459) | 2.16036 ± 0.0326492 (W 0.062816) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.62134 ± 0.0055974 (W 0.0031897) | 1.6663 ± 0.0279578 (W 0.0600986) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.690958 ± 0.00318177 (W 0.00274987) | 2.14773 ± 0.0405834 (W 0.0409155) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.60308 ± 0.00573837 (W 0.00336184) | 1.31228 ± 0.0305121 (W 0.0605195) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.57687 ± 0.00498497 (W 0.0036249) | 6.02374 ± 0.0551868 (W 0.136727) | 3.13908 ± 0.00986716 (W 0.00939786) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 5.82265 ± 0.0228242 (W 0.0156606) | 6.60213 ± 0.0957999 (W 3.55376) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 6.52641 ± 0.00716724 (W 0.0195166) | 13.3161 ± 0.0744601 (W 4.1969) | 7.11719 ± 0.0132146 (W 0.0110234) | 🔵 colmat 2.04× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 15.1444 ± 0.315922 (W 0.0595939) | 15.1493 ± 0.191472 (W 0.226617) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.152835 ± 0.00120061 (W 0.00162567) | 0.31953 ± 0.01482 (W 0.0148251) | 0.218953 ± 0.00121198 (W 0.00146501) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.356149 ± 0.00197299 (W 0.00167268) | 0.393517 ± 0.0142216 (W 0.0117303) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.161425 ± 0.00115336 (W 0.0005999) | 0.354599 ± 0.018089 (W 0.0206107) | 0.222723 ± 0.000262107 (W 0.00180537) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.360159 ± 0.00193992 (W 0.00321029) | 0.380848 ± 0.0231615 (W 0.0137892) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.568132 ± 0.00214784 (W 0.00268822) | 1.24247 ± 0.01497 (W 0.0202078) | 0.816394 ± 0.00152935 (W 0.00411243) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `lu/n511/b1 [api-inclusive]` | 1.42095 ± 0.00282461 (W 0.0051999) | 1.83188 ± 0.0134147 (W 0.0275492) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.60353 ± 0.000570024 (W 0.00346214) | 1.29856 ± 0.0278338 (W 0.0428772) | 0.831974 ± 0.000338575 (W 0.00381788) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 1.39231 ± 0.00499159 (W 0.00252601) | 1.39977 ± 0.0182971 (W 0.360834) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.16783 ± 0.00764372 (W 0.00253257) | 1.58261 ± 0.00485336 (W 0.0257945) | 2.57148 ± 0.179644 (W 0.00897601) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 1.83627 ± 0.0054975 (W 0.0206838) | 1.95613 ± 0.0234059 (W 0.189025) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.11867 ± 0.0211415 (W 0.00554829) | 3.78362 ± 0.0049411 (W 0.0239685) | 5.26036 ± 0.162062 (W 0.0321579) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 4.72929 ± 0.0307577 (W 0.00807219) | 5.06173 ± 0.0226743 (W 0.0328123) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.083887 ± 0.000136504 (W 0.000481464) | 0.164715 ± 0.00181406 (W 0.00198052) | 0.167124 ± 0.000720805 (W 0.00200394) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.107166 ± 0.00037899 (W 0.000474311) | 0.191524 ± 0.00610547 (W 0.0122917) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.078807 ± 0.000307604 (W 0.000871103) | 0.163875 ± 0.00883722 (W 0.0168937) | 0.147186 ± 0.00105895 (W 0.00175158) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.101677 ± 0.000446158 (W 0.000490394) | 0.177854 ± 0.0051023 (W 0.0205014) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.284031 ± 0.00125431 (W 0.00225777) | 0.502225 ± 0.0125047 (W 0.0211927) | 0.556982 ± 0.0036101 (W 0.00250029) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.369199 ± 0.00318961 (W 0.00176644) | 0.646009 ± 0.0206403 (W 0.0145814) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.280441 ± 0.00102 (W 0.00269412) | 0.521894 ± 0.0108599 (W 0.0205212) | 0.560643 ± 0.00219782 (W 0.00231871) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.344759 ± 0.000601193 (W 0.00159222) | 0.585221 ± 0.00971295 (W 0.0342451) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.4611 ± 0.000665507 (W 0.0112724) | 5.30283 ± 0.0314733 (W 0.0818234) | 3.14422 ± 0.00621808 (W 0.00742775) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.16012 ± 0.00282504 (W 0.0446823) | 5.92135 ± 0.101148 (W 0.0936547) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.34361 ± 0.0158254 (W 0.0185489) | 12.017 ± 0.0572855 (W 0.132576) | 7.0636 ± 0.0612024 (W 0.0200368) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 8.35098 ± 0.0216758 (W 0.0107142) | 14.1468 ± 0.0216345 (W 0.122148) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.152645 ± 0.000227304 (W 0.000714369) | 0.294881 ± 0.0145065 (W 0.0126843) | 0.229523 ± 0.00211969 (W 0.00133081) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.190793 ± 0.000550037 (W 0.000816254) | 0.345649 ± 0.0147853 (W 0.00207166) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.156125 ± 0.000565184 (W 0.00133215) | 0.292521 ± 0.0022028 (W 0.00542636) | 0.229543 ± 0.0021887 (W 0.00196919) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.361198 ± 0.00218936 (W 0.00293092) | 0.32091 ± 0.00255246 (W 0.0183315) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.558032 ± 0.00128292 (W 0.00159409) | 1.1543 ± 0.0304636 (W 0.0334958) | 0.794875 ± 0.0109309 (W 0.00234488) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.41156 ± 0.00813257 (W 0.0034157) | 1.61025 ± 0.00845165 (W 0.0367819) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.575342 ± 0.00243893 (W 0.00328923) | 1.18462 ± 0.0163095 (W 0.0489869) | 0.809724 ± 0.00739603 (W 0.00420911) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 1.38052 ± 0.00208423 (W 0.00536045) | 1.27123 ± 0.0404362 (W 0.0579195) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 8.0508 ± 0.0248092 (W 0.023949) | 38.7601 ± 0.343745 (W 2.42027) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 16.0444 ± 0.0866529 (W 0.07211) | 20.7222 ± 0.950738 (W 0.660421) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 29.4545 ± 0.132158 (W 0.181739) | 87.9043 ± 0.457962 (W 6.94871) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 42.0152 ± 0.341514 (W 0.254534) | 70.6421 ± 4.46256 (W 0.60706) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.415127 ± 0.00141005 (W 0.00199546) | 0.715208 ± 0.00522085 (W 0.0143737) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.819084 ± 0.00302157 (W 0.00344182) | 0.733527 ± 0.00458555 (W 0.00988515) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.396407 ± 0.000737625 (W 0.00261071) | 0.708567 ± 0.00813365 (W 0.0161258) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.815684 ± 0.00242842 (W 0.00180879) | 0.63063 ± 0.0191688 (W 0.251122) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 1.42337 ± 0.00570568 (W 0.00308034) | 2.70162 ± 0.0235814 (W 0.0189245) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.21874 ± 0.0186819 (W 0.00839527) | 2.65098 ± 0.00777303 (W 0.580302) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.49399 ± 0.00279945 (W 0.00229861) | 2.75262 ± 0.0450858 (W 0.214957) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.15422 ± 0.0154617 (W 0.00534115) | 2.43853 ± 0.0250783 (W 0.0591309) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.35507 ± 0.0366743 (W 0.00726526) | 6.34581 ± 0.14548 (W 0.176968) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.3556 ± 0.031681 (W 0.10477) | 10.964 ± 20.0673 (W 0.323527) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 9.57936 ± 0.0480452 (W 0.0056023) | 14.3541 ± 0.428203 (W 0.290666) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 21.5007 ± 0.191097 (W 0.0369798) | 34.194 ± 1.32383 (W 0.118616) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.216603 ± 0.00114269 (W 0.00150268) | 0.798264 ± 0.0950741 (W 0.0765683) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.252752 ± 0.0050208 (W 0.00107658) | 0.422596 ± 0.00861106 (W 0.0104386) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.192184 ± 0.000532666 (W 0.000473585) | 0.797295 ± 0.093376 (W 0.121198) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.224433 ± 0.000560387 (W 0.00089807) | 0.381878 ± 0.00617561 (W 0.014259) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.697928 ± 0.00201873 (W 0.00253672) | 1.96092 ± 0.0987305 (W 0.221474) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.962349 ± 0.000692828 (W 0.00457079) | 1.20169 ± 0.0111193 (W 0.0172006) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.655619 ± 0.000297377 (W 0.00496412) | 1.97304 ± 0.134251 (W 0.205367) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.09915 ± 0.0812227 (W 0.0368837) | 1.11428 ± 0.00828805 (W 0.0244874) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 8.25022 ± 0.0378748 (W 0.0170275) | 30.7022 ± 0.429924 (W 0.275358) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 12.3729 ± 0.314925 (W 0.131131) | 21.3051 ± 0.616725 (W 0.6298) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 29.5528 ± 0.0497053 (W 0.182097) | 76.6458 ± 1.507 (W 13.7387) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 42.1285 ± 0.400141 (W 0.105015) | 71.015 ± 3.03999 (W 2.2675) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.356378 ± 0.0028602 (W 0.00196276) | 0.708268 ± 0.00699885 (W 0.0124891) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.809865 ± 0.0013405 (W 0.00393421) | 0.657759 ± 0.00785785 (W 0.0105353) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.385168 ± 0.00324043 (W 0.00180573) | 0.719267 ± 0.0136076 (W 0.0149459) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.811865 ± 0.00588193 (W 0.00240246) | 0.63308 ± 0.00637039 (W 0.00916731) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.3785 ± 0.000130692 (W 0.00418279) | 2.75348 ± 0.00177624 (W 0.0466561) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.06625 ± 0.00667004 (W 0.00496377) | 2.51242 ± 0.0128349 (W 0.173792) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.43677 ± 0.00183329 (W 0.00269053) | 2.73985 ± 0.0195357 (W 0.0304058) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.13721 ± 0.0238258 (W 0.00377769) | 2.383 ± 0.0184231 (W 0.0298204) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.79962 ± 0.0156652 (W 0.00728676) | 10.3294 ± 0.121321 (W 0.0775342) | 6.7957 ± 0.0137486 (W 0.0144817) | 🔵 colmat 1.52× faster than `faer` | · |  |
| `lu/n1024/b1 [api-inclusive]` | 14.437 ± 0.0138005 (W 0.0361885) | 11.7149 ± 0.11305 (W 0.329822) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 20.7222 ± 0.0239457 (W 0.142193) | 27.103 ± 0.197525 (W 0.209872) | 20.5047 ± 0.0254467 (W 0.0293059) | 🔵 colmat 1.31× faster than `faer` | · |  |
| `lu/n1536/b1 [api-inclusive]` | 39.098 ± 0.834141 (W 0.155928) | 50.1634 ± 0.626762 (W 0.687091) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.325699 ± 0.00230112 (W 0.0014415) | 0.579531 ± 0.00368828 (W 0.00868127) | 0.418347 ± 0.00186693 (W 0.00199825) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.756706 ± 0.00241117 (W 0.00177324) | 0.731267 ± 0.0012554 (W 0.00813336) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.340069 ± 0.000342101 (W 0.00144134) | 0.561753 ± 0.00660016 (W 0.00990973) | 0.422156 ± 0.00149474 (W 0.00257265) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `lu/n257/b1 [api-inclusive]` | 0.753086 ± 0.00111906 (W 0.0020675) | 0.62504 ± 0.00167852 (W 0.0082688) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.30657 ± 0.00256823 (W 0.00207171) | 2.19 ± 0.00685083 (W 0.0803198) | 1.32359 ± 0.00235918 (W 0.00356341) | 🔵 colmat 1.68× faster than `faer` | · |  |
| `lu/n511/b1 [api-inclusive]` | 2.96073 ± 0.00993483 (W 0.00608105) | 2.6403 ± 0.0280115 (W 0.0681866) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.35225 ± 0.00551877 (W 0.00342317) | 2.16851 ± 0.0191142 (W 0.0315058) | 1.33675 ± 0.00106354 (W 0.00361892) | 🔵 colmat 1.60× faster than `faer` | · |  |
| `lu/n513/b1 [api-inclusive]` | 2.89326 ± 0.00765571 (W 0.0054299) | 2.42953 ± 0.0322093 (W 0.0367288) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.3777 ± 0.0299039 (W 0.00592078) | 3.93258 ± 0.0403364 (W 0.037836) | 4.56761 ± 0.0421938 (W 0.00580711) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 4.50344 ± 0.0066845 (W 0.00819954) | 4.7414 ± 0.0415857 (W 0.0604973) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 9.74193 ± 0.124602 (W 0.0103705) | 10.8008 ± 0.0202583 (W 0.124267) | 13.1186 ± 0.0375845 (W 0.00857648) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 19.7526 ± 0.251044 (W 0.0316234) | 23.1287 ± 0.302421 (W 0.120888) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.209373 ± 0.00193161 (W 0.00115823) | 0.351389 ± 0.00308676 (W 0.0127517) | 0.395717 ± 0.00138767 (W 0.00114685) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.254882 ± 0.00242135 (W 0.00112511) | 0.421157 ± 0.0065808 (W 0.0175561) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.188404 ± 0.0017053 (W 0.00101871) | 0.340129 ± 0.00555863 (W 0.0196005) | 0.249912 ± 0.000534072 (W 0.00163062) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.225093 ± 0.00061441 (W 0.00166449) | 0.381498 ± 0.00472311 (W 0.0071702) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.693608 ± 0.000930448 (W 0.00178728) | 1.01484 ± 0.0157131 (W 0.034927) | 1.0831 ± 0.00205029 (W 0.00490686) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.854382 ± 0.00159195 (W 0.00160956) | 1.21511 ± 0.0426667 (W 0.0402781) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.65316 ± 0.00304091 (W 0.00244415) | 0.962679 ± 0.0271319 (W 0.0371271) | 0.93324 ± 0.000270062 (W 0.00182707) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.970929 ± 0.00791557 (W 0.00267841) | 1.10977 ± 0.00864326 (W 0.0157905) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.77783 ± 0.0231984 (W 0.0146498) | 10.1524 ± 0.186471 (W 0.076158) | 6.89492 ± 0.039161 (W 0.0147329) | 🔵 colmat 1.50× faster than `faer` | · |  |
| `solve/n1024/b1 [api-inclusive]` | 8.56122 ± 3.03576 (W 0.0328158) | 11.5049 ± 0.13533 (W 0.0494687) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 20.8275 ± 0.0223236 (W 0.0241908) | 26.7284 ± 0.148941 (W 0.30189) | 21.1025 ± 0.00695498 (W 0.0173303) | 🔵 colmat 1.28× faster than `faer` | · |  |
| `solve/n1536/b1 [api-inclusive]` | 38.9749 ± 0.52409 (W 0.0713764) | 50.0413 ± 0.33525 (W 0.485061) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.318199 ± 0.00161236 (W 0.00166483) | 0.565242 ± 0.00564899 (W 0.0103785) | 0.418396 ± 0.00355421 (W 0.00170239) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.743547 ± 0.00550757 (W 0.00305019) | 0.65561 ± 0.00278824 (W 0.00891432) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.33082 ± 6.50641e-05 (W 0.00144905) | 0.565742 ± 0.00805649 (W 0.0112708) | 0.422776 ± 0.00262513 (W 0.00174696) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.750516 ± 0.00300245 (W 0.00166453) | 0.613021 ± 0.0136269 (W 0.0075563) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.27031 ± 0.00174187 (W 0.00236444) | 2.18252 ± 0.00311431 (W 0.0195082) | 1.33498 ± 0.00847361 (W 0.00343443) | 🔵 colmat 1.72× faster than `faer` | · |  |
| `solve/n511/b1 [api-inclusive]` | 2.78677 ± 0.0347952 (W 0.00688948) | 2.50463 ± 0.01045 (W 0.174937) | - | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.31083 ± 0.00203281 (W 0.00231335) | 2.18142 ± 0.00846016 (W 0.0358508) | 1.33016 ± 0.00236979 (W 0.00711966) | 🔵 colmat 1.66× faster than `faer` | · |  |
| `solve/n513/b1 [api-inclusive]` | 2.87471 ± 0.00847186 (W 0.00654138) | 2.41328 ± 0.0174476 (W 0.0315403) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.14954 ± 0.00606026 (W 0.00903041) | 3.14503 ± 1.88628 (W 0.0105701) | 3.76403 ± 0.00951208 (W 0.0057462) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 11.3069 ± 0.0431995 (W 0.0351831) | 11.3441 ± 0.0165866 (W 0.0198357) | 12.4428 ± 0.032365 (W 0.00839332) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.15131 ± 0.00626282 (W 0.00821648) | 3.14624 ± 0.00817375 (W 0.007472) | 3.75774 ± 0.00306911 (W 0.00717113) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 11.2956 ± 0.0330164 (W 0.0343999) | 11.3264 ± 0.000740419 (W 0.0180615) | 12.4065 ± 0.0380524 (W 0.00601558) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0353 ± 0.0130306 (W 0.00969863) | 12.0129 ± 0.0190064 (W 0.0145857) | 15.2384 ± 0.0589816 (W 0.0201104) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 40.7382 ± 0.0901829 (W 0.0228535) | 40.6028 ± 0.0639982 (W 0.0375817) | 50.1362 ± 0.0522991 (W 0.0228863) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0223 ± 0.0074337 (W 0.00842779) | 12.0244 ± 0.018704 (W 0.00500774) | 15.2211 ± 0.0497428 (W 0.010011) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 40.7103 ± 0.0691112 (W 0.00869659) | 40.7293 ± 0.121743 (W 0.00881315) | 50.0338 ± 0.212905 (W 0.0206632) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `e4281748f93b36864cf97828614d5fed12713b7e`
- toolkit commit: `ec01be2a6729722109f117e8b645999f044fb1a8`
- measured binary SHA-256: `89123f55053aee3ac55ed3eda3857f324e8158e43f64253be7d2264030e08d99`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p14.23/large-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p14.23/large-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p14.23/large-openblas/extern/upstream-faer --label evo2-large-openblas-j1822 --reps 5 --aa 3 --prime-ms 250 --regimes linalg-boundary,linalg-large,gemm-large --no-publish --threads 8`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261224T083047Z-evo2-large-openblas-j1822/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2940375.132 kHz, median 2969271.0 kHz; max 53 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 420 sample(s))  **WARNING: run0-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (22 sample(s) across 7 cell(s); recorded; run kept).**
</details>

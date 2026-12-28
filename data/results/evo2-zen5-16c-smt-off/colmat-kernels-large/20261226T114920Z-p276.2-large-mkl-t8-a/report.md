# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T12:18:19.088367Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.98%, worst 37.30% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 28 of 332 engine cells exceed 5% and carry `!`; median within-process relative SD 0.39%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.927 ± 0.084781 (W 0.00615372) | 32.0331 ± 1.10924 (W 0.295017) | - | 🔵 colmat 10.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 7.16753 ± 0.0734785 (W 0.0432751) | 14.8415 ± 0.120288 (W 0.105819) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 8.04309 ± 0.0516459 (W 0.0712565) | 76.5369 ± 0.318849 (W 1.43896) | - | 🔵 colmat 9.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 18.819 ± 0.362001 (W 0.105545) | 34.7974 ± 0.114899 (W 0.151815) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 11.4249 ± 0.103794 (W 0.014509) | 42.3617 ± 0.0750146 (W 0.066394) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 15.6163 ± 0.0586213 (W 0.0397681) | 41.5534 ± 0.0523326 (W 0.0387068) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 35.6007 ± 0.102652 (W 0.0623232) | 103.227 ± 0.13349 (W 0.151034) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 46.9268 ± 0.0393523 (W 0.119096) | 102.16 ± 0.266611 (W 0.184948) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.67049 ± 0.0216241 (W 0.00357387) | 3.41186 ± 0.020997 (W 0.0363048) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.17453 ± 0.0067433 (W 0.0492716) | 5.87348 ± 0.0107419 (W 0.0335631) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.91161 ± 0.00676482 (W 0.00436002) | 6.73138 ± 0.0360426 (W 0.124377) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 5.73512 ± 0.0448591 (W 0.0328132) | 14.0514 ± 0.185414 (W 0.0715267) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.045199 ± 7.60723e-05 (W 0.000306723) | 0.057429 ± 0.00258474 (W 0.000636051) | 0.088507 ± 0.00814108 (W 0.000579638) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1536/b1` | 0.092508 ± 0.00608893 (W 0.00165204) | 0.089958 ± 0.00547126 (W 0.00532944) | 0.160984 ± 0.000799881 (W 0.00128141) | · | 🔵 colmat 1.74× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.79376 ± 0.00452943 (W 0.0116265) | 26.6071 ± 0.638818 (W 0.358969) | - | 🔵 colmat 9.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 4.5984 ± 0.0143139 (W 0.0203118) | 14.2635 ± 0.0800432 (W 0.0668514) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 8.27812 ± 0.152792 (W 0.0502006) | 64.5788 ± 0.235132 (W 0.324712) | - | 🔵 colmat 7.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 12.6505 ± 0.019894 (W 0.0236562) | 33.9301 ± 0.692587 (W 0.148237) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.68045 ± 0.0296195 (W 0.010322) | 51.8239 ± 0.0798621 (W 0.132491) | - | 🔵 colmat 11.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 13.6455 ± 0.0101364 (W 0.0567837) | 120.262 ± 0.429102 (W 0.475321) | - | 🔵 colmat 8.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 10.2597 ± 0.215186 (W 0.0126875) | 58.5241 ± 0.455862 (W 0.133506) | - | 🔵 colmat 5.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 15.538 ± 0.0733688 (W 0.192485) | 26.8348 ± 1.95806 (W 1.34352) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 35.8028 ± 0.93523 (W 0.206496) | 145.169 ± 0.214199 (W 0.840353) | - | 🔵 colmat 4.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 44.1334 ± 0.2519 (W 0.0925173) | 68.6433 ± 2.229 (W 5.6338) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 62.8651 ± 4.65525 (W 0.104681) | 120.315 ± 5.63714 (W 0.155546) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 56.5894 ± 1.15331 (W 0.35593) | 123.265 ± 2.14572 (W 1.30002) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 144.292 ± 0.40402 (W 0.360979) | 289.462 ± 2.87518 (W 0.259626) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 150.004 ± 0.0468094 (W 0.281742) | 297.574 ± 1.16983 (W 0.8158) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 89.7744 ± 0.599198 (W 0.095386) | 151.202 ± 4.56789 (W 0.278857) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 103.626 ± 0.199317 (W 0.217895) | 165.752 ± 1.26304 (W 2.39472) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 233.652 ± 0.23231 (W 0.187642) | 378.608 ± 0.492515 (W 0.45117) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 264.838 ± 0.290171 (W 0.60127) | 406.874 ± 2.47335 (W 4.34051) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 23.4122 ± 0.234072 (W 0.0495552) | 60.5831 ± 1.24835 (W 0.235158) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 28.0484 ± 0.134608 (W 0.264515) | 61.4578 ± 0.383993 (W 0.457028) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 64.4729 ± 0.231058 (W 0.0997407) | 148.1 ± 0.384909 (W 0.403251) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 75.1922 ± 0.154694 (W 0.237844) | 158.075 ± 0.569597 (W 0.828513) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.60741 ± 0.0214545 (W 0.00846818) | 6.01827 ± 0.0102892 (W 0.0742499) | 3.47622 ± 0.00655657 (W 0.0154049) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 5.72963 ± 0.0726644 (W 0.0452387) | 6.37154 ± 0.0187928 (W 0.0724894) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 6.53495 ± 0.0129501 (W 0.0150717) | 13.3329 ± 0.083789 (W 0.0980926) | 10.2752 ± 0.017603 (W 0.0195922) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |
| `lu/n1536/b1 [api-inclusive]` | 15.2333 ± 0.161906 (W 0.0436891) | 15.272 ± 0.0817361 (W 0.0899784) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 12.4478 ± 0.0730546 (W 0.0143494) | 35.1905 ± 0.876671 (W 0.0364158) | 550.908 ± 0.332785 (W 0.119989) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 44.26× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 14.1999 ± 0.058321 (W 0.0144898) | 33.83 ± 0.651512 (W 0.0361899) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 38.8886 ± 0.101735 (W 0.0210932) | 85.2184 ± 0.189512 (W 0.124175) | 1842.38 ± 1.23936 (W 0.80444) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 47.38× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 42.2394 ± 0.197022 (W 0.0812521) | 81.5814 ± 0.273045 (W 0.22434) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.20962 ± 0.00449098 (W 0.00466569) | 1.78856 ± 0.147065 (W 0.0368981) | 2.30428 ± 0.0114373 (W 0.0230082) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 1.83618 ± 0.00347778 (W 0.0111489) | 1.95798 ± 0.0695008 (W 0.0276124) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 3.26587 ± 0.0219053 (W 0.00502424) | 4.19292 ± 0.00158783 (W 0.0377355) | 5.51588 ± 0.0219835 (W 0.0281933) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 4.79959 ± 0.0577433 (W 0.0131432) | 5.05328 ± 0.0174596 (W 0.049848) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.058689 ± 0.000565005 (W 0.000299797) | 0.061868 ± 0.000567127 (W 0.000514733) | 0.090087 ± 0.00896319 (W 0.000528926) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1536/b1` | 0.099627 ± 0.000292973 (W 0.00070321) | 0.109727 ± 0.000239166 (W 0.000474165) | 0.184115 ± 0.0147477 (W 0.00103302) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.46192 ± 0.00266261 (W 0.0131126) | 5.50507 ± 0.0192922 (W 0.0634969) | 3.44789 ± 0.0145239 (W 0.00839419) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.15088 ± 0.00318861 (W 0.00962562) | 5.94054 ± 0.0804753 (W 0.0620034) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.38393 ± 0.0328656 (W 0.0161997) | 12.3443 ± 0.0589435 (W 0.0296897) | 10.3879 ± 0.0234796 (W 0.0135119) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 8.31241 ± 0.0028339 (W 0.018321) | 14.3301 ± 0.053786 (W 0.117855) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.34979 ± 0.00564812 (W 0.00904411) | 10.0668 ± 0.0552817 (W 0.0725279) | 7.98086 ± 0.00636293 (W 0.0125567) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 12.0997 ± 0.0881889 (W 0.0110165) | 26.7316 ± 0.219734 (W 0.239316) | 21.4044 ± 0.176059 (W 0.211159) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 8.83429 ± 0.0285699 (W 0.0819869) | 16.8991 ± 0.140397 (W 0.166422) | 20.0525 ± 1.8359 (W 0.0445934) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 13.8862 ± 0.0529694 (W 0.0284084) | 17.8123 ± 0.13238 (W 0.146362) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 25.6907 ± 0.172511 (W 0.0178489) | 45.9824 ± 0.208033 (W 0.402556) | 54.1843 ± 0.220978 (W 0.231996) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 39.6625 ± 0.234946 (W 0.106179) | 52.9733 ± 4.43405 (W 1.36451) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 44.6654 ± 0.0749796 (W 0.0973944) | 111.267 ± 2.99893 (W 0.153886) | 69.7746 ± 2.13969 (W 0.212916) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 44.7892 ± 0.0912985 (W 0.0562603) | 110.757 ± 2.61862 (W 0.110024) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 122.787 ± 0.425727 (W 0.555185) | 270.547 ± 0.57786 (W 0.111099) | 170.982 ± 2.66952 (W 2.44674) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 127.221 ± 0.390921 (W 0.729737) | 277.977 ± 0.475268 (W 0.424727) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 81.4544 ± 0.070775 (W 0.138175) | 143.546 ± 3.01722 (W 0.274508) | 169.329 ± 2.93932 (W 0.922496) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 95.5515 ± 0.153214 (W 0.388411) | 156.294 ± 2.6861 (W 1.98993) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 215.205 ± 0.239897 (W 0.21591) | 357.569 ± 1.58806 (W 0.729781) | 403.998 ± 3.58806 (W 1.55095) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 246.123 ± 0.967406 (W 0.433844) | 385.689 ± 3.8681 (W 3.82279) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 22.7282 ± 0.2341 (W 0.0545021) | 56.9621 ± 0.0473067 (W 0.185938) | 51.0197 ± 0.578181 (W 0.153771) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 27.3609 ± 0.143005 (W 0.201075) | 57.3504 ± 0.198475 (W 0.354735) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 63.5035 ± 0.0531932 (W 0.0928043) | 138.646 ± 0.891349 (W 0.241599) | 134.534 ± 0.142303 (W 0.203423) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 73.8359 ± 0.326951 (W 0.407531) | 149.673 ± 0.313776 (W 0.59585) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 8.1653 ± 0.0443201 (W 0.01714) | 38.1555 ± 7.81189 (W 0.725088) | - | 🔵 colmat 4.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 16.8248 ± 0.118395 (W 0.0249576) | 20.394 ± 0.182698 (W 0.144587) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 29.5455 ± 0.15843 (W 0.206858) | 86.786 ± 0.330296 (W 0.750461) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 42.3627 ± 0.361883 (W 0.25435) | 71.4406 ± 0.610037 (W 0.360489) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 26.1381 ± 0.13567 (W 0.0426854) | 61.2089 ± 0.801558 (W 0.0974088) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 34.3446 ± 0.0131526 (W 0.114076) | 64.996 ± 7.49058 (W 0.91729) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 119.189 ± 0.237004 (W 0.585538) | 180.093 ± 4.55506 (W 0.591127) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 124.161 ± 0.793641 (W 0.67205) | 198.071 ± 4.4124 (W 3.02221) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.36541 ± 0.00284427 (W 0.00634758) | 6.2548 ± 0.0819788 (W 0.164943) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.32007 ± 0.0405548 (W 0.0477873) | 9.41658 ± 1.36115 (W 0.194618) | - | 🔵 colmat 1.77× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 9.55977 ± 0.0337177 (W 0.00759901) | 14.3589 ± 0.0310281 (W 0.41783) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 21.8156 ± 0.205584 (W 0.0449387) | 33.0377 ± 0.130051 (W 1.00331) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.084928 ± 0.00152874 (W 0.000531922) | 0.098967 ± 0.00692993 (W 0.001198) | 0.246742 ± 0.000413413 (W 0.00109551) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.95 of the difference) | 🔵 colmat 2.91× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.156685 ± 0.00169438 (W 0.00171486) | 0.227293 ± 0.00761572 (W 0.0016476) | 0.609271 ± 0.0132656 (W 0.00348563) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.89× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 8.0666 ± 0.0374858 (W 0.0333204) | 31.1333 ± 0.108079 (W 0.27677) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 12.2715 ± 0.140384 (W 0.0351276) | 24.6352 ± 1.11675 (W 0.0650008) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 29.6216 ± 0.118267 (W 0.159609) | 74.5329 ± 0.15259 (W 0.650955) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 42.4055 ± 0.290591 (W 0.0853178) | 70.7524 ± 1.70534 (W 0.867687) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 13.6197 ± 0.196016 (W 0.0324508) | 59.0427 ± 0.113921 (W 0.286225) | - | 🔵 colmat 4.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 48.7835 ± 0.135243 (W 0.208421) | 143.172 ± 0.99115 (W 1.38188) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 29.7266 ± 1.61198 (W 0.191531) | 80.9383 ± 0.740371 (W 0.597115) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 42.3396 ± 0.747003 (W 0.313495) | 61.7949 ± 2.49274 (W 3.10483) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 98.8129 ± 0.926521 (W 0.866615) | 215.283 ± 1.31723 (W 2.21891) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 120.969 ± 0.973974 (W 0.358827) | 182.903 ± 2.39537 (W 2.22909) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 95.1954 ± 0.496806 (W 0.657429) | 157.708 ± 2.69541 (W 0.291814) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1024/b1 [api-inclusive]` | 95.2755 ± 1.28888 (W 0.0943182) | 155.871 ± 1.10065 (W 0.801941) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 331.252 ± 3.58688 (W 1.31179) | 463.047 ± 1.25912 (W 0.785051) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 340.991 ± 2.0089 (W 1.13433) | 476.238 ± 1.45661 (W 2.87565) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 152.676 ± 1.01863 (W 0.147297) | 222.166 ± 1.69242 (W 0.644328) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 180.871 ± 0.610662 (W 0.592029) | 244.586 ± 1.82411 (W 3.29724) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 500.686 ± 5.22386 (W 0.496661) | 653.59 ± 3.67095 (W 2.39995) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 560.181 ± 2.62091 (W 2.44262) | 721.063 ± 5.05305 (W 4.55036) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 53.0428 ± 0.0658459 (W 0.134564) | 100.05 ± 0.204917 (W 0.416563) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 60.6333 ± 0.0750735 (W 0.161872) | 106.893 ± 0.577611 (W 0.399225) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 165.253 ± 0.165246 (W 0.296095) | 265.059 ± 0.947057 (W 3.35136) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 188.535 ± 0.786223 (W 0.678167) | 290.273 ± 1.77859 (W 1.78198) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.88543 ± 0.0212028 (W 0.00671635) | 10.3392 ± 0.0731478 (W 0.0707824) | 13.5003 ± 0.0454607 (W 0.0109815) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 14.9632 ± 0.0932404 (W 0.0100373) | 11.7973 ± 0.00916345 (W 0.122709) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 20.7303 ± 0.0623533 (W 0.0505198) | 27.162 ± 0.0670307 (W 0.229154) | 43.2612 ± 0.546097 (W 0.149336) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `lu/n1536/b1 [api-inclusive]` | 39.1898 ± 0.283936 (W 0.293649) | 51.0729 ± 0.0974607 (W 0.312182) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 27.1604 ± 0.134579 (W 0.0232735) | 53.5484 ± 1.26257 (W 0.177391) | 377.825 ± 2.71062 (W 0.369606) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 13.91× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 32.307 ± 0.0254044 (W 0.0611707) | 53.0699 ± 0.682758 (W 0.109947) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 113.494 ± 0.667194 (W 0.551795) | 163.647 ± 2.69295 (W 0.409445) | 1782.15 ± 28.7789 (W 1.97125) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 15.70× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 119.555 ± 0.573026 (W 1.13836) | 177.709 ± 2.03862 (W 1.46029) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.35938 ± 0.0250746 (W 0.00735711) | 4.04041 ± 0.0341393 (W 0.0785632) | 6.56319 ± 0.0232313 (W 0.0193164) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 4.50299 ± 0.0396764 (W 0.0117715) | 4.74279 ± 0.0195392 (W 0.0505762) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 9.70379 ± 0.036731 (W 0.0100226) | 10.7629 ± 0.113477 (W 0.101431) | 22.1571 ± 0.0055679 (W 0.0265483) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 19.9272 ± 0.214028 (W 0.0381632) | 23.1825 ± 0.0257116 (W 0.105926) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.094837 ± 0.00160215 (W 0.000337669) | 0.105077 ± 0.000298161 (W 0.000992224) | 0.256352 ± 0.00159177 (W 0.00103361) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.186424 ± 0.00277168 (W 0.00135988) | 0.223243 ± 0.00480763 (W 0.00198082) | 0.628321 ± 0.00617168 (W 0.00329062) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.84591 ± 0.00699437 (W 0.0136183) | 10.2122 ± 0.025363 (W 0.0658834) | 13.2347 ± 0.0234437 (W 0.0136502) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 8.62026 ± 0.0279916 (W 0.0085997) | 11.5485 ± 0.00589358 (W 0.0371953) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 20.9642 ± 0.0227157 (W 0.0276959) | 26.9692 ± 0.128524 (W 0.278808) | 42.6364 ± 0.578239 (W 0.159351) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 39.236 ± 0.279398 (W 0.162752) | 50.6933 ± 0.17062 (W 0.407562) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 12.599 ± 0.0651567 (W 0.0147603) | 22.9411 ± 0.215582 (W 0.221322) | 26.4165 ± 0.0244268 (W 0.0376142) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 39.2728 ± 0.0384886 (W 0.0831529) | 61.6347 ± 0.957756 (W 1.50302) | 81.3904 ± 0.203953 (W 0.590382) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 27.3533 ± 0.228302 (W 0.0301268) | 44.5704 ± 0.299916 (W 0.57592) | 62.1261 ± 0.174349 (W 0.124195) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `qr/n1024/b1 [api-inclusive]` | 39.2965 ± 0.156901 (W 0.143578) | 50.0342 ± 1.51746 (W 4.41115) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 89.8951 ± 0.28205 (W 0.107612) | 127.795 ± 0.567 (W 1.23364) | 203.038 ± 1.46759 (W 0.654862) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 115.358 ± 0.510562 (W 0.118633) | 161.607 ± 1.76021 (W 2.21068) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 83.9575 ± 0.611497 (W 0.0920455) | 148.103 ± 0.522577 (W 0.0791744) | 172.777 ± 0.338276 (W 0.245005) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 84.3997 ± 0.389625 (W 0.36491) | 146.867 ± 0.322803 (W 0.0990748) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 308.478 ± 1.10661 (W 1.69249) | 443.121 ± 0.537457 (W 0.958089) | 502.18 ± 0.327956 (W 0.572657) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 320.246 ± 0.318422 (W 1.06341) | 458.444 ± 1.33068 (W 1.35244) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 144.175 ± 0.256856 (W 0.108528) | 210.713 ± 1.17044 (W 0.402888) | 332.404 ± 1.06013 (W 0.982611) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 173.312 ± 0.460598 (W 0.391918) | 235.653 ± 1.23873 (W 2.86083) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 482.712 ± 1.07203 (W 1.24789) | 632.151 ± 2.68634 (W 2.34613) | 944.556 ± 7.98997 (W 3.83711) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 541.216 ± 0.929264 (W 2.05928) | 697.456 ± 1.88085 (W 5.16191) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 52.0505 ± 0.118306 (W 0.0793663) | 96.0376 ± 0.29745 (W 0.485653) | 125.521 ± 1.23881 (W 0.261466) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 59.3867 ± 0.21282 (W 0.234565) | 103.32 ± 0.240555 (W 0.238126) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 162.199 ± 0.319338 (W 0.199001) | 255.556 ± 2.19141 (W 1.34737) | 375.983 ± 0.381695 (W 0.401288) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 186.076 ± 0.282451 (W 0.301274) | 281.891 ± 0.646214 (W 1.72726) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `06905cbfb8cbace247b71dbe9541ba58997b2c1e`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `89f5f42fce535eca1a5f8158d5c798253dc5882342ae5c6c4c500bdc923fd0fd`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-large-mkl-t8-a --regimes linalg-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T114920Z-p276.2-large-mkl-t8-a/`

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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2906562.976 kHz, median 2969100.0 kHz; max 53.375 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 6635 sample(s))  **WARNING: run0-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (513 sample(s) across 3 cell(s); recorded; run kept).**
</details>

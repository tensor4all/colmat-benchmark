# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T11:32:25.097199Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.81%, worst 47.76% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 30 of 332 engine cells exceed 5% and carry `!`; median within-process relative SD 0.24%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 4.4128 ± 0.00469927 (W 0.00938903) | 39.7646 ± 1.11939 (W 1.3079) | - | 🔵 colmat 9.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 8.39011 ± 0.0262987 (W 0.0136242) | 16.0727 ± 1.22729 (W 0.0910721) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 13.8973 ± 0.0999529 (W 0.0884533) | 97.5404 ± 1.45605 (W 2.86822) | - | 🔵 colmat 7.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 24.1551 ± 0.0620078 (W 0.159852) | 38.368 ± 0.212314 (W 0.162429) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 20.6507 ± 0.144527 (W 0.0285547) | 53.7827 ± 1.62676 (W 0.0761674) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 24.501 ± 0.0158836 (W 0.0854376) | 54.0447 ± 2.42085 (W 1.06329) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 65.893 ± 0.774745 (W 0.0954139) | 137.035 ± 0.293555 (W 0.0584087) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 76.5132 ± 0.228 (W 0.131621) | 129.825 ± 0.584826 (W 0.283576) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.65373 ± 0.0446578 (W 0.00390578) | 4.37509 ± 0.0804752 (W 0.200435) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.7987 ± 0.0451439 (W 0.00523289) | 6.52303 ± 0.113465 (W 0.0476533) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 6.9988 ± 0.0301207 (W 0.0112779) | 9.5943 ± 0.0672403 (W 0.201859) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 7.89362 ± 0.0111557 (W 0.0185007) | 16.249 ± 0.0522467 (W 0.090876) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.054168 ± 0.00207893 (W 0.000682795) | 0.060618 ± 0.00108611 (W 0.00058981) | 0.075147 ± 0.000389205 (W 8.88611e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.117287 ± 0.00241094 (W 0.000819809) | 0.111987 ± 0.00664609 (W 0.00716039) | 0.160895 ± 0.000250067 (W 0.00100679) | · | 🔵 colmat 1.37× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 4.2134 ± 0.018033 (W 0.0133775) | 29.4255 ± 0.39194 (W 0.461596) | - | 🔵 colmat 6.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 5.72342 ± 0.0274994 (W 0.0293238) | 15.1959 ± 0.017956 (W 0.0944866) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 13.1933 ± 0.055855 (W 0.0575483) | 75.2271 ± 0.457766 (W 2.4605) | - | 🔵 colmat 5.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 16.6847 ± 0.0757722 (W 0.0473197) | 37.4816 ± 0.0864408 (W 0.0871079) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 8.40143 ± 0.00583222 (W 0.00829587) | 53.3195 ± 0.313647 (W 0.426685) | - | 🔵 colmat 6.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 25.3235 ± 0.233698 (W 0.0566081) | 126.815 ± 0.271636 (W 1.03177) | - | 🔵 colmat 5.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 18.3103 ± 0.82329 (W 0.0165997) | 62.4303 ± 0.695077 (W 0.0955731) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 22.056 ± 0.0518986 (W 0.0180301) | 30.3366 ± 1.55288 (W 0.0306527) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 60.2245 ± 0.173602 (W 0.168498) | 162.372 ± 1.18261 (W 1.20835) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 65.4525 ± 0.242026 (W 0.24111) | 84.2089 ± 2.70402 (W 0.879281) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 73.4167 ± 0.121854 (W 1.53244) | 136.645 ± 10.5179 (W 0.0703802) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 73.4218 ± 1.60903 (W 1.49054) | 136.568 ± 1.29966 (W 0.16217) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 201.725 ± 0.141182 (W 0.38017) | 349.128 ± 0.298007 (W 0.2691) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 205.984 ± 0.417331 (W 0.408159) | 356.019 ± 1.29481 (W 0.8952) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 117.584 ± 0.066228 (W 0.117168) | 174.145 ± 9.72037 (W 0.207641) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 132.572 ± 1.62026 (W 0.340362) | 188.422 ± 5.48027 (W 2.49492) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1536/b1` | 330.497 ± 2.53478 (W 0.250366) | 458.99 ± 3.77894 (W 0.501385) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 367.221 ± 1.52646 (W 0.669353) | 485.926 ± 1.30558 (W 3.1194) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 35.1765 ± 0.0672647 (W 0.0639097) | 69.4367 ± 0.100382 (W 0.116801) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 40.0268 ± 0.38218 (W 0.168016) | 69.5784 ± 0.373199 (W 0.177989) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 105.367 ± 0.294153 (W 0.191487) | 180.771 ± 0.555265 (W 0.320749) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 115.23 ± 0.809025 (W 0.379409) | 193.597 ± 0.430723 (W 0.927774) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.75777 ± 0.00793651 (W 0.00763462) | 6.89409 ± 0.0550716 (W 0.103819) | 5.6976 ± 0.0406799 (W 0.0136466) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 7.09344 ± 0.055854 (W 0.0140876) | 7.27503 ± 0.0242412 (W 0.104586) | - | · | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 10.4871 ± 0.0692718 (W 0.0310084) | 16.9118 ± 0.0940929 (W 0.15293) | 17.7028 ± 0.00369653 (W 0.024939) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `lu/n1536/b1 [api-inclusive]` | 19.8426 ± 0.0946628 (W 0.0390051) | 18.5904 ± 0.036746 (W 0.127587) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 22.7378 ± 0.0986236 (W 0.0407288) | 44.3631 ± 1.10461 (W 0.0614235) | 552.184 ± 0.369032 (W 0.321377) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 24.28× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 23.2177 ± 0.0215814 (W 0.0275587) | 40.6878 ± 1.37076 (W 0.0570458) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 73.524 ± 0.214806 (W 0.0577151) | 119.127 ± 0.173252 (W 0.147919) | 1841.35 ± 4.8052 (W 0.8783) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 25.04× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 71.7622 ± 0.629481 (W 0.200983) | 109.851 ± 0.199413 (W 0.145954) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.91601 ± 0.00835561 (W 0.00256821) | 2.40655 ± 0.0281217 (W 0.0579727) | 3.99279 ± 0.168929 (W 0.0136082) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.44472 ± 0.0429754 (W 0.0217395) | 2.53694 ± 0.0277318 (W 0.0465787) | - | · | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.68781 ± 0.0211424 (W 0.00729643) | 6.60008 ± 0.0737132 (W 0.044799) | 10.8318 ± 0.0431937 (W 0.0116193) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 6.87059 ± 0.0120653 (W 0.00802158) | 7.29009 ± 0.0617145 (W 0.0813256) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.068978 ± 0.000243311 (W 0.000738188) | 0.066508 ± 0.00234103 (W 0.00101535) | 0.075438 ± 3.95011e-05 (W 0.000236969) | · | 🔵 colmat 1.09× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.123086 ± 0.000795885 (W 0.00129254) | 0.130356 ± 0.0046573 (W 0.00112691) | 0.161215 ± 0.00117053 (W 0.000797107) | · | 🔵 colmat 1.31× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.58487 ± 0.00681179 (W 0.00716145) | 6.40882 ± 0.0466126 (W 0.117539) | 5.70656 ± 0.00571106 (W 0.00942067) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 6.69586 ± 0.00421312 (W 0.0111848) | 6.73975 ± 0.113353 (W 0.123023) | - | · | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 10.1728 ± 0.0219289 (W 0.0129338) | 15.7553 ± 0.0663727 (W 0.128026) | 17.6672 ± 0.0560085 (W 0.0270147) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 12.2339 ± 0.0357462 (W 0.0146032) | 17.7041 ± 0.11705 (W 0.16409) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 7.75884 ± 0.00522706 (W 0.00846794) | 9.83002 ± 0.0286044 (W 0.0198161) | 12.2424 ± 0.0136693 (W 0.0077759) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 22.3587 ± 0.295894 (W 0.0262929) | 28.1289 ± 0.260301 (W 0.0267079) | 38.7794 ± 0.238649 (W 0.20585) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 15.7178 ± 0.0758134 (W 0.0114269) | 17.732 ± 0.0177757 (W 0.0198659) | 35.0901 ± 0.567456 (W 0.0488337) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `qr/n1024/b1 [api-inclusive]` | 20.5766 ± 0.0261741 (W 0.0297862) | 23.1731 ± 0.949822 (W 0.0455075) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 48.047 ± 0.0990653 (W 0.192857) | 53.59 ± 0.639867 (W 0.0811802) | 105.674 ± 0.206233 (W 0.239854) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 61.2479 ± 0.276577 (W 0.193289) | 64.1879 ± 2.9977 (W 0.72622) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 60.1304 ± 0.114172 (W 0.0444025) | 127.813 ± 0.329019 (W 0.185509) | 85.0238 ± 0.306229 (W 0.0948312) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 60.3665 ± 0.129541 (W 0.0643751) | 128.254 ± 1.9522 (W 0.229055) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 179.458 ± 0.353139 (W 1.02268) | 329.669 ± 1.19492 (W 0.178445) | 225.439 ± 3.09743 (W 0.153488) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 184.362 ± 0.136131 (W 0.476609) | 334.041 ± 0.213879 (W 1.35919) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 109.331 ± 0.145253 (W 0.100042) | 165.739 ± 0.229923 (W 0.205244) | 211.295 ± 3.36484 (W 0.340391) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 124.137 ± 0.282553 (W 0.314256) | 183.525 ± 3.95852 (W 3.82562) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 311.56 ± 0.382484 (W 0.268607) | 439.627 ± 2.266 (W 0.446007) | 555.801 ± 2.0341 (W 1.70326) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 345.681 ± 0.57208 (W 0.477646) | 467.353 ± 0.902692 (W 3.45067) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 34.6775 ± 0.0336743 (W 0.0620842) | 65.9678 ± 0.188318 (W 0.153542) | 77.4983 ± 0.473447 (W 0.194041) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 39.5841 ± 0.270776 (W 0.238036) | 65.4725 ± 0.0965175 (W 0.151093) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 104.578 ± 0.112726 (W 0.157407) | 172.266 ± 0.152212 (W 0.276824) | 218.938 ± 0.139359 (W 0.223126) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 114.892 ± 0.399514 (W 0.541923) | 183.163 ± 0.580807 (W 0.825361) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 13.2571 ± 0.0522897 (W 0.0271314) | 51.1868 ± 0.51781 (W 1.57952) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 21.0343 ± 0.086119 (W 0.0456186) | 25.2454 ± 0.0904928 (W 0.193237) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 46.2758 ± 0.5764 (W 0.396504) | 120.643 ± 0.751821 (W 0.992998) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 57.0367 ± 0.371 (W 0.133186) | 90.2309 ± 2.40816 (W 0.614857) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 48.0138 ± 0.222304 (W 0.0551127) | 83.3839 ± 1.15527 (W 0.120739) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 55.4332 ± 0.111024 (W 0.101528) | 81.995 ± 0.107292 (W 0.247049) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 239.151 ± 0.65695 (W 1.09671) | 293.188 ± 1.7941 (W 0.961401) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 229.068 ± 1.13126 (W 0.966429) | 305.512 ± 3.85865 (W 2.0821) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.73036 ± 0.0318325 (W 0.00602709) | 9.72296 ± 0.136998 (W 0.249929) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 7.52641 ± 0.028649 (W 0.0595664) | 12.2301 ± 1.37885 (W 0.246291) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 17.742 ± 0.10965 (W 0.0203009) | 24.1238 ± 0.507575 (W 0.321363) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 29.0869 ± 0.139912 (W 0.131276) | 40.6857 ± 1.48018 (W 0.361539) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.106156 ± 0.00123302 (W 0.000867288) | 0.110296 ± 0.00362286 (W 0.000541342) | 0.248113 ± 0.000432828 (W 0.00112994) | · | 🔵 colmat 2.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.212124 ± 0.0113991 (W 0.00139197) | 0.290071 ± 0.0153361 (W 0.00283167) | 0.600722 ± 0.00385554 (W 0.00284057) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 13.1574 ± 0.0107776 (W 0.0348009) | 37.8504 ± 0.815079 (W 0.78793) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 16.4843 ± 0.0575557 (W 0.0645074) | 25.8435 ± 0.349088 (W 0.178233) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 46.4947 ± 0.108907 (W 0.385039) | 98.5987 ± 0.0834056 (W 0.448522) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 57.0299 ± 0.198439 (W 0.128198) | 87.6857 ± 1.6084 (W 0.50203) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 25.0599 ± 0.163009 (W 0.0412723) | 65.0834 ± 0.509806 (W 0.281575) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 84.8326 ± 0.225777 (W 0.413822) | 162.081 ± 0.164898 (W 0.25026) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 54.3561 ± 0.70703 (W 0.299159) | 94.0053 ± 0.443652 (W 0.977029) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 65.2816 ± 0.458628 (W 0.0746866) | 77.8095 ± 1.62757 (W 0.109862) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 181.489 ± 6.74139 (W 0.69428) | 259.386 ± 1.41775 (W 0.433164) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 199.611 ± 1.00807 (W 0.206519) | 231.553 ± 3.81245 (W 1.07198) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 138.566 ± 11.1704 (W 0.632166) | 206.437 ± 4.13339 (W 0.663699) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 138.843 ± 37.9613 (W 0.884165) | 206.067 ± 11.9489 (W 0.909349) | - | 🔵 colmat 1.48× faster than `faer` (marginal: spread 0.99 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 536.053 ± 2.1404 (W 2.38195) | 687.755 ± 3.21463 (W 1.71359) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 544.949 ± 1.9995 (W 3.37522) | 699.539 ± 1.77849 (W 2.68945) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 226.756 ± 0.153459 (W 0.225486) | 289.568 ± 2.05099 (W 1.29774) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 256.133 ± 0.380645 (W 0.643923) | 315.404 ± 2.02038 (W 2.80458) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 804.812 ± 3.28069 (W 0.751237) | 945.48 ± 1.19706 (W 1.55373) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 871.128 ± 2.27729 (W 4.83148) | 1013.82 ± 1.71848 (W 2.55619) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 90.472 ± 0.197902 (W 0.120073) | 130.226 ± 0.46224 (W 0.162997) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 97.7416 ± 0.0700598 (W 0.187101) | 137.554 ± 0.73189 (W 0.29214) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 292.594 ± 0.22174 (W 0.660204) | 374.072 ± 0.28417 (W 0.386843) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 316.676 ± 0.650047 (W 0.570579) | 401.008 ± 0.188301 (W 0.848691) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 11.1814 ± 0.00354216 (W 0.0198074) | 15.0773 ± 0.206507 (W 0.233927) | 24.7735 ± 0.0253302 (W 0.0176013) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 19.1458 ± 0.134041 (W 0.0356685) | 16.3359 ± 0.0731263 (W 0.258107) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 35.0288 ± 0.0297553 (W 0.0288) | 42.9689 ± 0.428027 (W 0.708425) | 77.8929 ± 1.00963 (W 0.074536) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `lu/n1536/b1 [api-inclusive]` | 53.5624 ± 0.252764 (W 0.159838) | 66.6682 ± 0.356324 (W 0.568473) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 50.7691 ± 0.13977 (W 0.0318008) | 75.2714 ± 0.54801 (W 0.0994799) | 378.65 ± 0.786339 (W 0.856933) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 7.46× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 53.9192 ± 0.0577047 (W 0.0537052) | 72.2431 ± 0.621141 (W 0.179489) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 232.294 ± 4.00876 (W 0.762165) | 275.836 ± 1.028 (W 0.665176) | 1724.11 ± 17.1808 (W 2.28575) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 7.42× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 226.008 ± 1.41897 (W 1.31426) | 282.384 ± 4.77931 (W 3.05389) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.63336 ± 0.0176786 (W 0.0105219) | 6.3844 ± 0.0909179 (W 0.10406) | 13.4545 ± 0.360164 (W 0.026075) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 6.70605 ± 0.0182492 (W 0.0193566) | 7.23267 ± 0.0973552 (W 0.103977) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 17.5968 ± 0.0439862 (W 0.0311403) | 19.0389 ± 0.242565 (W 0.322243) | 41.511 ± 0.0674303 (W 0.0803911) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 27.3119 ± 0.207511 (W 0.0399937) | 31.142 ± 0.148285 (W 0.212994) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.105107 ± 0.00218446 (W 0.000735955) | 0.113476 ± 0.000729395 (W 0.00124219) | 0.257032 ± 0.000261554 (W 0.00133833) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.234883 ± 0.00335692 (W 0.00230023) | 0.274092 ± 0.00093028 (W 0.00233988) | 0.614612 ± 0.0063429 (W 0.00289073) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 11.075 ± 0.00711248 (W 0.0158756) | 15.0407 ± 0.109863 (W 0.196047) | 22.1916 ± 0.0569165 (W 0.0193869) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 18.4217 ± 0.0519769 (W 0.029479) | 16.2124 ± 0.0795643 (W 0.225337) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 34.9963 ± 0.0136214 (W 0.0488235) | 42.2611 ± 0.167096 (W 0.429124) | 74.3357 ± 0.16837 (W 0.0520426) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 52.9938 ± 0.406471 (W 0.177973) | 66.5121 ± 0.156868 (W 0.607396) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 23.2919 ± 0.0511271 (W 0.0239683) | 26.304 ± 0.00425729 (W 0.0342052) | 46.0064 ± 0.364721 (W 0.0568666) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 72.5429 ± 0.303113 (W 0.130288) | 80.384 ± 0.206838 (W 0.0930839) | 153.515 ± 0.71484 (W 0.955438) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 51.1281 ± 0.0978352 (W 0.0657032) | 54.3929 ± 0.131952 (W 0.0667837) | 118.399 ± 0.0435481 (W 0.0443218) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `qr/n1024/b1 [api-inclusive]` | 63.2281 ± 0.534749 (W 0.231884) | 65.2428 ± 2.05985 (W 0.180534) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 166.2 ± 1.16353 (W 0.145024) | 173.374 ± 0.519513 (W 0.14871) | 379.577 ± 1.77363 (W 0.224542) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 194.437 ± 0.52599 (W 0.245446) | 208.112 ± 1.12573 (W 0.772774) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 126.776 ± 0.0677486 (W 0.0883992) | 197.811 ± 0.278517 (W 0.0648492) | 229.092 ± 0.63274 (W 0.166329) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 127.362 ± 0.30621 (W 0.42015) | 195.278 ± 0.231825 (W 0.274941) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 512.989 ± 0.731121 (W 1.77011) | 665.701 ± 1.24591 (W 0.677036) | 888.749 ± 1.81738 (W 0.700505) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 524.434 ± 2.30647 (W 1.41134) | 681.536 ± 1.47839 (W 2.27413) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 218.437 ± 0.199902 (W 0.240139) | 278.974 ± 1.84645 (W 0.169944) | 462.612 ± 13.893 (W 0.96479) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 248.794 ± 0.550447 (W 0.559111) | 305.227 ± 0.46249 (W 2.52525) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 786.712 ± 0.843508 (W 1.00003) | 930.229 ± 8.23245 (W 1.00132) | 1593 ± 16.3717 (W 1.79663) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 851.14 ± 2.21841 (W 2.96006) | 992.491 ± 0.885941 (W 3.72383) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 89.3135 ± 0.0629133 (W 0.0787034) | 127.086 ± 0.395258 (W 0.181019) | 205.345 ± 1.35825 (W 0.351678) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 97.2997 ± 0.130516 (W 0.210254) | 134.196 ± 0.0606628 (W 0.24087) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 288.841 ± 1.21923 (W 0.519824) | 364.534 ± 0.648588 (W 0.259132) | 644.319 ± 2.20901 (W 0.275025) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 313.082 ± 0.91887 (W 0.576345) | 391.968 ± 0.824946 (W 0.666967) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-large-mkl-t4-a --regimes linalg-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T104932Z-p276.2-large-mkl-t4-a/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2930561.4 kHz, median 2968194.0 kHz; max 50 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 9232 sample(s))  **WARNING: run0-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (514 sample(s) across 3 cell(s); recorded; run kept).**
</details>

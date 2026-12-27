# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T11:48:39.369200Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.61%, worst 25.59% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 23 of 688 engine cells exceed 5% and carry `!`; median within-process relative SD 0.24%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.15857 ± 0.0027191 (W 0.00734863) | 6.13973 ± 0.0112931 (W 0.00822444) | 13.8608 ± 0.0138201 (W 0.034697) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 21.792 ± 0.125815 (W 0.0113785) | 21.8363 ± 0.0673452 (W 0.00809171) | 41.8087 ± 0.0145984 (W 0.0434458) | · | 🔵 colmat 1.92× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.15159 ± 0.0292277 (W 0.00847421) | 6.15609 ± 0.0241273 (W 0.00459048) | 13.8472 ± 0.0288365 (W 0.012158) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 21.73 ± 0.0724244 (W 0.00966073) | 21.8002 ± 0.0511909 (W 0.0146002) | 41.8317 ± 0.0502983 (W 0.0325199) | · | 🔵 colmat 1.93× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.8006 ± 0.0141151 (W 0.0166366) | 23.8223 ± 0.0118747 (W 0.0247941) | 73.0159 ± 0.493779 (W 0.0725188) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 80.4682 ± 0.309137 (W 0.0410675) | 80.0838 ± 0.140101 (W 0.0414478) | 245.642 ± 0.403099 (W 0.233619) | · | 🔵 colmat 3.05× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.823 ± 0.0323427 (W 0.0126283) | 23.799 ± 0.0838008 (W 0.0164762) | 73.0223 ± 0.344547 (W 0.081016) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 80.253 ± 0.134215 (W 0.0501039) | 80.5271 ± 0.212826 (W 0.0201791) | 245.638 ± 0.46489 (W 0.176512) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.248823 ± 0.000998239 (W 0.00167767) | 0.521014 ± 0.00299903 (W 0.0113644) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.425316 ± 0.00234658 (W 0.00243471) | 0.407707 ± 0.00253246 (W 0.00860651) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.235333 ± 0.000367791 (W 0.00122767) | 0.536443 ± 0.0152622 (W 0.0100754) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.424837 ± 0.00105554 (W 0.00206145) | 0.362199 ± 0.00256299 (W 0.00381802) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.893961 ± 0.00393958 (W 0.00288987) | 2.06576 ± 0.0251538 (W 0.0307266) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.79267 ± 0.00647841 (W 0.00346769) | 1.92258 ± 0.013544 (W 0.0253725) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.961689 ± 0.00299998 (W 0.00201951) | 2.08619 ± 0.0267817 (W 0.027667) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.77856 ± 0.00118541 (W 0.00367344) | 1.42216 ± 0.0316368 (W 0.015088) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.701998 ± 0.00123068 (W 0.00296211) | 1.30419 ± 0.00608411 (W 0.00179279) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.882872 ± 0.00219554 (W 0.00283882) | 1.91233 ± 0.0992497 (W 0.00219766) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 0.723057 ± 0.0057387 (W 0.00340269) | 1.32305 ± 0.00326782 (W 0.00252713) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.896771 ± 0.00282934 (W 0.00327841) | 1.44158 ± 0.103193 (W 0.00318754) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 3.40133 ± 0.00769957 (W 0.00779828) | 6.04049 ± 0.0304521 (W 0.00663464) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.03027 ± 0.00765769 (W 0.00831919) | 9.87762 ± 0.105072 (W 0.0394639) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.48944 ± 0.00743583 (W 0.00376888) | 6.24231 ± 0.0412569 (W 0.00965627) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.08962 ± 0.0103754 (W 0.00535451) | 5.63813 ± 0.0303 (W 0.00751432) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.097257 ± 0.000491189 (W 0.000402778) | 0.336069 ± 0.0324465 (W 0.0417191) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.110466 ± 0.000797703 (W 0.000576759) | 0.200374 ± 0.00730772 (W 0.00910184) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.085057 ± 0.000357911 (W 0.000266984) | 0.387007 ± 0.0565063 (W 0.0419193) | - | 🔵 colmat 4.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.107287 ± 0.00048305 (W 0.00032802) | 0.182594 ± 0.00277298 (W 0.00470108) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.350649 ± 0.00172355 (W 0.00201349) | 0.992478 ± 0.082722 (W 0.0678279) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.448516 ± 0.0067471 (W 0.0018705) | 0.670298 ± 0.0235136 (W 0.0243392) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.33815 ± 0.001895 (W 0.00156776) | 0.980089 ± 0.0182125 (W 0.0372882) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.484825 ± 0.000987472 (W 0.00185644) | 0.601681 ± 0.00725712 (W 0.00912004) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00742 ± 6.65833e-05 (W 8.58732e-05) | 0.007609 ± 5.50757e-05 (W 5.61266e-05) | 0.00568 ± 3.78594e-05 (W 4.5653e-05) | · | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.0075 ± 5.02693e-05 (W 9.41658e-05) | 0.00769 ± 0 (W 4.48129e-05) | 0.00584 ± 4.04145e-05 (W 2.71698e-05) | · | 🔴 colmat 1.28× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.019559 ± 4.04145e-05 (W 9.72795e-05) | 0.026359 ± 0.000117189 (W 0.00130801) | 0.02284 ± 0.000528422 (W 0.000185656) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n513/b1` | 0.01845 ± 0.00013 (W 0.000208651) | 0.020079 ± 0.000308058 (W 0.000198575) | 0.021469 ± 0.000290827 (W 0.000184957) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.191374 ± 0.00132106 (W 0.000929263) | 0.494704 ± 0.0156496 (W 0.0106553) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.259392 ± 0.00235827 (W 0.00133882) | 0.368999 ± 0.00939632 (W 0.00902746) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.229812 ± 0.000922237 (W 0.00149557) | 0.504124 ± 0.00252179 (W 0.00938611) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.428926 ± 0.00281618 (W 0.00275423) | 0.34177 ± 0.00108751 (W 0.00651136) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.863582 ± 0.00703543 (W 0.00154825) | 2.01384 ± 0.0349349 (W 0.0423103) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.76245 ± 0.0100814 (W 0.00544409) | 1.69545 ± 0.00859531 (W 0.0483744) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.914531 ± 0.00349287 (W 0.00352333) | 2.06642 ± 0.0218546 (W 0.0192447) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.75973 ± 0.00715594 (W 0.00605448) | 1.34542 ± 0.00795974 (W 0.00951694) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.424707 ± 0.00101199 (W 0.00152132) | 1.49974 ± 0.00844697 (W 0.0108435) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.443936 ± 0.00148008 (W 0.00147483) | 1.54565 ± 0.00711629 (W 0.00828514) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.74551 ± 0.00618416 (W 0.00224999) | 6.05101 ± 0.029845 (W 0.0491415) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.6798 ± 0.00186039 (W 0.00456363) | 5.76489 ± 0.00963824 (W 0.0145954) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.60882 ± 0.00206721 (W 0.00194829) | 1.67529 ± 0.0134512 (W 0.0104742) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.931321 ± 0.00227811 (W 0.00423089) | 1.34369 ± 0.00558654 (W 0.00603047) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.638869 ± 0.00138837 (W 0.0018399) | 1.75563 ± 0.0052848 (W 0.0114802) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.949789 ± 0.00439551 (W 0.003139) | 1.39397 ± 0.00465137 (W 0.00353084) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.86499 ± 0.00873239 (W 0.00587238) | 7.19816 ± 0.0133271 (W 0.0575966) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 4.11697 ± 0.00952536 (W 0.0144746) | 5.07048 ± 0.0282252 (W 0.0103944) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.8106 ± 0.0112602 (W 0.00582644) | 6.92535 ± 0.032582 (W 0.0244514) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 4.10999 ± 0.0286574 (W 0.00877349) | 4.51453 ± 0.0219953 (W 0.00738504) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.64259 ± 0.0105945 (W 0.00434023) | 7.07284 ± 0.030814 (W 0.00761321) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.64194 ± 0.00465837 (W 0.00499531) | 7.08053 ± 0.00477732 (W 0.0110685) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.69779 ± 0.0117148 (W 0.00569824) | 5.38305 ± 0.00860292 (W 0.00430545) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.70316 ± 0.00935239 (W 0.00465863) | 5.38448 ± 0.00767474 (W 0.0112869) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 11.4029 ± 0.0213061 (W 0.0228233) | 28.4086 ± 0.0190089 (W 0.0317457) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 11.3971 ± 0.00720584 (W 0.0257839) | 28.3931 ± 0.00885597 (W 0.0240056) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.4209 ± 0.00838918 (W 0.011647) | 19.4339 ± 0.0268749 (W 0.0175582) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 11.4197 ± 0.00826458 (W 0.0107224) | 19.4438 ± 0.010559 (W 0.0123748) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.89053 ± 0.0121352 (W 0.00659766) | 8.66866 ± 0.00828782 (W 0.00781192) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.90728 ± 0.0127235 (W 0.00525105) | 8.69309 ± 0.0400146 (W 0.00966615) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.99503 ± 0.00755556 (W 0.0115555) | 6.36707 ± 0.0200968 (W 0.0132545) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 5.00019 ± 0.00356915 (W 0.00485362) | 6.39578 ± 0.00950834 (W 0.010489) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.8378 ± 0.0614735 (W 0.0193105) | 34.997 ± 0.417937 (W 0.0325147) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 20.9014 ± 0.0420924 (W 0.0257942) | 35.0683 ± 0.0315421 (W 0.176582) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 21.041 ± 0.0539891 (W 0.0348594) | 24.739 ± 0.00873249 (W 0.0286473) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 21.1111 ± 0.0190261 (W 0.0193131) | 24.9659 ± 0.0825355 (W 0.131657) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.41636 ± 0.00366296 (W 0.00309125) | 4.53316 ± 0.0146169 (W 0.00613733) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.41607 ± 0.00296662 (W 0.00353438) | 4.50371 ± 0.00448101 (W 0.00632397) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.4446 ± 0.00797451 (W 0.00475718) | 4.5053 ± 0.00281227 (W 0.00991848) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.43531 ± 0.0137783 (W 0.002568) | 4.51036 ± 0.00846698 (W 0.00505356) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.37754 ± 0.0155235 (W 0.0120866) | 15.8371 ± 0.154482 (W 0.0171497) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 6.2464 ± 0.0501224 (W 0.0113941) | 15.5597 ± 0.0609084 (W 0.014256) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.46538 ± 0.0238328 (W 0.00881168) | 15.5387 ± 0.0262108 (W 0.0189737) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 6.43531 ± 0.0193306 (W 0.00780718) | 15.5562 ± 0.0306777 (W 0.00982959) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.167865 ± 0.000969948 (W 0.00113693) | 0.31893 ± 0.00609375 (W 0.00922737) | 0.193773 ± 0.000468349 (W 0.00189136) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.363738 ± 0.00209061 (W 0.00257115) | 0.399187 ± 0.000563495 (W 0.00654844) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.175615 ± 0.000300888 (W 0.00114326) | 0.328519 ± 0.00480581 (W 0.0122477) | 0.195894 ± 0.00257228 (W 0.00123143) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.371138 ± 0.00257671 (W 0.00276624) | 0.360019 ± 0.00297562 (W 0.00780542) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.730537 ± 0.00199222 (W 0.00287058) | 1.25194 ± 0.0164233 (W 0.0290532) | 0.93688 ± 0.00326754 (W 0.00525731) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.5795 ± 0.0142508 (W 0.00170758) | 1.90762 ± 0.0161126 (W 0.0424964) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.786815 ± 0.00127598 (W 0.00167658) | 1.30248 ± 0.0170654 (W 0.0256523) | 0.95727 ± 0.0126813 (W 0.00215244) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 1.56892 ± 0.0027062 (W 0.00282358) | 1.37042 ± 0.0202595 (W 0.0172877) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.660539 ± 0.00740754 (W 0.00186495) | 1.29606 ± 0.00325506 (W 0.0010607) | 8.21748 ± 0.0132307 (W 0.013433) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 12.44× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.821874 ± 0.00473933 (W 0.00344496) | 1.90405 ± 0.0970031 (W 0.00484917) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 0.666759 ± 0.00269516 (W 0.0028343) | 1.31929 ± 0.00315133 (W 0.00213851) | 8.41172 ± 0.0277951 (W 0.00909079) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 12.62× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.837734 ± 0.00553023 (W 0.00234729) | 1.42087 ± 0.102069 (W 0.00264435) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 3.25231 ± 0.00798352 (W 0.00341265) | 6.0963 ± 0.023273 (W 0.00821413) | 66.6 ± 0.156674 (W 0.0870528) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 20.48× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.79349 ± 0.0029121 (W 0.0108926) | 9.83523 ± 0.0815396 (W 0.0218394) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.32385 ± 0.0073557 (W 0.00551316) | 6.13854 ± 0.0428191 (W 0.00617245) | 67.5343 ± 0.173476 (W 0.0569638) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 20.32× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.8505 ± 0.00737823 (W 0.00940927) | 5.52743 ± 0.0155678 (W 0.00583063) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.088087 ± 0.000672339 (W 0.000513716) | 0.174775 ± 0.000458294 (W 0.00387957) | 0.148005 ± 0.00479498 (W 0.00438512) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.110957 ± 0.000290552 (W 0.000327885) | 0.202844 ± 0.00104165 (W 0.0061725) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083617 ± 0.00131766 (W 0.00087274) | 0.160965 ± 0.00263141 (W 0.00909868) | 0.167285 ± 0.00682436 (W 0.00644407) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.105697 ± 0.0016163 (W 0.000747359) | 0.180434 ± 0.00437 (W 0.00704402) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.336029 ± 0.00115957 (W 0.00153235) | 0.528294 ± 0.0218543 (W 0.0206682) | 0.790415 ± 0.00125962 (W 0.00340604) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.440976 ± 0.00578735 (W 0.00170363) | 0.65549 ± 0.0205822 (W 0.0122338) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.340219 ± 0.000746557 (W 0.00187565) | 0.530874 ± 0.012467 (W 0.0183865) | 0.827534 ± 0.000902475 (W 0.00422132) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.395287 ± 0.00417423 (W 0.00179672) | 0.580251 ± 0.0134477 (W 0.00996179) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00907 ± 0.000198688 (W 0.000152716) | 0.00809 ± 1.73205e-05 (W 7.19535e-05) | 0.00553 ± 5.7735e-06 (W 2.6612e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.64× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00916 ± 0.000163025 (W 0.000164958) | 0.00817 ± 2e-05 (W 4.98618e-05) | 0.00557 ± 5.50757e-05 (W 2.01296e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.64× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.026289 ± 9.45163e-05 (W 0.000281702) | 0.030219 ± 6.9282e-05 (W 0.00025026) | 0.02118 ± 0.000186405 (W 0.000145455) | 🔵 colmat 1.15× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.02418 ± 3.00056e-05 (W 0.000391794) | 0.023469 ± 0.00021362 (W 0.00040505) | 0.02103 ± 0.000297658 (W 0.000121443) | · | 🔴 colmat 1.15× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.164735 ± 0.000819955 (W 0.00147449) | 0.29811 ± 0.00414482 (W 0.0119906) | 0.186595 ± 0.000660908 (W 0.00100644) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.202853 ± 0.00114056 (W 0.00180091) | 0.361049 ± 0.00187351 (W 0.003233) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.169935 ± 0.000601193 (W 0.00192645) | 0.30916 ± 0.00241336 (W 0.00882389) | 0.190104 ± 0.000104083 (W 0.00131756) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.369018 ± 0.00199535 (W 0.00208154) | 0.336709 ± 0.00388952 (W 0.00728709) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.713507 ± 0.00595315 (W 0.00253143) | 1.1518 ± 0.00485511 (W 0.0254379) | 0.92281 ± 0.00310532 (W 0.00456312) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.53542 ± 0.00389238 (W 0.00350842) | 1.62667 ± 0.0297878 (W 0.045106) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.741117 ± 0.000831655 (W 0.00177921) | 1.22052 ± 0.00303576 (W 0.0180001) | 0.95139 ± 0.00223778 (W 0.00136086) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 1.5263 ± 0.0158994 (W 0.00370985) | 1.30537 ± 0.00871288 (W 0.0150811) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.374768 ± 0.00294205 (W 0.00085397) | 0.820574 ± 0.00140631 (W 0.00310051) | 0.395877 ± 0.00156815 (W 0.00166936) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.385438 ± 0.00169379 (W 0.00187246) | 0.849254 ± 0.00295933 (W 0.00362501) | 0.404597 ± 0.00107565 (W 0.00147296) | 🔵 colmat 2.20× faster than `faer` | · |  |
| `qr_factor/n511/b1` | 1.57989 ± 0.00141226 (W 0.00247314) | 2.51229 ± 0.00393088 (W 0.0130043) | 2.24099 ± 0.00585928 (W 0.00330851) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 1.50309 ± 0.00536853 (W 0.00484526) | 2.33876 ± 0.000597529 (W 0.00696178) | 2.27668 ± 0.00617848 (W 0.00401467) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.555743 ± 0.00259304 (W 0.0016532) | 1.00328 ± 0.000418187 (W 0.00243431) | 0.858892 ± 0.000743485 (W 0.00273807) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.868963 ± 0.00119931 (W 0.00361917) | 1.3064 ± 0.00410695 (W 0.00449665) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.572052 ± 0.00165065 (W 0.00175166) | 1.03518 ± 0.00597826 (W 0.0034639) | 0.895102 ± 0.00272111 (W 0.00279208) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 0.888312 ± 0.00125407 (W 0.00454328) | 1.35288 ± 0.00654193 (W 0.0048458) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.66665 ± 0.00918594 (W 0.0040721) | 3.5961 ± 0.0163744 (W 0.00631852) | 4.8875 ± 0.0284326 (W 0.00489581) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.90106 ± 0.00516678 (W 0.00642349) | 4.90309 ± 0.0080974 (W 0.00846806) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.6462 ± 0.0110566 (W 0.00337121) | 3.4849 ± 0.0202617 (W 0.0172182) | 5.05592 ± 0.00534212 (W 0.00636602) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.89352 ± 0.00872357 (W 0.00919706) | 4.4157 ± 0.0151802 (W 0.00810595) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.6189 ± 0.00534273 (W 0.00483373) | 7.09268 ± 0.0049862 (W 0.00642385) | 3.33743 ± 0.000762222 (W 0.00634196) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.62472 ± 0.00411675 (W 0.0055811) | 7.12029 ± 0.0156478 (W 0.00945685) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.71301 ± 0.00386041 (W 0.00556687) | 5.34016 ± 0.025584 (W 0.00464248) | 3.39857 ± 0.0332062 (W 0.00426639) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.71137 ± 0.0112456 (W 0.00639195) | 5.37964 ± 0.00642361 (W 0.00697406) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 11.288 ± 0.0151816 (W 0.016265) | 29.1466 ± 0.162647 (W 0.0214563) | 12.4349 ± 0.0295064 (W 0.0154741) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 11.3636 ± 0.0119746 (W 0.0128334) | 28.957 ± 0.469252 (W 0.0254182) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.3766 ± 0.01915 (W 0.0112488) | 19.3927 ± 0.0396054 (W 0.0247744) | 12.4973 ± 0.055102 (W 0.0171738) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 11.3866 ± 0.0117596 (W 0.00906462) | 19.3781 ± 0.0161648 (W 0.0116856) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.88608 ± 0.00293759 (W 0.00813004) | 8.70959 ± 0.0222806 (W 0.0123455) | 6.50834 ± 0.00584577 (W 0.0127244) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.90311 ± 0.00882182 (W 0.00518798) | 8.75717 ± 0.035059 (W 0.0123873) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.98688 ± 0.00616205 (W 0.0084772) | 6.39239 ± 0.00773738 (W 0.0124357) | 6.69466 ± 0.0145343 (W 0.0176625) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.98573 ± 0.00454914 (W 0.00862028) | 6.41458 ± 0.04289 (W 0.0204977) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.7624 ± 0.0448737 (W 0.0349318) | 34.8896 ± 0.02386 (W 0.0449971) | 26.1651 ± 0.0511262 (W 0.0238257) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 20.8577 ± 0.0682182 (W 0.0348039) | 34.9624 ± 0.000914314 (W 0.192225) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 21.0053 ± 0.0174411 (W 0.0317457) | 24.666 ± 0.00337068 (W 0.0397972) | 26.6136 ± 0.0583277 (W 0.0476967) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 21.0202 ± 0.0179189 (W 0.0174524) | 24.8468 ± 0.0469171 (W 0.154864) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.41754 ± 0.00276337 (W 0.00391655) | 4.52572 ± 0.00720587 (W 0.00590093) | 2.90967 ± 0.0031587 (W 0.00455731) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.41427 ± 0.00435675 (W 0.00393535) | 4.50361 ± 0.0044575 (W 0.00568215) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.43291 ± 0.00344066 (W 0.00499693) | 4.49513 ± 0.00375712 (W 0.006342) | 2.96036 ± 0.00715422 (W 0.00461222) | 🔵 colmat 3.14× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.43975 ± 0.00224834 (W 0.00369135) | 4.51986 ± 0.00734667 (W 0.00320922) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.36815 ± 0.0426001 (W 0.00998501) | 15.8248 ± 0.0335706 (W 0.0263019) | 12.0475 ± 0.0203628 (W 0.0138825) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 6.26181 ± 0.0302843 (W 0.0137882) | 15.5496 ± 0.0353845 (W 0.020132) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.36873 ± 0.0123352 (W 0.0112345) | 15.5433 ± 0.0441563 (W 0.0162641) | 12.1395 ± 0.0177089 (W 0.0150072) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 6.35026 ± 0.0095802 (W 0.00886117) | 15.5857 ± 0.0102771 (W 0.0148412) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.461056 ± 0.000816129 (W 0.00153659) | 0.734576 ± 0.00370179 (W 0.010189) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.874742 ± 0.00176909 (W 0.00287813) | 0.764706 ± 0.00384389 (W 0.00861135) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.486675 ± 0.000315891 (W 0.00221988) | 0.741226 ± 0.0209846 (W 0.0128378) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.877992 ± 0.00286564 (W 0.00219298) | 0.683738 ± 0.0082176 (W 0.0135653) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 2.08691 ± 0.00607369 (W 0.00718545) | 3.18254 ± 0.00969996 (W 0.0552724) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.77659 ± 0.0190724 (W 0.0131482) | 3.17253 ± 0.0604232 (W 0.0424831) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.20853 ± 0.0108174 (W 0.0029673) | 3.16651 ± 0.0252943 (W 0.0563025) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.78205 ± 0.00279974 (W 0.010735) | 3.0229 ± 0.00557819 (W 0.0482659) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.16841 ± 0.0082848 (W 0.00211144) | 2.82142 ± 0.0289124 (W 0.00465284) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.54938 ± 0.00632376 (W 0.00323293) | 3.84438 ± 0.0272989 (W 0.0104264) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.20147 ± 0.00237743 (W 0.00347706) | 2.89601 ± 0.0102418 (W 0.00484484) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.58754 ± 0.00601141 (W 0.00408319) | 2.89991 ± 0.0333416 (W 0.006175) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.81603 ± 0.0281147 (W 0.0160272) | 12.4085 ± 0.0608716 (W 0.0156035) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 8.27453 ± 0.021988 (W 0.0142917) | 16.3947 ± 0.06112 (W 0.0522224) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.83732 ± 0.014717 (W 0.0051715) | 12.5333 ± 0.0254927 (W 0.00702714) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.30935 ± 0.0201747 (W 0.0174348) | 12.2221 ± 0.0267151 (W 0.0111816) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.241452 ± 0.000780257 (W 0.00125244) | 0.977047 ± 0.0020018 (W 0.00812502) | - | 🔵 colmat 4.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.272411 ± 0.00100246 (W 0.00096182) | 0.406807 ± 0.00295601 (W 0.00498767) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.218983 ± 0.00169177 (W 0.00141588) | 0.983398 ± 0.00468882 (W 0.0741785) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.247952 ± 0.000585947 (W 0.00107561) | 0.383557 ± 0.00313298 (W 0.00642406) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.965897 ± 0.00156409 (W 0.000787728) | 2.6814 ± 0.0461436 (W 0.0402084) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 1.20533 ± 0.00871961 (W 0.00177924) | 1.43391 ± 0.0377533 (W 0.0538581) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.934199 ± 0.00472521 (W 0.004389) | 2.70483 ± 0.0441979 (W 0.0812802) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.35796 ± 0.00533555 (W 0.0546639) | 1.33957 ± 0.0393438 (W 0.0319046) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.013739 ± 0.000215144 (W 8.15984e-05) | 0.01572 ± 0.000139249 (W 0.000902579) | 0.017379 ± 7.03586e-05 (W 6.06902e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.013149 ± 5.71577e-05 (W 7.4507e-05) | 0.015409 ± 0.000380942 (W 9.7833e-05) | 0.017609 ± 5.72742e-05 (W 4.98829e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.035258 ± 0.00116059 (W 0.00016331) | 0.058678 ± 0.000607701 (W 0.000639038) | 0.064738 ± 7.2111e-05 (W 0.00114681) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.034539 ± 0.000491528 (W 0.000202904) | 0.041208 ± 0.000217141 (W 0.000367964) | 0.064928 ± 0.00012741 (W 0.000106536) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.402907 ± 0.00417632 (W 0.00160224) | 0.731916 ± 0.00615525 (W 0.0112235) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.869163 ± 0.00172125 (W 0.00315351) | 0.693919 ± 0.011399 (W 0.00712808) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.476645 ± 0.00101944 (W 0.00163275) | 0.733897 ± 0.0110987 (W 0.012417) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.881032 ± 0.00610577 (W 0.00232615) | 0.691648 ± 0.00404384 (W 0.010718) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 2.05633 ± 0.00537589 (W 0.00900133) | 3.22485 ± 0.0204567 (W 0.0831341) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.64744 ± 0.00846182 (W 0.00652225) | 3.04329 ± 0.030962 (W 0.0733064) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 2.12577 ± 0.00559235 (W 0.0046943) | 3.23495 ± 0.0498916 (W 0.0415814) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.73914 ± 0.0177513 (W 0.00307382) | 2.9934 ± 0.0282676 (W 0.0537633) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.886712 ± 0.00254788 (W 0.00289771) | 2.03078 ± 0.00481518 (W 0.00652851) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.915811 ± 0.00225187 (W 0.00133367) | 2.08311 ± 0.00214336 (W 0.00787337) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 4.16738 ± 0.0362317 (W 0.0101651) | 8.38921 ± 0.012133 (W 0.0298598) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 4.04621 ± 0.0223116 (W 0.00593344) | 8.81563 ± 0.0182851 (W 0.0358718) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.4546 ± 0.00482164 (W 0.00409241) | 2.63539 ± 0.00551758 (W 0.00574993) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 2.0903 ± 0.0105424 (W 0.00656083) | 2.69664 ± 0.0097338 (W 0.00434063) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.5194 ± 0.00584291 (W 0.00228038) | 2.70527 ± 0.00472075 (W 0.00587214) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 2.13149 ± 0.00457822 (W 0.00771816) | 2.7713 ± 0.0138725 (W 0.00600824) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 7.98965 ± 0.0146904 (W 0.0162843) | 12.2651 ± 0.0292547 (W 0.0265353) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 10.4531 ± 0.0245006 (W 0.0136394) | 11.8244 ± 0.0107853 (W 0.0203293) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 7.97853 ± 0.0100949 (W 0.00937246) | 12.835 ± 0.0336502 (W 0.0363308) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 10.4115 ± 0.0443937 (W 0.0174749) | 11.7886 ± 0.414752 (W 0.00859892) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.81599 ± 0.00457245 (W 0.0079922) | 10.7041 ± 0.0339072 (W 0.0167025) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 3.80969 ± 0.0118046 (W 0.00413734) | 10.7828 ± 0.0541218 (W 0.00867103) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.92477 ± 0.0121626 (W 0.00880352) | 8.24825 ± 0.0804589 (W 0.0128489) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 3.92262 ± 0.0115682 (W 0.00849186) | 8.41235 ± 0.116404 (W 0.0129583) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 19.7297 ± 0.157696 (W 0.023793) | 38.1476 ± 0.144125 (W 0.0288045) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 19.8483 ± 0.06377 (W 0.0394445) | 37.813 ± 0.210006 (W 0.0843755) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 19.8392 ± 0.0174276 (W 0.0521994) | 29.7113 ± 0.0657304 (W 0.0255425) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 20.1222 ± 0.0797322 (W 0.0206363) | 29.738 ± 0.0578829 (W 0.052472) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.08193 ± 0.029868 (W 0.00571818) | 13.2575 ± 0.063698 (W 0.0137078) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 7.09863 ± 0.0120965 (W 0.0058076) | 13.271 ± 0.0660161 (W 0.0121546) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.21789 ± 0.0128326 (W 0.0111677) | 10.2128 ± 0.0930647 (W 0.00963936) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 7.23745 ± 0.0088166 (W 0.0143981) | 10.1438 ± 0.0604345 (W 0.0167937) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 36.0176 ± 0.0155569 (W 0.0268129) | 50.3631 ± 0.49084 (W 0.0586425) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 36.245 ± 0.0616002 (W 0.0354659) | 50.6466 ± 0.0886404 (W 0.120418) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 36.4449 ± 0.0190864 (W 0.0528038) | 41.6497 ± 0.0320538 (W 0.0584279) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 36.5904 ± 0.074217 (W 0.0624679) | 41.8777 ± 0.0511338 (W 0.0590185) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.37891 ± 0.0088977 (W 0.00581296) | 7.02274 ± 0.0102991 (W 0.00417508) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 2.39232 ± 0.00167416 (W 0.00558602) | 7.04765 ± 0.0105179 (W 0.00663974) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.39165 ± 0.0051305 (W 0.00761123) | 7.02874 ± 0.00987212 (W 0.00900196) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 2.41828 ± 0.0107063 (W 0.00507867) | 7.04566 ± 0.0261818 (W 0.00534092) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 13.3678 ± 0.0385819 (W 0.0131413) | 25.9253 ± 0.0808046 (W 0.00722099) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 13.3598 ± 0.0658142 (W 0.00790799) | 26.1475 ± 0.183578 (W 0.241009) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 13.3652 ± 0.0169535 (W 0.0130981) | 25.9394 ± 0.0300979 (W 0.0312546) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 13.4761 ± 0.0108914 (W 0.019029) | 26.0778 ± 0.0300556 (W 0.172022) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.392308 ± 0.000595189 (W 0.00252449) | 0.608111 ± 0.0112901 (W 0.00651751) | 0.523693 ± 0.000519991 (W 0.0022215) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.810544 ± 0.00283331 (W 0.00183398) | 0.754867 ± 0.0100953 (W 0.0133733) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.409857 ± 0.000320832 (W 0.00184902) | 0.62578 ± 0.00110759 (W 0.0110397) | 0.542343 ± 0.00264443 (W 0.00153318) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.815474 ± 0.00495726 (W 0.00225185) | 0.694718 ± 0.0038982 (W 0.00974741) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.89639 ± 0.00636456 (W 0.00291484) | 2.74134 ± 0.035514 (W 0.0497792) | 3.22415 ± 0.01861 (W 0.00571547) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 3.52711 ± 0.0183194 (W 0.00629461) | 3.16015 ± 0.0257462 (W 0.0566274) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.98132 ± 0.00614402 (W 0.00314846) | 2.76411 ± 0.0243695 (W 0.0420853) | 3.26895 ± 0.0156765 (W 0.0067413) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 3.50898 ± 0.0125751 (W 0.00353623) | 3.02887 ± 0.0197993 (W 0.0347449) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.09737 ± 0.00470162 (W 0.00271867) | 2.8097 ± 0.0234397 (W 0.0077597) | 5.54905 ± 0.0290516 (W 0.00447922) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 5.06× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.47821 ± 0.0070665 (W 0.00199549) | 3.86427 ± 0.0304829 (W 0.00843633) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.12014 ± 0.00164209 (W 0.00137715) | 2.88066 ± 0.0201843 (W 0.00457318) | 5.65904 ± 0.0338696 (W 0.00456629) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 5.05× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.5136 ± 0.00706645 (W 0.00418441) | 2.93614 ± 0.0275956 (W 0.00593059) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.53551 ± 0.0166283 (W 0.00565155) | 12.3771 ± 0.0924016 (W 0.018412) | 44.6121 ± 0.0151371 (W 0.0293603) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 6.83× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 7.99582 ± 0.0262203 (W 0.00670704) | 16.3604 ± 0.0216871 (W 0.0106238) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.65 ± 0.00772257 (W 0.0126504) | 12.5161 ± 0.0459597 (W 0.0125412) | 45.1744 ± 0.0635385 (W 0.0345817) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 6.79× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.05279 ± 0.02909 (W 0.00998469) | 12.2299 ± 0.0303954 (W 0.0110564) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.231622 ± 0.000715973 (W 0.0015239) | 0.339739 ± 0.0021825 (W 0.00402821) | 0.29565 ± 0.00208259 (W 0.00423535) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.273601 ± 0.00103722 (W 0.00140659) | 0.412097 ± 0.00132393 (W 0.00445831) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.212443 ± 0.00158809 (W 0.000884964) | 0.333589 ± 0.00529615 (W 0.00655079) | 0.300181 ± 0.00286872 (W 0.00794603) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.250962 ± 0.000840197 (W 0.0010139) | 0.389468 ± 0.00446479 (W 0.00655251) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.937051 ± 0.00262718 (W 0.00203453) | 1.23481 ± 0.0489189 (W 0.0573938) | 1.65514 ± 0.00432231 (W 0.0064074) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.09841 ± 0.00196663 (W 0.00233911) | 1.43356 ± 0.00950469 (W 0.0496813) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.914481 ± 0.00386004 (W 0.0024098) | 1.22744 ± 0.00958843 (W 0.0406733) | 1.70051 ± 0.00271929 (W 0.00649148) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 1.22914 ± 0.00276089 (W 0.0315102) | 1.39486 ± 0.0444815 (W 0.0340342) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01332 ± 0.000180278 (W 0.000183995) | 0.01508 ± 0.000291594 (W 6.79875e-05) | 0.018419 ± 0.000117189 (W 8.69097e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01308 ± 0.000290001 (W 0.000179246) | 0.01438 ± 7.59627e-05 (W 6.49176e-05) | 0.017909 ± 2e-05 (W 3.34858e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.036159 ± 0.000288675 (W 0.000335427) | 0.056249 ± 7.89958e-05 (W 0.000446905) | 0.067888 ± 0.000571431 (W 0.00123843) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.035669 ± 0.000481906 (W 0.000290484) | 0.043009 ± 0.000300112 (W 0.000253597) | 0.067198 ± 0.000218251 (W 9.69649e-05) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.386918 ± 0.000635846 (W 0.00180464) | 0.595051 ± 0.00575389 (W 0.00996609) | 0.492544 ± 0.00119711 (W 0.00186357) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.808504 ± 0.00245773 (W 0.00254698) | 0.686988 ± 0.00654473 (W 0.0114775) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.403657 ± 0.0012822 (W 0.00202155) | 0.624461 ± 0.00594703 (W 0.0135822) | 0.513253 ± 0.000840302 (W 0.00109738) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.820354 ± 0.00288663 (W 0.00305926) | 0.676199 ± 0.0112347 (W 0.0104592) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.87055 ± 0.000925617 (W 0.00122611) | 2.76226 ± 0.0738147 (W 0.053412) | 3.16975 ± 0.00511297 (W 0.00378754) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 3.41606 ± 0.0176484 (W 0.00922337) | 3.05849 ± 0.0355032 (W 0.0416606) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.9293 ± 0.000475079 (W 0.00389934) | 2.80454 ± 0.014798 (W 0.0441363) | 3.22443 ± 0.00402053 (W 0.00568938) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 3.4999 ± 0.0180362 (W 0.00447467) | 3.03919 ± 0.06015 (W 0.0541467) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.823614 ± 0.00131913 (W 0.00201216) | 1.43195 ± 0.0046894 (W 0.0030532) | 1.01824 ± 0.00165158 (W 0.00291743) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.844933 ± 0.00419622 (W 0.00348531) | 1.45291 ± 0.0061759 (W 0.00485592) | 1.0514 ± 0.00107361 (W 0.00248545) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 3.97075 ± 0.012316 (W 0.00334713) | 5.1578 ± 0.0160632 (W 0.0123988) | 7.02118 ± 0.00919874 (W 0.0106832) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 3.81358 ± 0.00277132 (W 0.00528911) | 5.07819 ± 0.0107937 (W 0.00858166) | 7.10508 ± 0.00447986 (W 0.0109305) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.39396 ± 0.00142318 (W 0.00349114) | 2.01136 ± 0.00210185 (W 0.00427952) | 2.63799 ± 0.000648072 (W 0.00383234) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 2.03783 ± 0.00603017 (W 0.0127302) | 2.68861 ± 0.00554403 (W 0.0493355) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.4287 ± 0.00313951 (W 0.00137841) | 2.05375 ± 0.00400132 (W 0.00585921) | 2.71275 ± 0.00491789 (W 0.00452364) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 2.07687 ± 0.00421779 (W 0.00323675) | 2.74036 ± 0.00149171 (W 0.00627313) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 7.76289 ± 0.00474375 (W 0.0112654) | 8.97046 ± 0.0168413 (W 0.020086) | 16.6798 ± 0.0296276 (W 0.0161909) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 10.1721 ± 0.00732549 (W 0.00876214) | 11.6854 ± 0.0238613 (W 0.0101503) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 7.7185 ± 0.0258696 (W 0.00769025) | 9.01582 ± 0.0144342 (W 0.017641) | 17.0417 ± 0.0231951 (W 0.0144662) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 10.1282 ± 0.0209011 (W 0.0123246) | 11.6505 ± 0.0115387 (W 0.0155188) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.8223 ± 0.00328658 (W 0.0067668) | 10.7996 ± 0.0737889 (W 0.0221339) | 4.92576 ± 0.0120359 (W 0.00524386) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 3.83115 ± 0.000743566 (W 0.00533102) | 10.81 ± 0.0159118 (W 0.0163212) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.93616 ± 0.0119679 (W 0.00755645) | 8.21458 ± 0.115023 (W 0.00921684) | 5.00843 ± 0.00242192 (W 0.00456066) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 3.92811 ± 0.0105266 (W 0.00511538) | 8.16619 ± 0.00638671 (W 0.00853732) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 19.7613 ± 0.0524626 (W 0.0310025) | 38.2035 ± 0.0884094 (W 0.0504769) | 26.0596 ± 0.0634225 (W 0.0170509) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 19.8365 ± 0.138696 (W 0.0184433) | 38.1439 ± 0.0839437 (W 0.0569676) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 19.807 ± 0.116957 (W 0.0212746) | 29.7408 ± 0.149272 (W 0.0220915) | 26.3316 ± 0.0822132 (W 0.0194357) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 20.1207 ± 0.105683 (W 0.0263486) | 29.7665 ± 0.0721679 (W 0.0967643) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.05063 ± 0.0163158 (W 0.00588008) | 13.3054 ± 0.0373542 (W 0.0214734) | 10.2914 ± 0.007481 (W 0.00800418) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 7.11764 ± 0.022411 (W 0.0180273) | 13.436 ± 0.0725986 (W 0.0225452) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.22864 ± 0.00879701 (W 0.00550685) | 10.2514 ± 0.0871019 (W 0.0136422) | 10.4965 ± 0.0172646 (W 0.0072459) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 7.26076 ± 0.0111003 (W 0.00767825) | 10.3103 ± 0.108264 (W 0.0375807) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 36.111 ± 0.0515003 (W 0.096674) | 50.8068 ± 0.0828544 (W 0.0514427) | 53.9454 ± 0.0719208 (W 0.0598107) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 35.9937 ± 0.0977839 (W 0.0398634) | 50.2092 ± 0.531828 (W 0.172443) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 36.3291 ± 0.125979 (W 0.0388462) | 41.3945 ± 0.0493068 (W 0.0499347) | 54.661 ± 0.0465241 (W 0.0483323) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 36.5826 ± 0.0507725 (W 0.0482005) | 41.5379 ± 0.104025 (W 0.0525127) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.37497 ± 0.00207517 (W 0.00609927) | 7.02784 ± 0.0120573 (W 0.00409047) | 5.9275 ± 0.00479365 (W 0.00564372) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.39302 ± 0.0011095 (W 0.00431839) | 7.07481 ± 0.0371698 (W 0.0159912) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.39871 ± 0.00465744 (W 0.00692967) | 7.02831 ± 0.014021 (W 0.00988032) | 6.02463 ± 0.0150162 (W 0.00865216) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.41359 ± 0.00882863 (W 0.00435003) | 7.03411 ± 0.0209647 (W 0.0069937) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 13.2225 ± 0.0691829 (W 0.0096664) | 25.7902 ± 0.0541471 (W 0.0180298) | 30.1653 ± 0.0332624 (W 0.0318932) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 13.2967 ± 0.0153719 (W 0.0212282) | 25.9605 ± 0.0611082 (W 0.211498) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 13.2356 ± 0.00938504 (W 0.0120694) | 25.906 ± 0.0219921 (W 0.0185265) | 30.2653 ± 0.0406553 (W 0.021841) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 13.3997 ± 0.00882198 (W 0.00808532) | 26.0199 ± 0.0673611 (W 0.196505) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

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
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-large-mkl-t4-b --regimes linalg-boundary,gemm-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T113412Z-p276.2-large-mkl-t4-b/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2957203.585 kHz, median 2968092.5 kHz; max 47.875 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 3383 sample(s))  **WARNING: run0-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (65 sample(s) across 6 cell(s); recorded; run kept).**
</details>

<!-- generated from data/results/ohtaka-fat/faer-kernels-ohtaka-fat-large/20261215T193924Z-p31-fat1-large-mkl/report.md by scripts/publish_report.py; the report below is the source of truth -->

> Our harness did not pin the vendor workers for these rows. Vendor thread placement: none pinned (MKL `lapack-mkl`, harness `9c6aac8b0cab`); thread counts: `16T, 32T, 64T, 112T` (`omp_set_num_threads`, verified via `mkl_get_max_threads`); vendor dynamic thread adjustment is unchanged (`OMP_DYNAMIC` and `MKL_DYNAMIC` not overridden).

# `faer-kernels-ohtaka-fat-large` on `ohtaka-fat`

## Summary

- hardware: `Intel Xeon Platinum 8280`, `112` logical CPUs, L3 `39424K`, profile `ohtaka-fat`, host `c18fat6`
- timestamp: `2026-12-16T09:12:29.918443Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `mkl` 2025.2, linked shared, kernel not reported by the vendor
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `ohtaka-fat` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

Verification was narrowed (`verification.grid`): only the shapes n = 4096, 4096x4096x4096, 4095, 4097, 8192x512, 512x8192 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every verified cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.37%, worst 152.86% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 157 of 624 engine cells exceed 5% and carry `!`; median within-process relative SD 0.74%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/4096x4096x4096/b1` | 152.002 ± 0.680822 (W 0.637914) | 101.684 ± 0.977202 (W 32.7565) | 🔴 colmat 1.49× slower than `lapack-mkl` (marginal: spread 0.65 of the difference) |  | 88.2607 ± 1.76414 (W 0.737377) | 81.4697 ± 28.8702 (W 51.325) | · | `!` between-start range over 5%; `p` position effect over 5% | 72.8457 ± 2.64712 (W 0.367437) | 68.1664 ± 3.79085 (W 89.5752) | · | `!` between-start range over 5% | 58.481 ± 0.397124 (W 0.39196) | 44.6551 ± 1.84925 (W 0.293358) | 🔴 colmat 1.31× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/8192x8192x8192/b1` | 1278.3 ± 12.4842 (W 14.8458) | 882.479 ± 8.26897 (W 5.34015) | 🔴 colmat 1.45× slower than `lapack-mkl` |  | 735.151 ± 24.223 (W 23.6596) | 503.971 ± 6.71904 (W 37.5729) | 🔴 colmat 1.46× slower than `lapack-mkl` |  | 546.214 ± 27.2756 (W 3.2039) | 516.576 ± 6.68598 (W 114.27) | · | `!` between-start range over 5% | 427.918 ± 7.55989 (W 1.34439) | 1153.24 ± 906.055 (W 443.714) | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n4096/b1` | 120.662 ± 0.205196 (W 0.510079) | 138.136 ± 40.5582 (W 34.4856) | · | `!` between-start range over 5%; `p` position effect over 5% | 127.249 ± 0.10525 (W 0.418681) | 77.872 ± 1.30339 (W 0.530381) | 🔴 colmat 1.63× slower than `lapack-mkl` |  | 120.683 ± 0.34612 (W 0.659857) | 86.3999 ± 2.77493 (W 2.05395) | 🔴 colmat 1.40× slower than `lapack-mkl` |  | 134.156 ± 0.710935 (W 0.980921) | 74.3096 ± 0.11309 (W 1.05705) | 🔴 colmat 1.81× slower than `lapack-mkl` |  |
| `lu/n4096/b1 [api-inclusive]` | 202.092 ± 0.347879 (W 0.632623) | - | - | `*` one row has no measurement here | 212.031 ± 1.60051 (W 0.293107) | - | - | `*` one row has no measurement here | 201.775 ± 0.327014 (W 0.341958) | - | - | `*` one row has no measurement here | 216.099 ± 0.431221 (W 0.622828) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 690.687 ± 1.92602 (W 17.2649) | 519.898 ± 1.35021 (W 46.5256) | 🔴 colmat 1.33× slower than `lapack-mkl` |  | 708.466 ± 1.93712 (W 9.7982) | 452.936 ± 18.0589 (W 28.8849) | 🔴 colmat 1.56× slower than `lapack-mkl` | `!` between-start range over 5% | 689.231 ± 3.79059 (W 0.728044) | 470.74 ± 3.01986 (W 5.15226) | 🔴 colmat 1.46× slower than `lapack-mkl` |  | 699.926 ± 0.241555 (W 1.82706) | 421.141 ± 1.82078 (W 2.40387) | 🔴 colmat 1.66× slower than `lapack-mkl` |  |
| `lu/n8192/b1 [api-inclusive]` | 1019.95 ± 0.557953 (W 1.1222) | - | - | `*` one row has no measurement here | 1054.29 ± 0.383646 (W 1.18156) | - | - | `*` one row has no measurement here | 1020.2 ± 0.0865407 (W 0.862223) | - | - | `*` one row has no measurement here | 1068.38 ± 1.65396 (W 3.72099) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/8192x512/b1` | 17.3952 ± 0.0641841 (W 0.07573) | 171.687 ± 55.7745 (W 67.62) | 🔵 colmat 9.87× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 18.52 ± 0.311891 (W 0.186067) | 50.6282 ± 54.7232 (W 13.7482) | · | `!` between-start range over 5%; `p` position effect over 5% | 17.4593 ± 0.0953378 (W 0.0431144) | 9.63514 ± 0.386741 (W 0.065384) | 🔴 colmat 1.81× slower than `lapack-mkl` | `!` between-start range over 5% | 19.4288 ± 0.0102644 (W 0.261195) | 9.7644 ± 0.0489403 (W 0.0949557) | 🔴 colmat 1.99× slower than `lapack-mkl` |  |
| `lu/8192x512/b1 [api-inclusive]` | 27.6273 ± 0.473894 (W 0.11303) | - | - | `*` one row has no measurement here | 30.6534 ± 0.230773 (W 0.0893754) | - | - | `*` one row has no measurement here | 28.1825 ± 0.253947 (W 0.0972681) | - | - | `*` one row has no measurement here | 31.2341 ± 0.160143 (W 0.106351) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/512x8192/b1` | 8.72861 ± 0.109764 (W 0.116364) | 126.22 ± 112.352 (W 26.1594) | · | `!` between-start range over 5%; `p` position effect over 5% | 8.2373 ± 0.0675499 (W 0.132304) | 24.22 ± 3.57775 (W 24.7151) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 7.5038 ± 0.173643 (W 0.121994) | 6.93371 ± 0.272631 (W 0.125031) | 🔴 colmat 1.08× slower than `lapack-mkl` (marginal: spread 0.78 of the difference) | `!` between-start range over 5% | 7.90905 ± 0.478243 (W 0.178342) | 6.2496 ± 0.395309 (W 0.250481) | 🔴 colmat 1.27× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/512x8192/b1 [api-inclusive]` | 19.3377 ± 0.457187 (W 0.108004) | - | - | `*` one row has no measurement here | 21.3981 ± 0.106097 (W 0.0803307) | - | - | `*` one row has no measurement here | 18.5894 ± 0.0534042 (W 0.0801159) | - | - | `*` one row has no measurement here | 21.8559 ± 0.0237072 (W 0.144046) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n4095/b1` | 119.287 ± 0.832126 (W 0.628903) | 98.2996 ± 1.11622 (W 69.9991) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 126.834 ± 0.231478 (W 0.549981) | 161.533 ± 76.0563 (W 102.881) | · | `!` between-start range over 5%; `p` position effect over 5% | 118.679 ± 0.0173298 (W 0.261547) | 83.1443 ± 2.68861 (W 1.30677) | 🔴 colmat 1.43× slower than `lapack-mkl` |  | 133.787 ± 0.465983 (W 0.585385) | 71.9715 ± 4.98377 (W 1.56639) | 🔴 colmat 1.86× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n4095/b1 [api-inclusive]` | 199.256 ± 0.141658 (W 0.427607) | - | - | `*` one row has no measurement here | 211.472 ± 0.443364 (W 0.530784) | - | - | `*` one row has no measurement here | 199.518 ± 0.21244 (W 0.387472) | - | - | `*` one row has no measurement here | 214.674 ± 0.696664 (W 0.311289) | - | - | `*` one row has no measurement here |
| `lu/n4097/b1` | 121.392 ± 0.57443 (W 0.474271) | 219.128 ± 169.883 (W 143.951) | · | `!` between-start range over 5%; `p` position effect over 5% | 129.193 ± 0.210023 (W 0.81023) | 75.2842 ± 1.88646 (W 4.07681) | 🔴 colmat 1.72× slower than `lapack-mkl` |  | 121.854 ± 0.528609 (W 0.443174) | 84.3963 ± 1.29411 (W 9.73094) | 🔴 colmat 1.44× slower than `lapack-mkl` |  | 138.141 ± 1.01973 (W 1.31236) | 78.9501 ± 0.653231 (W 1.5455) | 🔴 colmat 1.75× slower than `lapack-mkl` |  |
| `lu/n4097/b1 [api-inclusive]` | 197.227 ± 0.397385 (W 0.414877) | - | - | `*` one row has no measurement here | 209.296 ± 0.281836 (W 0.334483) | - | - | `*` one row has no measurement here | 197.484 ± 0.694091 (W 0.233623) | - | - | `*` one row has no measurement here | 212.205 ± 0.158934 (W 0.699621) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n4096/b1` | 87.18 ± 0.0803436 (W 0.148771) | 54.8616 ± 14.2315 (W 3.24393) | 🔴 colmat 1.59× slower than `lapack-mkl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 60.8196 ± 0.259215 (W 0.0849841) | 49.9677 ± 1.62153 (W 2.93508) | 🔴 colmat 1.22× slower than `lapack-mkl` |  | 52.5556 ± 0.235156 (W 0.072577) | 32.1135 ± 0.0617764 (W 1.01352) | 🔴 colmat 1.64× slower than `lapack-mkl` |  | 50.098 ± 0.423635 (W 0.126874) | 25.6694 ± 0.27996 (W 0.288682) | 🔴 colmat 1.95× slower than `lapack-mkl` |  |
| `cholesky/n4096/b1 [api-inclusive]` | 121.745 ± 0.0565728 (W 0.251269) | - | - | `*` one row has no measurement here | 105.159 ± 0.0227087 (W 0.106812) | - | - | `*` one row has no measurement here | 89.9993 ± 0.10933 (W 0.118093) | - | - | `*` one row has no measurement here | 95.543 ± 0.0150946 (W 0.239521) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 635.88 ± 16.0672 (W 7.49813) | 286.508 ± 13.4538 (W 7.60066) | 🔴 colmat 2.22× slower than `lapack-mkl` | `!` between-start range over 5% | 412.537 ± 11.3587 (W 2.01516) | 221.623 ± 2.64107 (W 10.9435) | 🔴 colmat 1.86× slower than `lapack-mkl` |  | 412.148 ± 3.76891 (W 0.232225) | 331.131 ± 32.4084 (W 14.0252) | 🔴 colmat 1.24× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 439.059 ± 3.9109 (W 3.63885) | 294.71 ± 17.7628 (W 3.88259) | 🔴 colmat 1.49× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 747.547 ± 3.42221 (W 3.93353) | - | - | `*` one row has no measurement here | 557.097 ± 18.4577 (W 0.527698) | - | - | `*` one row has no measurement here | 547.865 ± 1.09103 (W 1.11164) | - | - | `*` one row has no measurement here | 567.847 ± 1.3541 (W 31.3105) | - | - | `*` one row has no measurement here |

### cholesky, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n4095/b1` | 54.3944 ± 0.96375 (W 0.114084) | 35.8372 ± 3.85258 (W 3.18309) | 🔴 colmat 1.52× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 49.7535 ± 0.0305732 (W 0.115303) | 30.404 ± 5.6227 (W 1.70601) | 🔴 colmat 1.64× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 51.1725 ± 0.381423 (W 0.101291) | 18.0777 ± 0.114015 (W 1.04726) | 🔴 colmat 2.83× slower than `lapack-mkl` |  | 49.9312 ± 0.0573131 (W 0.177296) | 15.1348 ± 0.311102 (W 0.162736) | 🔴 colmat 3.30× slower than `lapack-mkl` |  |
| `cholesky/n4095/b1 [api-inclusive]` | 121.206 ± 0.18012 (W 0.26285) | - | - | `*` one row has no measurement here | 101.538 ± 4.67275 (W 0.187704) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 90.4675 ± 0.0585534 (W 0.143152) | - | - | `*` one row has no measurement here | 96.4032 ± 0.00267145 (W 0.190045) | - | - | `*` one row has no measurement here |
| `cholesky/n4097/b1` | 53.2809 ± 0.246079 (W 0.103873) | 46.3721 ± 18.2891 (W 13.0609) | · | `!` between-start range over 5%; `p` position effect over 5% | 49.0011 ± 0.107726 (W 0.0586899) | 30.6756 ± 1.66504 (W 2.6236) | 🔴 colmat 1.60× slower than `lapack-mkl` | `!` between-start range over 5% | 48.9487 ± 0.378874 (W 0.0965927) | 18.1961 ± 0.332816 (W 2.16919) | 🔴 colmat 2.69× slower than `lapack-mkl` |  | 48.6299 ± 0.224342 (W 0.132357) | 15.0693 ± 0.0177307 (W 0.248191) | 🔴 colmat 3.23× slower than `lapack-mkl` |  |
| `cholesky/n4097/b1 [api-inclusive]` | 90.5654 ± 0.029451 (W 0.185847) | - | - | `*` one row has no measurement here | 95.1919 ± 0.103962 (W 0.0904815) | - | - | `*` one row has no measurement here | 88.7891 ± 0.177566 (W 0.117885) | - | - | `*` one row has no measurement here | 94.845 ± 0.346113 (W 0.38135) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n4096/b1` | 110.615 ± 0.0448185 (W 0.444487) | 93.3642 ± 5.65434 (W 102.95) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 113.072 ± 0.263218 (W 0.484591) | 70.4582 ± 1.35934 (W 72.7769) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 111.53 ± 0.275444 (W 0.303879) | 78.881 ± 0.157948 (W 1.06491) | 🔴 colmat 1.41× slower than `lapack-mkl` |  | 122.012 ± 0.264858 (W 0.596342) | 70.3433 ± 0.499385 (W 1.23526) | 🔴 colmat 1.73× slower than `lapack-mkl` |  |
| `solve/n4096/b1 [api-inclusive]` | 192.276 ± 0.712019 (W 0.322893) | - | - | `*` one row has no measurement here | 204.73 ± 0.34396 (W 0.455525) | - | - | `*` one row has no measurement here | 193.399 ± 0.454811 (W 0.429387) | - | - | `*` one row has no measurement here | 209.064 ± 0.447182 (W 0.721051) | - | - | `*` one row has no measurement here |
| `solve/n8192/b1` | 654.381 ± 5.00284 (W 0.73567) | 507.606 ± 6.91302 (W 7.54128) | 🔴 colmat 1.29× slower than `lapack-mkl` |  | 653.23 ± 2.19678 (W 1.16309) | 453.717 ± 23.904 (W 22.6536) | 🔴 colmat 1.44× slower than `lapack-mkl` | `!` between-start range over 5% | 654.33 ± 1.43962 (W 0.528666) | 440.424 ± 1.16767 (W 3.18678) | 🔴 colmat 1.49× slower than `lapack-mkl` |  | 659.203 ± 0.683207 (W 2.65152) | 382.078 ± 6.56472 (W 4.15095) | 🔴 colmat 1.73× slower than `lapack-mkl` |  |
| `solve/n8192/b1 [api-inclusive]` | 975.773 ± 1.52663 (W 1.22504) | - | - | `*` one row has no measurement here | 975.513 ± 2.77032 (W 60.5697) | - | - | `*` one row has no measurement here | 977.068 ± 0.447705 (W 0.841459) | - | - | `*` one row has no measurement here | 988.049 ± 6.71977 (W 52.2535) | - | - | `*` one row has no measurement here |

### solve, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n4095/b1` | 108.541 ± 0.372624 (W 0.257299) | 84.5471 ± 13.9671 (W 19.2993) | 🔴 colmat 1.28× slower than `lapack-mkl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 112.52 ± 0.469837 (W 0.756593) | 157.314 ± 128.017 (W 31.0876) | · | `!` between-start range over 5%; `p` position effect over 5% | 109.824 ± 0.16772 (W 0.323396) | 77.6799 ± 1.66201 (W 0.733789) | 🔴 colmat 1.41× slower than `lapack-mkl` |  | 121.189 ± 0.13412 (W 0.65725) | 70.8132 ± 0.624924 (W 1.24293) | 🔴 colmat 1.71× slower than `lapack-mkl` |  |
| `solve/n4095/b1 [api-inclusive]` | 192.583 ± 0.12281 (W 0.399338) | - | - | `*` one row has no measurement here | 205.273 ± 0.61535 (W 0.277092) | - | - | `*` one row has no measurement here | 194.345 ± 0.227418 (W 0.463423) | - | - | `*` one row has no measurement here | 210.721 ± 0.260057 (W 0.641035) | - | - | `*` one row has no measurement here |
| `solve/n4097/b1` | 111.898 ± 0.28193 (W 0.713505) | 85.3212 ± 0.875406 (W 61.2774) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 114.486 ± 0.327457 (W 0.510821) | 83.8834 ± 24.157 (W 74.9096) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 113.184 ± 0.0469851 (W 0.335266) | 81.3718 ± 6.77396 (W 0.841981) | 🔴 colmat 1.39× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 126.589 ± 0.924606 (W 0.811086) | 69.8341 ± 2.40033 (W 1.37488) | 🔴 colmat 1.81× slower than `lapack-mkl` |  |
| `solve/n4097/b1 [api-inclusive]` | 192.45 ± 0.312395 (W 0.344563) | - | - | `*` one row has no measurement here | 204.687 ± 0.69775 (W 0.306187) | - | - | `*` one row has no measurement here | 194.425 ± 0.458272 (W 0.282625) | - | - | `*` one row has no measurement here | 210.503 ± 0.051237 (W 0.705307) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n4096/b1` | 1.22278 ± 0.0399544 (W 0.00648733) | 8.30317 ± 0.78781 (W 0.181285) | 🔵 colmat 6.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 1.33052 ± 0.0708719 (W 0.0309756) | 6.53475 ± 0.47466 (W 0.0981632) | 🔵 colmat 4.91× faster than `lapack-mkl` | `!` between-start range over 5% | 1.55626 ± 0.0033029 (W 0.0125534) | 3.62293 ± 0.493118 (W 0.05605) | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 2.09416 ± 0.00262195 (W 0.0110324) | 1.57702 ± 0.00138452 (W 0.0135696) | 🔴 colmat 1.33× slower than `lapack-mkl` |  |
| `triangular_solve/n8192/b1` | 5.85436 ± 0.204016 (W 0.0153173) | 20.4179 ± 1.06796 (W 0.491633) | 🔵 colmat 3.49× faster than `lapack-mkl` | `!` between-start range over 5% | 7.04715 ± 0.0268029 (W 0.0163359) | 24.8102 ± 15.7428 (W 9.54541) | · | `!` between-start range over 5%; `p` position effect over 5% | 7.14778 ± 0.0071835 (W 0.0126756) | 11.1583 ± 2.53217 (W 0.0560935) | 🔵 colmat 1.56× faster than `lapack-mkl` (marginal: spread 0.89 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 8.37285 ± 0.0194271 (W 0.0485462) | 6.3536 ± 0.00816425 (W 0.0205778) | 🔴 colmat 1.32× slower than `lapack-mkl` |  |

### triangular_solve, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n4095/b1` | 1.58238 ± 0.0101951 (W 0.0124847) | 10.965 ± 3.98026 (W 0.141547) | 🔵 colmat 6.93× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 1.9952 ± 0.00236244 (W 0.00938243) | 3.64506 ± 0.0707467 (W 0.129938) | 🔵 colmat 1.83× faster than `lapack-mkl` |  | 1.91662 ± 0.0154779 (W 0.0106733) | 4.33518 ± 1.46563 (W 0.0769719) | 🔵 colmat 2.26× faster than `lapack-mkl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 2.72571 ± 0.00625365 (W 0.012219) | 1.47808 ± 0.00717996 (W 0.079929) | 🔴 colmat 1.84× slower than `lapack-mkl` |  |
| `triangular_solve/n4097/b1` | 1.03421 ± 0.0185128 (W 0.00475249) | 7.82419 ± 0.0719983 (W 0.108812) | 🔵 colmat 7.57× faster than `lapack-mkl` |  | 1.18226 ± 0.0171014 (W 0.00742492) | 6.78534 ± 2.74707 (W 0.139734) | 🔵 colmat 5.74× faster than `lapack-mkl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 1.52258 ± 0.0320029 (W 0.00760039) | 2.63917 ± 0.112402 (W 0.0426058) | 🔵 colmat 1.73× faster than `lapack-mkl` | `!` between-start range over 5% | 2.07374 ± 0.0335324 (W 0.0193139) | 1.36244 ± 0.00408849 (W 0.0250834) | 🔴 colmat 1.52× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n4096/b1` | 1239.36 ± 82.8148 (W 23.994) | 34215.8 ± 208.48 (W 121.347) | 🔵 colmat 27.61× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 722.061 ± 57.2136 (W 0.767099) | 36075.7 ± 603.976 (W 544.368) | 🔵 colmat 49.96× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 441.541 ± 2.07737 (W 4.42837) | 37882 ± 247.331 (W 971.453) | 🔵 colmat 85.79× faster than `lapack-mkl` |  | 435.714 ± 21.4051 (W 34.701) | 39869.3 ± 285.56 (W 3011.67) | 🔵 colmat 91.50× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n4096/b1 [api-inclusive]` | 1298.36 ± 21.3295 (W 78.4251) | - | - | `*` one row has no measurement here | 803.009 ± 53.0473 (W 40.1101) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 520.143 ± 4.06112 (W 3.70904) | - | - | `*` one row has no measurement here | 495.291 ± 0.281978 (W 3.82241) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n8192/b1` | 20256.1 ± 2095.93 (W 1228.22) | 233757 ± 5042.85 (W 5260.43) | 🔵 colmat 11.54× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 20793.7 ± 2622.63 (W 1257.62) | 237516 ± 1770.6 (W 6459.38) | 🔵 colmat 11.42× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 18073.9 ± 1550.91 (W 644.193) | 244932 ± 1490.49 (W 1878.4) | 🔵 colmat 13.55× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 15858.4 ± 4865.59 (W 5047.83) | 302597 ± 19380 (W 19092.5) | 🔵 colmat 19.08× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n8192/b1 [api-inclusive]` | 23444.1 ± 87.3969 (W 1888.86) | - | - | `*` one row has no measurement here | 22831.3 ± 2004.42 (W 2968.76) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 20464.9 ± 1766.21 (W 3999.69) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 19161.4 ± 959.011 (W 5248.76) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### full_piv_lu, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n4095/b1` | 1089.44 ± 7.48366 (W 2.85811) | 35633.5 ± 794.823 (W 327.362) | 🔵 colmat 32.71× faster than `lapack-mkl` |  | 636.927 ± 24.2274 (W 1.04428) | 36123.3 ± 1033.28 (W 24.2745) | 🔵 colmat 56.71× faster than `lapack-mkl` | `!` between-start range over 5% | 434.025 ± 10.0135 (W 2.47339) | 37536.3 ± 92.6132 (W 97.4993) | 🔵 colmat 86.48× faster than `lapack-mkl` |  | 431.248 ± 5.45176 (W 27.3992) | 39094.2 ± 108.955 (W 1731.97) | 🔵 colmat 90.65× faster than `lapack-mkl` |  |
| `full_piv_lu/n4095/b1 [api-inclusive]` | 1256.36 ± 23.4762 (W 34.5928) | - | - | `*` one row has no measurement here | 775.438 ± 46.231 (W 24.3005) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 519.174 ± 0.500274 (W 3.55378) | - | - | `*` one row has no measurement here | 494.924 ± 1.77573 (W 3.77119) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n4097/b1` | 1116.85 ± 48.1362 (W 6.7781) | 33994 ± 3758.06 (W 94.1132) | 🔵 colmat 30.44× faster than `lapack-mkl` | `!` between-start range over 5% | 626.518 ± 21.3239 (W 0.440456) | 35349.8 ± 714.607 (W 362.902) | 🔵 colmat 56.42× faster than `lapack-mkl` |  | 436.266 ± 4.90346 (W 3.24135) | 36481.3 ± 2216.18 (W 240.426) | 🔵 colmat 83.62× faster than `lapack-mkl` | `!` between-start range over 5% | 660.775 ± 314.891 (W 380.25) | 40137.7 ± 6.67856 (W 800.166) | 🔵 colmat 60.74× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n4097/b1 [api-inclusive]` | 1119.14 ± 81.3999 (W 53.1744) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 696.667 ± 15.7959 (W 16.9058) | - | - | `*` one row has no measurement here | 518.918 ± 6.00085 (W 6.28594) | - | - | `*` one row has no measurement here | 494.684 ± 4.52255 (W 2.3116) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n4096/b1` | 1264.2 ± 3.99853 (W 1.21007) | 1338.04 ± 16.6987 (W 18.4222) | 🔵 colmat 1.06× faster than `lapack-mkl` |  | 1229.17 ± 5.01587 (W 3.31704) | 992.631 ± 17.6877 (W 23.2743) | 🔴 colmat 1.24× slower than `lapack-mkl` |  | 1475.47 ± 3.04337 (W 3.73961) | 1045.64 ± 20.0813 (W 17.8599) | 🔴 colmat 1.41× slower than `lapack-mkl` |  | 2303.23 ± 11.173 (W 9.85335) | 1127.41 ± 3.21116 (W 10.42) | 🔴 colmat 2.04× slower than `lapack-mkl` |  |
| `eigh/n4096/b1 [api-inclusive]` | 1280.07 ± 10.8831 (W 12.2772) | - | - | `*` one row has no measurement here | 1191.18 ± 12.8073 (W 21.3153) | - | - | `*` one row has no measurement here | 1474.4 ± 69.8239 (W 57.7515) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 2291.02 ± 1.94605 (W 25.1814) | - | - | `*` one row has no measurement here |
| `eigh/n8192/b1` | 12586.2 ± 996.701 (W 403.174) | 17071.6 ± 226.369 (W 75.537) | 🔵 colmat 1.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 11915.6 ± 482.366 (W 466.386) | 13425.6 ± 224.603 (W 90.2142) | 🔵 colmat 1.13× faster than `lapack-mkl` | `!` between-start range over 5% | 11036.1 ± 206.105 (W 87.496) | 14865 ± 118.424 (W 228.876) | 🔵 colmat 1.35× faster than `lapack-mkl` |  | 11261 ± 308.378 (W 808.276) | 17840.7 ± 2506.51 (W 1488.51) | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n8192/b1 [api-inclusive]` | 15015.1 ± 45.5321 (W 608.413) | - | - | `*` one row has no measurement here | 14984.5 ± 4.11666 (W 578.807) | - | - | `*` one row has no measurement here | 15211.3 ± 19.5025 (W 110.846) | - | - | `*` one row has no measurement here | 15821.4 ± 58.9238 (W 99.2532) | - | - | `*` one row has no measurement here |

### eigh, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n4095/b1` | 1276.98 ± 7.96692 (W 1.01761) | 1288.26 ± 127.336 (W 7.96087) | · | `!` between-start range over 5%; `p` position effect over 5% | 1241.53 ± 1.69937 (W 2.63429) | 1021.76 ± 56.7148 (W 50.0991) | 🔴 colmat 1.22× slower than `lapack-mkl` | `!` between-start range over 5% | 1527.07 ± 81.2863 (W 6.93094) | 1038.32 ± 15.3519 (W 12.3182) | 🔴 colmat 1.47× slower than `lapack-mkl` | `!` between-start range over 5% | 2294.97 ± 9.09345 (W 4.20034) | 1115.28 ± 18.9797 (W 15.0374) | 🔴 colmat 2.06× slower than `lapack-mkl` |  |
| `eigh/n4095/b1 [api-inclusive]` | 1292.61 ± 6.33364 (W 25.3224) | - | - | `*` one row has no measurement here | 1201.22 ± 0.572362 (W 20.0441) | - | - | `*` one row has no measurement here | 1430.06 ± 5.44216 (W 57.5213) | - | - | `*` one row has no measurement here | 2318.39 ± 27.8106 (W 21.3588) | - | - | `*` one row has no measurement here |
| `eigh/n4097/b1` | 1110.62 ± 0.204168 (W 1.50257) | 1174.03 ± 36.8728 (W 10.8809) | 🔵 colmat 1.06× faster than `lapack-mkl` (marginal: spread 0.82 of the difference) |  | 1085.39 ± 1.98074 (W 4.36061) | 900.24 ± 7.47634 (W 27.7027) | 🔴 colmat 1.21× slower than `lapack-mkl` |  | 1527.68 ± 5.88383 (W 6.25586) | 1003.62 ± 14.5511 (W 11.9913) | 🔴 colmat 1.52× slower than `lapack-mkl` |  | 2237.78 ± 12.5669 (W 14.6202) | 1173.28 ± 124.883 (W 8.70605) | 🔴 colmat 1.91× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n4097/b1 [api-inclusive]` | 1175.61 ± 10.3446 (W 18.713) | - | - | `*` one row has no measurement here | 1093.23 ± 16.2632 (W 20.2443) | - | - | `*` one row has no measurement here | 1498.14 ± 0.929826 (W 8.79458) | - | - | `*` one row has no measurement here | 2343.08 ± 5.74916 (W 735.056) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n4096/b1` | 170.823 ± 0.167557 (W 0.242577) | 262.303 ± 49.5639 (W 10.7552) | 🔵 colmat 1.54× faster than `lapack-mkl` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 180.962 ± 0.417329 (W 0.370462) | 155.389 ± 24.0022 (W 20.1484) | · | `!` between-start range over 5%; `p` position effect over 5% | 194.144 ± 1.96366 (W 0.253768) | 191.828 ± 1.58025 (W 3.13193) | · |  | 226.869 ± 0.965525 (W 0.50215) | 166.405 ± 4.67323 (W 4.1746) | 🔴 colmat 1.36× slower than `lapack-mkl` |  |
| `qr_factor/n8192/b1` | 1200.22 ± 9.08131 (W 2.97053) | 1288.97 ± 120.551 (W 10.5582) | · | `!` between-start range over 5%; `p` position effect over 5% | 1013.68 ± 8.45278 (W 1.31839) | 991.475 ± 42.3429 (W 50.0096) | · | `!` between-start range over 5% | 1092.23 ± 0.0733963 (W 0.777919) | 1462.31 ± 75.2772 (W 48.9438) | 🔵 colmat 1.34× faster than `lapack-mkl` | `!` between-start range over 5% | 1204.49 ± 6.15044 (W 1.2054) | 1141.06 ± 59.6049 (W 95.6591) | · | `!` between-start range over 5% |

### qr_factor, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/8192x512/b1` | 54.2196 ± 0.0762282 (W 0.0619222) | 71.2085 ± 55.5056 (W 56.1954) | · | `!` between-start range over 5%; `p` position effect over 5% | 58.9375 ± 0.237958 (W 0.162788) | 67.7703 ± 63.3506 (W 8.25944) | · | `!` between-start range over 5%; `p` position effect over 5% | 62.9428 ± 0.017095 (W 0.157082) | 28.3331 ± 1.12962 (W 0.615586) | 🔴 colmat 2.22× slower than `lapack-mkl` | `!` between-start range over 5% | 79.4301 ± 0.77018 (W 0.585098) | 25.0835 ± 0.183459 (W 0.676651) | 🔴 colmat 3.17× slower than `lapack-mkl` |  |

### qr_factor, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/512x8192/b1` | 12.1154 ± 0.0255669 (W 0.0597603) | 11.1502 ± 0.486001 (W 20.9421) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 11.1829 ± 0.0157466 (W 0.0266131) | 9.25852 ± 2.80433 (W 0.0604682) | · | `!` between-start range over 5%; `p` position effect over 5% | 8.93204 ± 0.025098 (W 0.0476107) | 5.09499 ± 0.200695 (W 0.154539) | 🔴 colmat 1.75× slower than `lapack-mkl` | `!` between-start range over 5% | 22.4759 ± 15.5002 (W 20.5451) | 5.2271 ± 0.0135581 (W 0.233942) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |

### qr_factor, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n4095/b1` | 160.911 ± 0.0855345 (W 0.377601) | 196.112 ± 2.09847 (W 62.6244) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 172.021 ± 0.872923 (W 0.211588) | 142.562 ± 15.3865 (W 1.28173) | 🔴 colmat 1.21× slower than `lapack-mkl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 182.275 ± 1.23171 (W 0.285718) | 191.164 ± 5.40725 (W 2.20369) | · |  | 217.248 ± 1.40863 (W 1.56597) | 160.249 ± 9.78593 (W 2.73713) | 🔴 colmat 1.36× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n4097/b1` | 162.295 ± 0.241179 (W 0.216054) | 203.675 ± 8.04057 (W 1.55304) | 🔵 colmat 1.25× faster than `lapack-mkl` | `!` between-start range over 5% | 174.695 ± 0.944671 (W 0.208658) | 126.473 ± 16.3352 (W 0.984234) | 🔴 colmat 1.38× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 186.576 ± 0.305309 (W 0.47267) | 191.339 ± 5.43163 (W 2.9163) | · |  | 221.445 ± 1.9228 (W 0.306667) | 169.549 ± 0.204201 (W 11.4697) | 🔴 colmat 1.31× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n4096/b1` | 330.491 ± 1.67533 (W 6.22923) | 538.412 ± 32.4941 (W 34.8189) | 🔵 colmat 1.63× faster than `lapack-mkl` | `!` between-start range over 5% | 297.1 ± 1.99874 (W 0.773028) | 338.649 ± 16.5511 (W 2.32581) | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5% | 350.55 ± 2.21347 (W 2.71151) | 307.296 ± 3.01997 (W 3.82713) | 🔴 colmat 1.14× slower than `lapack-mkl` |  | 360.029 ± 5.25389 (W 4.49204) | 237.583 ± 2.73629 (W 3.70607) | 🔴 colmat 1.52× slower than `lapack-mkl` |  |
| `qr/n4096/b1 [api-inclusive]` | 435.686 ± 0.293297 (W 2.03033) | - | - | `*` one row has no measurement here | 383.811 ± 0.0105246 (W 0.699664) | - | - | `*` one row has no measurement here | 407.146 ± 2.13229 (W 1.59896) | - | - | `*` one row has no measurement here | 431.301 ± 1.32612 (W 1.31227) | - | - | `*` one row has no measurement here |
| `qr/n8192/b1` | 2297.26 ± 5.78068 (W 183.759) | 2804.86 ± 120.963 (W 5.9612) | 🔵 colmat 1.22× faster than `lapack-mkl` | `!` between-start range over 5% | 2091.69 ± 4.76818 (W 290.539) | 1743.98 ± 45.3954 (W 65.9281) | 🔴 colmat 1.20× slower than `lapack-mkl` (marginal: spread 0.84 of the difference) |  | 2261.26 ± 10.4974 (W 6.3191) | 1839.42 ± 2.3978 (W 255.07) | 🔴 colmat 1.23× slower than `lapack-mkl` (marginal: spread 0.60 of the difference) |  | 2254.85 ± 2.67997 (W 43.2203) | 1846.65 ± 273.761 (W 305.288) | 🔴 colmat 1.22× slower than `lapack-mkl` (marginal: spread 0.95 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n8192/b1 [api-inclusive]` | 3078.49 ± 39.2396 (W 4.11357) | - | - | `*` one row has no measurement here | 2538.44 ± 14.8318 (W 4.90588) | - | - | `*` one row has no measurement here | 2617 ± 3.98457 (W 2.32693) | - | - | `*` one row has no measurement here | 2648.45 ± 8.77457 (W 2.54953) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/8192x512/b1` | 73.2696 ± 0.314138 (W 0.147828) | 78.8699 ± 37.9604 (W 141.596) | · | `!` between-start range over 5%; `p` position effect over 5% | 81.5557 ± 1.56787 (W 0.240001) | 35.4742 ± 0.309719 (W 45.8689) | 🔴 colmat 2.30× slower than `lapack-mkl` (marginal: spread 1.00 of the difference) |  | 74.8605 ± 0.179203 (W 0.142376) | 41.2027 ± 0.538475 (W 0.282941) | 🔴 colmat 1.82× slower than `lapack-mkl` |  | 92.0525 ± 0.303945 (W 0.647396) | 36.902 ± 2.63062 (W 1.68343) | 🔴 colmat 2.49× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/8192x512/b1 [api-inclusive]` | 85.9801 ± 0.402656 (W 0.265897) | - | - | `*` one row has no measurement here | 89.8468 ± 0.0765273 (W 0.180472) | - | - | `*` one row has no measurement here | 89.3394 ± 0.0322462 (W 0.366548) | - | - | `*` one row has no measurement here | 109.583 ± 2.13939 (W 1.31641) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/512x8192/b1` | 12.6154 ± 0.0181719 (W 0.080093) | 14.4416 ± 5.47962 (W 13.3306) | · | `!` between-start range over 5%; `p` position effect over 5% | 11.6197 ± 0.0133537 (W 0.0537367) | 13.4045 ± 7.92381 (W 1.10785) | · | `!` between-start range over 5%; `p` position effect over 5% | 9.44123 ± 0.0211326 (W 0.0687733) | 7.96403 ± 3.46196 (W 0.778343) | · | `!` between-start range over 5%; `p` position effect over 5% | 30.6118 ± 26.0878 (W 30.9284) | 5.79967 ± 0.42506 (W 0.107219) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/512x8192/b1 [api-inclusive]` | 22.0733 ± 0.138873 (W 0.0532158) | - | - | `*` one row has no measurement here | 21.8492 ± 0.0996922 (W 0.0765475) | - | - | `*` one row has no measurement here | 19.9303 ± 0.330743 (W 0.0823177) | - | - | `*` one row has no measurement here | 42.5338 ± 26.9551 (W 20.7306) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### qr, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n4095/b1` | 301.179 ± 0.643724 (W 1.49863) | 425.388 ± 14.8267 (W 15.1496) | 🔵 colmat 1.41× faster than `lapack-mkl` |  | 277.508 ± 7.471 (W 0.643897) | 275.126 ± 5.43689 (W 1.78703) | · |  | 317.164 ± 2.18383 (W 2.13081) | 267.993 ± 12.2854 (W 1.40126) | 🔴 colmat 1.18× slower than `lapack-mkl` | `!` between-start range over 5% | 339.41 ± 5.38727 (W 2.4506) | 212.874 ± 0.478003 (W 3.15231) | 🔴 colmat 1.59× slower than `lapack-mkl` |  |
| `qr/n4095/b1 [api-inclusive]` | 434.289 ± 1.32263 (W 1.56556) | - | - | `*` one row has no measurement here | 382.223 ± 0.426385 (W 0.581035) | - | - | `*` one row has no measurement here | 405.615 ± 1.49685 (W 2.11277) | - | - | `*` one row has no measurement here | 428.618 ± 1.1367 (W 9.80173) | - | - | `*` one row has no measurement here |
| `qr/n4097/b1` | 303.713 ± 1.85095 (W 1.01581) | 424.581 ± 23.2639 (W 15.1939) | 🔵 colmat 1.40× faster than `lapack-mkl` | `!` between-start range over 5% | 275.765 ± 0.701258 (W 0.999098) | 277.405 ± 6.87819 (W 1.48767) | · |  | 321.194 ± 1.73309 (W 1.85951) | 270.354 ± 0.213979 (W 2.62099) | 🔴 colmat 1.19× slower than `lapack-mkl` |  | 341.34 ± 6.69637 (W 2.90687) | 220.636 ± 11.2089 (W 4.32533) | 🔴 colmat 1.55× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n4097/b1 [api-inclusive]` | 404.736 ± 0.473395 (W 1.14974) | - | - | `*` one row has no measurement here | 363.793 ± 1.49298 (W 0.694163) | - | - | `*` one row has no measurement here | 385.386 ± 0.389747 (W 0.593581) | - | - | `*` one row has no measurement here | 417.298 ± 1.72913 (W 9.48491) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n4096/b1` | 3402.96 ± 71.4797 (W 39.3743) | 1278.93 ± 31.1973 (W 7.47165) | 🔴 colmat 2.66× slower than `lapack-mkl` |  | 2732.58 ± 41.0152 (W 0.597661) | 1238.77 ± 19.6185 (W 47.3942) | 🔴 colmat 2.21× slower than `lapack-mkl` |  | 2822.82 ± 32.6981 (W 0.710695) | 1681.09 ± 32.0084 (W 14.4679) | 🔴 colmat 1.68× slower than `lapack-mkl` |  | 3623.91 ± 29.1318 (W 2.67909) | 1697.92 ± 4.24828 (W 43.3231) | 🔴 colmat 2.13× slower than `lapack-mkl` |  |
| `svd_values/n4096/b1 [api-inclusive]` | 3440.08 ± 95.3148 (W 22.9235) | - | - | `*` one row has no measurement here | 2774.59 ± 7.92376 (W 22.3638) | - | - | `*` one row has no measurement here | 2951.05 ± 9.36278 (W 12.8575) | - | - | `*` one row has no measurement here | 3614.8 ± 27.636 (W 30.5765) | - | - | `*` one row has no measurement here |
| `svd_values/n8192/b1` | 38059.1 ± 486.228 (W 612.921) | 8388.27 ± 18.5598 (W 34.1618) | 🔴 colmat 4.54× slower than `lapack-mkl` |  | 37004.8 ± 8225.58 (W 2133.49) | 6903.1 ± 7.38558 (W 181.094) | 🔴 colmat 5.36× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 39368.5 ± 1451.4 (W 149.523) | 7926.67 ± 847.344 (W 34.1683) | 🔴 colmat 4.97× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 32269 ± 1532.17 (W 1111.1) | 8296.48 ± 2587.66 (W 3761.6) | 🔴 colmat 3.89× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n8192/b1 [api-inclusive]` | 44255.3 ± 790 (W 2863.05) | - | - | `*` one row has no measurement here | 46562.9 ± 1290.68 (W 5144.82) | - | - | `*` one row has no measurement here | 45566.3 ± 47.9271 (W 5662.67) | - | - | `*` one row has no measurement here | 42067.2 ± 623.214 (W 2244) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/8192x512/b1` | 91.6428 ± 0.184071 (W 0.189071) | 121.416 ± 84.3272 (W 41.2293) | · | `!` between-start range over 5%; `p` position effect over 5% | 107.874 ± 0.0919939 (W 0.23558) | 66.1459 ± 12.3103 (W 11.0739) | 🔴 colmat 1.63× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 115.264 ± 0.988098 (W 0.370226) | 66.9441 ± 0.359871 (W 0.55014) | 🔴 colmat 1.72× slower than `lapack-mkl` |  | 147.591 ± 1.16968 (W 1.74709) | 73.4259 ± 2.83829 (W 0.758819) | 🔴 colmat 2.01× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/8192x512/b1 [api-inclusive]` | 95.5807 ± 0.2259 (W 0.50571) | - | - | `*` one row has no measurement here | 111.355 ± 0.024823 (W 0.170781) | - | - | `*` one row has no measurement here | 120.275 ± 0.157575 (W 0.380269) | - | - | `*` one row has no measurement here | 152.203 ± 1.06159 (W 0.927351) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/512x8192/b1` | 121.37 ± 4.72164 (W 0.980887) | 422.072 ± 16.3134 (W 122.534) | 🔵 colmat 3.48× faster than `lapack-mkl` | `!` between-start range over 5% | 164.645 ± 17.5994 (W 3.29391) | 348.028 ± 72.1611 (W 48.1813) | 🔵 colmat 2.11× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 145.75 ± 7.1902 (W 1.11808) | 395.016 ± 35.6171 (W 2.82249) | 🔵 colmat 2.71× faster than `lapack-mkl` | `!` between-start range over 5% | 211.262 ± 6.75902 (W 7.11232) | 390.603 ± 8.16826 (W 1.70558) | 🔵 colmat 1.85× faster than `lapack-mkl` |  |
| `svd_values/512x8192/b1 [api-inclusive]` | 122.179 ± 2.21402 (W 1.06687) | - | - | `*` one row has no measurement here | 167.585 ± 8.54059 (W 3.37957) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 145.279 ± 0.209059 (W 1.49541) | - | - | `*` one row has no measurement here | 201.569 ± 4.89473 (W 5.10507) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n4095/b1` | 3412.85 ± 57.2944 (W 56.7158) | 1304.49 ± 12.6266 (W 62.4236) | 🔴 colmat 2.62× slower than `lapack-mkl` |  | 2690.26 ± 23.5173 (W 0.780981) | 1470.59 ± 0.875257 (W 30.2052) | 🔴 colmat 1.83× slower than `lapack-mkl` |  | 2847.08 ± 36.4067 (W 0.638393) | 1847.61 ± 108.054 (W 41.1876) | 🔴 colmat 1.54× slower than `lapack-mkl` | `!` between-start range over 5% | 3643.2 ± 9.04641 (W 4.91974) | 1723.05 ± 19.5811 (W 68.1098) | 🔴 colmat 2.11× slower than `lapack-mkl` |  |
| `svd_values/n4095/b1 [api-inclusive]` | 3578.88 ± 18.7431 (W 7.08534) | - | - | `*` one row has no measurement here | 2716.45 ± 11.3342 (W 39.7657) | - | - | `*` one row has no measurement here | 2919.07 ± 29.8639 (W 13.3673) | - | - | `*` one row has no measurement here | 3672.61 ± 18.3098 (W 26.4155) | - | - | `*` one row has no measurement here |
| `svd_values/n4097/b1` | 3341.71 ± 79.4018 (W 56.0617) | 1305.42 ± 37.463 (W 10.5044) | 🔴 colmat 2.56× slower than `lapack-mkl` |  | 2757.52 ± 191.742 (W 0.897654) | 1516.17 ± 9.38625 (W 52.7153) | 🔴 colmat 1.82× slower than `lapack-mkl` | `!` between-start range over 5% | 2850.42 ± 41.8375 (W 1.03539) | 1821.88 ± 2.27265 (W 7.87005) | 🔴 colmat 1.56× slower than `lapack-mkl` |  | 3603.04 ± 52.6057 (W 4.33868) | 1774.14 ± 36.7381 (W 343.87) | 🔴 colmat 2.03× slower than `lapack-mkl` |  |
| `svd_values/n4097/b1 [api-inclusive]` | 3454.89 ± 66.1395 (W 32.0867) | - | - | `*` one row has no measurement here | 2743.75 ± 96.1824 (W 53.7669) | - | - | `*` one row has no measurement here | 2890.46 ± 44.5352 (W 10.1024) | - | - | `*` one row has no measurement here | 3656.6 ± 25.5752 (W 30.6488) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n4096/b1` | 4735.58 ± 148.503 (W 9.78126) | 5743.31 ± 271.412 (W 130.716) | 🔵 colmat 1.21× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 3775.67 ± 75.6818 (W 62.8657) | 4559.65 ± 117.533 (W 199.675) | 🔵 colmat 1.21× faster than `lapack-mkl` |  | 3954.18 ± 0.154914 (W 17.0887) | 4657.38 ± 82.2299 (W 109.047) | 🔵 colmat 1.18× faster than `lapack-mkl` |  | 4752.71 ± 19.722 (W 16.5276) | 4934.19 ± 310.388 (W 212.319) | · | `!` between-start range over 5% |
| `svd_thin/n4096/b1 [api-inclusive]` | 4918.95 ± 108.106 (W 131.905) | - | - | `*` one row has no measurement here | 3790.42 ± 50.9852 (W 51.8926) | - | - | `*` one row has no measurement here | 3977.71 ± 4.63399 (W 10.7793) | - | - | `*` one row has no measurement here | 4682.38 ± 17.9841 (W 37.4912) | - | - | `*` one row has no measurement here |
| `svd_thin/n8192/b1` | 46026.3 ± 1843.83 (W 1454.54) | 60096.2 ± 5652.93 (W 3203.06) | 🔵 colmat 1.31× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 43035.4 ± 2670.89 (W 2603.78) | 53296.6 ± 1662.33 (W 2731.14) | 🔵 colmat 1.24× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 45562.5 ± 7197.73 (W 637.084) | 55209.2 ± 1999.23 (W 3811.99) | · | `!` between-start range over 5%; `p` position effect over 5% | 33839.5 ± 6388.96 (W 834.784) | 41876.3 ± 3473.41 (W 2318.88) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n8192/b1 [api-inclusive]` | 50781.8 ± 2334.5 (W 1359.23) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 52323.8 ± 1973.92 (W 4899.18) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 51529.8 ± 237.386 (W 3238.23) | - | - | `*` one row has no measurement here | 47115.3 ± 37.4193 (W 1396.34) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/8192x512/b1` | 128.132 ± 0.330439 (W 0.243327) | 175.332 ± 30.2108 (W 112.419) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 148.331 ± 3.28916 (W 0.276302) | 136.463 ± 0.208302 (W 0.756073) | 🔴 colmat 1.09× slower than `lapack-mkl` |  | 147.612 ± 0.29012 (W 0.179311) | 157.85 ± 4.88227 (W 1.01138) | 🔵 colmat 1.07× faster than `lapack-mkl` (marginal: spread 0.67 of the difference) |  | 178.91 ± 0.484908 (W 1.35691) | 166.883 ± 0.680213 (W 4.2776) | 🔴 colmat 1.07× slower than `lapack-mkl` |  |
| `svd_thin/8192x512/b1 [api-inclusive]` | 135.53 ± 0.683911 (W 0.386049) | - | - | `*` one row has no measurement here | 151.301 ± 0.0745234 (W 0.430016) | - | - | `*` one row has no measurement here | 159.922 ± 0.104253 (W 0.749477) | - | - | `*` one row has no measurement here | 193.221 ± 2.37856 (W 1.36173) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/512x8192/b1` | 159.951 ± 0.20639 (W 0.490193) | 461.08 ± 53.1468 (W 30.3892) | 🔵 colmat 2.88× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 215.396 ± 9.36752 (W 4.18174) | 472.182 ± 7.35439 (W 25.1821) | 🔵 colmat 2.19× faster than `lapack-mkl` | `!` between-start range over 5% | 176.744 ± 3.26308 (W 1.02463) | 506.569 ± 89.4847 (W 5.60808) | 🔵 colmat 2.87× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 250.119 ± 0.00254912 (W 0.91392) | 443.011 ± 16.1234 (W 4.62798) | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/512x8192/b1 [api-inclusive]` | 159.747 ± 2.17619 (W 1.20938) | - | - | `*` one row has no measurement here | 204.484 ± 4.39198 (W 2.59117) | - | - | `*` one row has no measurement here | 184.291 ± 0.885831 (W 1.79696) | - | - | `*` one row has no measurement here | 245.909 ± 8.45938 (W 4.42529) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n4095/b1` | 4715.36 ± 140.86 (W 39.7043) | 4603.41 ± 7.13086 (W 34.7103) | · |  | 3674.72 ± 13.7757 (W 19.0455) | 3567.92 ± 91.6888 (W 15.5532) | · |  | 3871.49 ± 15.3886 (W 14.126) | 3501.56 ± 66.2144 (W 49.4406) | 🔴 colmat 1.11× slower than `lapack-mkl` |  | 4695.76 ± 49.7396 (W 20.395) | 3542.74 ± 238.419 (W 597.943) | 🔴 colmat 1.33× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n4095/b1 [api-inclusive]` | 4657.09 ± 82.5521 (W 60.9084) | - | - | `*` one row has no measurement here | 3795.29 ± 57.9567 (W 46.8526) | - | - | `*` one row has no measurement here | 3950.01 ± 4.28721 (W 10.1122) | - | - | `*` one row has no measurement here | 4749.7 ± 35.2001 (W 23.2536) | - | - | `*` one row has no measurement here |
| `svd_thin/n4097/b1` | 4637.49 ± 178.884 (W 41.0577) | 4675.65 ± 94.4857 (W 22.9335) | · | `!` between-start range over 5% | 3648.68 ± 3.91781 (W 12.3355) | 3325.06 ± 57.249 (W 31.4979) | 🔴 colmat 1.10× slower than `lapack-mkl` |  | 3824.91 ± 34.0826 (W 13.2925) | 3139.05 ± 48.4468 (W 52.7671) | 🔴 colmat 1.22× slower than `lapack-mkl` |  | 4753.95 ± 5.35152 (W 727.359) | 3320.74 ± 189.758 (W 73.5584) | 🔴 colmat 1.43× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n4097/b1 [api-inclusive]` | 4646.46 ± 154.014 (W 107.891) | - | - | `*` one row has no measurement here | 3748.93 ± 3.17752 (W 35.2297) | - | - | `*` one row has no measurement here | 3913.53 ± 29.8802 (W 9.94568) | - | - | `*` one row has no measurement here | 4774.62 ± 6.08103 (W 21.1253) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n4096/b1 [block(basis=4096,target=4096)]` | 245.679 ± 6.24933 (W 7.55125) | 881.626 ± 2.08371 (W 2.91714) | 🔵 colmat 3.59× faster than `lapack-mkl` |  | 167.688 ± 1.77086 (W 3.77681) | 832.209 ± 0.690476 (W 2.47361) | 🔵 colmat 4.96× faster than `lapack-mkl` |  | 176.1 ± 0.53421 (W 6.48847) | 820.879 ± 2.29107 (W 3.02049) | 🔵 colmat 4.66× faster than `lapack-mkl` |  | 155.339 ± 0.267649 (W 2.56473) | 854.099 ± 1.54929 (W 2.95756) | 🔵 colmat 5.50× faster than `lapack-mkl` |  |
| `householder_apply/n4096/b1 [sequence(basis=4096,target=4096)]` | 256.297 ± 0.00890884 (W 8.24716) | 279.035 ± 18.3127 (W 1.76266) | · | `!` between-start range over 5% | 197.218 ± 6.7673 (W 1.67868) | 178.948 ± 13.3984 (W 4.85971) | · | `!` between-start range over 5%; `p` position effect over 5% | 236.166 ± 60.6187 (W 15.2879) | 104.661 ± 1.52058 (W 19.8053) | 🔴 colmat 2.26× slower than `lapack-mkl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 198.871 ± 2.6044 (W 11.8613) | 64.8796 ± 0.510475 (W 0.333781) | 🔴 colmat 3.07× slower than `lapack-mkl` |  |
| `householder_apply/n8192/b1 [block(basis=8192,target=8192)]` | 1767.62 ± 28.6509 (W 12.3779) | 4547.73 ± 63.0411 (W 19.9633) | 🔵 colmat 2.57× faster than `lapack-mkl` |  | 1121.18 ± 1.37996 (W 8.85321) | 3942.65 ± 54.2701 (W 15.272) | 🔵 colmat 3.52× faster than `lapack-mkl` |  | 1072.27 ± 52.3274 (W 16.3177) | 4226.82 ± 14.9467 (W 87.7287) | 🔵 colmat 3.94× faster than `lapack-mkl` | `!` between-start range over 5% | 892.237 ± 5.4754 (W 20.8531) | 5367.54 ± 1623.87 (W 1018.06) | 🔵 colmat 6.02× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n8192/b1 [sequence(basis=8192,target=8192)]` | 1981.42 ± 64.5816 (W 98.992) | 1931.05 ± 60.8994 (W 43.7405) | · |  | 1196.73 ± 102.252 (W 116.113) | 1422.71 ± 57.995 (W 45.9081) | 🔵 colmat 1.19× faster than `lapack-mkl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 1411.01 ± 45.1062 (W 138.614) | 1361.15 ± 108.572 (W 74.4293) | · | `!` between-start range over 5%; `p` position effect over 5% | 1163.03 ± 321.506 (W 205.767) | 1225.82 ± 8.2803 (W 66.686) | · | `!` between-start range over 5%; `p` position effect over 5% |

### householder_apply, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/8192x512/b1 [block(basis=512,target=512)]` | 27.5447 ± 0.982608 (W 0.676279) | 21.3447 ± 6.49753 (W 0.453186) | · | `!` between-start range over 5%; `p` position effect over 5% | 27.1031 ± 0.136645 (W 0.0623384) | 21.534 ± 2.53241 (W 0.755376) | 🔴 colmat 1.26× slower than `lapack-mkl` (marginal: spread 0.64 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 35.3382 ± 5.52136 (W 0.512596) | 16.8626 ± 3.48057 (W 0.194094) | 🔴 colmat 2.10× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 31.0142 ± 0.0857226 (W 0.0800749) | 13.2804 ± 0.383953 (W 0.11767) | 🔴 colmat 2.34× slower than `lapack-mkl` |  |
| `householder_apply/8192x512/b1 [sequence(basis=512,target=512)]` | 28.9703 ± 0.360252 (W 0.200257) | 19.6618 ± 0.0282942 (W 0.0867234) | 🔴 colmat 1.47× slower than `lapack-mkl` |  | 36.0161 ± 1.77654 (W 0.900035) | 14.875 ± 4.7827 (W 0.130175) | 🔴 colmat 2.42× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 30.6971 ± 1.07779 (W 0.536854) | 9.8656 ± 0.259478 (W 0.0610781) | 🔴 colmat 3.11× slower than `lapack-mkl` |  | 32.1502 ± 1.27936 (W 2.38514) | 9.28421 ± 0.119268 (W 0.0506272) | 🔴 colmat 3.46× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `9c6aac8b0cab73b228510d4d7badf8891a34298c`
- toolkit commit: `750bc005739061161983de3b7e34116793398b7c`
- measured binary SHA-256: `971c6ff553cc0a2d36b7b1ec691f809297825c4f973570ca7505b2cf66810029`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-fat faer-kernels-ohtaka-fat-large --vendor mkl --checkout /home/k0156/k015600/work/p3.1-5job/fat-1/extern/colmat --upstream /home/k0156/k015600/work/p3.1-5job/fat-1/extern/upstream-faer --label p31-fat1-large-mkl --reps 5 --aa 2 --prime-ms 250`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-fat`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-fat/faer-kernels-ohtaka-fat-large/20261215T193924Z-p31-fat1-large-mkl/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-fat-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2025.2; kernel not reported by the vendor

**Hardware**

- CPU: `Intel Xeon Platinum 8280`
- logical CPUs: `112`
- L3: `39424K`
- L3 domains: `39424 KiB per socket: 4 domains of 28 CPUs, one per NUMA node, node k = CPUs = k mod 4`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18fat6`
- CPU sets: 16T -> `0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18`, 32T -> `0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38`, 64T -> `0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82`, 112T -> `0-111`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **declared**, process allowed `0-2,4-6,8-10,12-14,16-18,20` (16 CPUs, per NUMA node 6/5/5/0, 15 cell(s) reported); matches the declaration
  - 32T: **declared**, process allowed `0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-41` (32 CPUs, per NUMA node 11/11/10/0, 15 cell(s) reported); matches the declaration
  - 64T: **declared**, process allowed `0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44-46,48-50,52-54,56-58,60-62,64-66,68-70,72-74,76-78,80-82,84` (64 CPUs, per NUMA node 22/21/21/0, 15 cell(s) reported); matches the declaration
  - 112T: **declared**, process allowed `0-111` (112 CPUs, per NUMA node 28/28/28/28, 15 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(b) declared set** - the wrapper pinned each row to the profile's list; the site did not allocate it, and the set is a claim this harness enforced and read back.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 998994 kHz, mean 3354602.367 kHz, median 3548769.0 kHz; max 82 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (10 cell(s), 10297 sample(s))
  - 32T: min 967869 kHz, mean 3311361.566 kHz, median 3549819.0 kHz; max 85 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (10 cell(s), 8159 sample(s))
  - 64T: min 998895 kHz, mean 2973182.287 kHz, median 3118999.5 kHz; max 91 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (10 cell(s), 6283 sample(s))
  - 112T: min 998981 kHz, mean 2855745.713 kHz, median 2999679.5 kHz; max 90 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); no frequency floor declared (10 cell(s), 4778 sample(s))
</details>

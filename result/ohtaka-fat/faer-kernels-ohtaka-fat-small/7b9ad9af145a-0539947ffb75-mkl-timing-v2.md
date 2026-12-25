<!-- generated from data/results/ohtaka-fat/faer-kernels-ohtaka-fat-small/20261215T173912Z-p31-fat1-small-mkl/report.md by scripts/publish_report.py; the report below is the source of truth -->

> Our harness did not pin the vendor workers for these rows. Vendor thread placement: none pinned (MKL `lapack-mkl`, harness `9c6aac8b0cab`); thread counts: `16T, 32T, 64T, 112T` (`omp_set_num_threads`, verified via `mkl_get_max_threads`); vendor dynamic thread adjustment is unchanged (`OMP_DYNAMIC` and `MKL_DYNAMIC` not overridden).

# `faer-kernels-ohtaka-fat-small` on `ohtaka-fat`

## Summary

- hardware: `Intel Xeon Platinum 8280`, `112` logical CPUs, L3 `39424K`, profile `ohtaka-fat`, host `c18fat6`
- timestamp: `2026-12-15T18:10:35.110520Z`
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

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every timed cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.95%, worst 189.58% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 131 of 488 engine cells exceed 5% and carry `!`; median within-process relative SD 1.18%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 20.6106 ± 0.448911 (W 0.0682529) | 17.3837 ± 0.254981 (W 39.6646) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 12.9334 ± 0.261171 (W 0.10125) | 39.5747 ± 40.0237 (W 100.808) | · | `!` between-start range over 5%; `p` position effect over 5% | 10.4874 ± 0.522788 (W 0.0915482) | 10.2901 ± 4.30592 (W 0.11467) | · | `!` between-start range over 5%; `p` position effect over 5% | 8.16093 ± 0.278746 (W 0.147863) | 5.71167 ± 0.282852 (W 0.0631496) | 🔴 colmat 1.43× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 28.0712 ± 0.0949192 (W 0.143869) | 25.3325 ± 5.92067 (W 27.2259) | · | `!` between-start range over 5%; `p` position effect over 5% | 31.039 ± 0.0423727 (W 0.218229) | 12.0176 ± 0.598253 (W 0.522485) | 🔴 colmat 2.58× slower than `lapack-mkl` | `!` between-start range over 5% | 28.0931 ± 0.112315 (W 0.18564) | 12.227 ± 0.142003 (W 0.3475) | 🔴 colmat 2.30× slower than `lapack-mkl` |  | 33.9031 ± 0.0883099 (W 0.654648) | 11.725 ± 0.950611 (W 0.238641) | 🔴 colmat 2.89× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 45.8498 ± 0.0889986 (W 0.132746) | - | - | `*` one row has no measurement here | 48.9465 ± 0.0395103 (W 0.185977) | - | - | `*` one row has no measurement here | 46.1815 ± 0.542473 (W 0.1062) | - | - | `*` one row has no measurement here | 50.2356 ± 0.640596 (W 0.296112) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/2048x128/b1` | 1.4088 ± 0.00263822 (W 0.015384) | 36.931 ± 25.3143 (W 7.59924) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.69362 ± 0.00528138 (W 0.0162171) | 32.2909 ± 13.2264 (W 9.44892) | 🔵 colmat 19.07× faster than `lapack-mkl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 1.40516 ± 0.00499005 (W 0.0122452) | 0.708853 ± 0.0075618 (W 0.00778028) | 🔴 colmat 1.98× slower than `lapack-mkl` |  | 1.64026 ± 0.0166283 (W 0.0193119) | 0.713406 ± 0.00591353 (W 0.0100141) | 🔴 colmat 2.30× slower than `lapack-mkl` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.61295 ± 0.0220172 (W 0.0120431) | - | - | `*` one row has no measurement here | 1.60351 ± 0.0141711 (W 0.0141776) | - | - | `*` one row has no measurement here | 1.57976 ± 0.000255266 (W 0.0128607) | - | - | `*` one row has no measurement here | 1.63284 ± 0.0313892 (W 0.0183854) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/128x2048/b1` | 0.341097 ± 0.00335876 (W 0.0133981) | 78.0055 ± 3.02742 (W 54.7081) | 🔵 colmat 228.69× faster than `lapack-mkl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5% | 0.412513 ± 0.0139618 (W 0.0120972) | 2.89719 ± 1.84808 (W 0.0587599) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.487679 ± 0.00884308 (W 0.0105995) | 0.430097 ± 0.0311445 (W 0.0145645) | 🔴 colmat 1.13× slower than `lapack-mkl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.727707 ± 0.00871863 (W 0.016222) | 0.595259 ± 0.0436044 (W 0.0546161) | 🔴 colmat 1.22× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.666752 ± 0.00193182 (W 0.0090197) | - | - | `*` one row has no measurement here | 0.779676 ± 0.00521703 (W 0.0146308) | - | - | `*` one row has no measurement here | 0.832245 ± 0.00373565 (W 0.0124541) | - | - | `*` one row has no measurement here | 0.943396 ± 0.0180786 (W 0.0198861) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1023/b1` | 7.3096 ± 0.0634685 (W 0.0668203) | 3.65778 ± 0.00454528 (W 66.4374) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 7.92969 ± 0.194744 (W 0.183014) | 43.3241 ± 56.3759 (W 34.1894) | · | `!` between-start range over 5%; `p` position effect over 5% | 7.25518 ± 0.0258285 (W 0.117281) | 4.22889 ± 0.053313 (W 0.0592033) | 🔴 colmat 1.72× slower than `lapack-mkl` |  | 9.29468 ± 0.568662 (W 0.826646) | 3.66458 ± 0.00255124 (W 0.0196816) | 🔴 colmat 2.54× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n1023/b1 [api-inclusive]` | 8.91142 ± 0.0911256 (W 0.0226086) | - | - | `*` one row has no measurement here | 9.12631 ± 0.140772 (W 0.0795555) | - | - | `*` one row has no measurement here | 10.4529 ± 0.234002 (W 0.0640723) | - | - | `*` one row has no measurement here | 11.9738 ± 0.0277865 (W 0.558959) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 7.38867 ± 0.110546 (W 0.121073) | 3.69457 ± 0.130679 (W 0.050658) | 🔴 colmat 2.00× slower than `lapack-mkl` | `!` between-start range over 5% | 8.36374 ± 0.105868 (W 0.22791) | 21.253 ± 25.1515 (W 64.5798) | · | `!` between-start range over 5%; `p` position effect over 5% | 7.49017 ± 0.0259402 (W 0.132438) | 5.63886 ± 1.99212 (W 0.0667036) | · | `!` between-start range over 5%; `p` position effect over 5% | 9.15739 ± 0.387 (W 0.457411) | 3.69065 ± 0.0023186 (W 0.142063) | 🔴 colmat 2.48× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n1025/b1 [api-inclusive]` | 9.02734 ± 0.0609788 (W 0.0884356) | - | - | `*` one row has no measurement here | 9.09121 ± 0.0072733 (W 0.104616) | - | - | `*` one row has no measurement here | 9.85584 ± 1.24084 (W 0.0720644) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 9.62963 ± 0.0512469 (W 0.391326) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 13.3806 ± 0.0125165 (W 0.0415379) | 26.1594 ± 5.61753 (W 12.3235) | 🔵 colmat 1.96× faster than `lapack-mkl` (marginal: spread 0.96 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 10.6991 ± 0.0232002 (W 0.219626) | 16.4488 ± 1.24255 (W 3.52031) | 🔵 colmat 1.54× faster than `lapack-mkl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 10.4131 ± 0.000438406 (W 0.0507076) | 3.8651 ± 0.0846767 (W 0.0842484) | 🔴 colmat 2.69× slower than `lapack-mkl` |  | 10.7438 ± 0.0853888 (W 0.149655) | 3.71743 ± 0.0639543 (W 0.0767959) | 🔴 colmat 2.89× slower than `lapack-mkl` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 21.0268 ± 0.0684656 (W 0.0432843) | - | - | `*` one row has no measurement here | 20.3371 ± 0.526058 (W 0.0661902) | - | - | `*` one row has no measurement here | 18.857 ± 0.151389 (W 0.0253658) | - | - | `*` one row has no measurement here | 21.9299 ± 0.0541007 (W 0.0553335) | - | - | `*` one row has no measurement here |

### cholesky, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1023/b1` | 2.80715 ± 0.00245932 (W 0.0239775) | 7.05153 ± 2.48566 (W 0.163064) | 🔵 colmat 2.51× faster than `lapack-mkl` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 2.60446 ± 0.0196816 (W 0.0147204) | 2.17479 ± 1.23549 (W 0.1046) | · | `!` between-start range over 5%; `p` position effect over 5% | 2.91838 ± 0.00610445 (W 0.017391) | 1.94639 ± 0.0189908 (W 0.0448636) | 🔴 colmat 1.50× slower than `lapack-mkl` |  | 3.11332 ± 0.000793374 (W 0.0236912) | 2.18594 ± 0.0145006 (W 0.0920754) | 🔴 colmat 1.42× slower than `lapack-mkl` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 4.15183 ± 0.0142468 (W 0.0226779) | - | - | `*` one row has no measurement here | 4.06712 ± 0.0096711 (W 0.0125127) | - | - | `*` one row has no measurement here | 4.48164 ± 0.000898733 (W 0.0343915) | - | - | `*` one row has no measurement here | 4.49487 ± 0.000730441 (W 0.0270099) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 2.96524 ± 0.0123362 (W 0.0265258) | 3.69802 ± 2.83021 (W 0.332163) | · | `!` between-start range over 5%; `p` position effect over 5% | 2.7487 ± 0.0261021 (W 0.0337541) | 3.87868 ± 0.25829 (W 0.304324) | 🔵 colmat 1.41× faster than `lapack-mkl` | `!` between-start range over 5% | 3.03459 ± 0.00390252 (W 0.0206927) | 1.96477 ± 0.0371974 (W 0.0875541) | 🔴 colmat 1.54× slower than `lapack-mkl` |  | 3.18426 ± 0.0930206 (W 0.0392488) | 2.14945 ± 0.0127435 (W 0.108814) | 🔴 colmat 1.48× slower than `lapack-mkl` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 4.35718 ± 0.0159474 (W 0.0179599) | - | - | `*` one row has no measurement here | 4.20856 ± 0.0176989 (W 0.0341785) | - | - | `*` one row has no measurement here | 4.54622 ± 0.00138876 (W 0.0390903) | - | - | `*` one row has no measurement here | 4.66273 ± 0.0094724 (W 0.0726227) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n2048/b1` | 24.8432 ± 0.00995324 (W 0.157566) | 31.5532 ± 10.8284 (W 13.8577) | · | `!` between-start range over 5%; `p` position effect over 5% | 25.8401 ± 0.147556 (W 0.182382) | 14.6856 ± 0.141134 (W 0.450649) | 🔴 colmat 1.76× slower than `lapack-mkl` |  | 25.6038 ± 0.092037 (W 0.134555) | 15.0734 ± 0.272596 (W 0.408039) | 🔴 colmat 1.70× slower than `lapack-mkl` |  | 30.2285 ± 0.042309 (W 0.741321) | 14.8181 ± 0.275511 (W 0.173769) | 🔴 colmat 2.04× slower than `lapack-mkl` |  |
| `solve/n2048/b1 [api-inclusive]` | 44.6352 ± 0.843453 (W 0.13934) | - | - | `*` one row has no measurement here | 47.9826 ± 0.657806 (W 0.206894) | - | - | `*` one row has no measurement here | 45.5706 ± 0.0486687 (W 0.199734) | - | - | `*` one row has no measurement here | 50.2603 ± 0.138088 (W 0.45174) | - | - | `*` one row has no measurement here |

### solve, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1023/b1` | 6.86299 ± 0.095026 (W 0.119604) | 4.23248 ± 0.0408983 (W 43.7505) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 7.4773 ± 0.337795 (W 0.217412) | 36.7972 ± 46.1948 (W 91.4329) | · | `!` between-start range over 5%; `p` position effect over 5% | 7.53457 ± 0.044506 (W 0.114655) | 4.6832 ± 0.149614 (W 0.0450072) | 🔴 colmat 1.61× slower than `lapack-mkl` |  | 9.84109 ± 0.0201589 (W 0.552802) | 4.1908 ± 0.0194857 (W 0.0524202) | 🔴 colmat 2.35× slower than `lapack-mkl` |  |
| `solve/n1023/b1 [api-inclusive]` | 8.85757 ± 0.310743 (W 0.231056) | - | - | `*` one row has no measurement here | 9.28536 ± 0.0183148 (W 0.0741775) | - | - | `*` one row has no measurement here | 10.7273 ± 1.10873 (W 0.0749988) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 10.7087 ± 0.0975213 (W 0.245433) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 7.15005 ± 0.140915 (W 0.154747) | 4.34232 ± 0.128027 (W 37.0732) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 7.78346 ± 0.0576292 (W 0.173649) | 5.59709 ± 1.93107 (W 114.581) | · | `!` between-start range over 5%; `p` position effect over 5% | 7.97328 ± 0.0448101 (W 0.151976) | 5.64563 ± 0.854539 (W 1.68871) | 🔴 colmat 1.41× slower than `lapack-mkl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 9.94622 ± 0.63095 (W 0.416734) | 4.27657 ± 0.0413212 (W 0.0690954) | 🔴 colmat 2.33× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1025/b1 [api-inclusive]` | 8.97325 ± 0.198206 (W 0.10766) | - | - | `*` one row has no measurement here | 11.4631 ± 0.191629 (W 0.112142) | - | - | `*` one row has no measurement here | 10.7599 ± 0.943083 (W 0.111167) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 10.9713 ± 0.0384482 (W 0.222922) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n2048/b1` | 0.384276 ± 0.00440103 (W 0.00367651) | 3.18355 ± 0.25581 (W 0.101187) | 🔵 colmat 8.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.512324 ± 0.0280714 (W 0.00520393) | 1.34221 ± 0.256477 (W 0.0714201) | 🔵 colmat 2.62× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.635662 ± 0.00576504 (W 0.00653839) | 0.342343 ± 0.0100572 (W 0.00580403) | 🔴 colmat 1.86× slower than `lapack-mkl` |  | 0.857115 ± 0.0098606 (W 0.00764943) | 0.336793 ± 0.00149907 (W 0.0047218) | 🔴 colmat 2.54× slower than `lapack-mkl` |  |

### triangular_solve, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1023/b1` | 0.159082 ± 0.00832901 (W 0.00156053) | 0.880701 ± 0.299912 (W 0.0224189) | 🔵 colmat 5.54× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.210151 ± 0.00240416 (W 0.00301428) | 0.112178 ± 0.00110733 (W 0.00138732) | 🔴 colmat 1.87× slower than `lapack-mkl` |  | 0.263351 ± 0.000708521 (W 0.0044236) | 0.11311 ± 0.000913582 (W 0.00271055) | 🔴 colmat 2.33× slower than `lapack-mkl` |  | 0.332357 ± 0.0075519 (W 0.00644602) | 0.115836 ± 0.00274994 (W 0.00108207) | 🔴 colmat 2.87× slower than `lapack-mkl` |  |
| `triangular_solve/n1025/b1` | 0.171437 ± 0.00829224 (W 0.00252828) | 0.925187 ± 0.571014 (W 0.0375488) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.215372 ± 0.00489601 (W 0.00429481) | 0.108547 ± 7.07107e-05 (W 0.00194822) | 🔴 colmat 1.98× slower than `lapack-mkl` |  | 0.252765 ± 0.00694167 (W 0.00423601) | 0.11866 ± 0.00270539 (W 0.0015081) | 🔴 colmat 2.13× slower than `lapack-mkl` |  | 0.325499 ± 0.00103167 (W 0.00871852) | 0.109353 ± 0.00319683 (W 0.0025886) | 🔴 colmat 2.98× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n2048/b1` | 127.979 ± 2.23494 (W 2.00077) | 4712.53 ± 8.52047 (W 7.57705) | 🔵 colmat 36.82× faster than `lapack-mkl` |  | 96.3145 ± 0.437307 (W 0.453507) | 4951.21 ± 111.516 (W 12.5647) | 🔵 colmat 51.41× faster than `lapack-mkl` |  | 109.08 ± 1.71298 (W 0.606978) | 4954.87 ± 27.8847 (W 59.2599) | 🔵 colmat 45.42× faster than `lapack-mkl` |  | 119.605 ± 2.24684 (W 0.851443) | 5092.85 ± 23.8276 (W 39.2262) | 🔵 colmat 42.58× faster than `lapack-mkl` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 139.155 ± 2.09356 (W 2.09067) | - | - | `*` one row has no measurement here | 109.532 ± 0.708228 (W 0.526078) | - | - | `*` one row has no measurement here | 123.001 ± 2.14062 (W 1.65387) | - | - | `*` one row has no measurement here | 130.14 ± 1.62598 (W 2.1549) | - | - | `*` one row has no measurement here |

### full_piv_lu, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1023/b1` | 29.8423 ± 0.455482 (W 0.506098) | 655.623 ± 81.1063 (W 39.2644) | 🔵 colmat 21.97× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 29.8404 ± 0.0690193 (W 0.167074) | 620.508 ± 10.9399 (W 55.9145) | 🔵 colmat 20.79× faster than `lapack-mkl` |  | 39.0297 ± 0.106364 (W 0.29528) | 812.69 ± 6.9647 (W 56.4945) | 🔵 colmat 20.82× faster than `lapack-mkl` |  | 40.4213 ± 0.24248 (W 0.433615) | 677.224 ± 217.705 (W 69.0968) | 🔵 colmat 16.75× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 27.0616 ± 0.764252 (W 0.155202) | - | - | `*` one row has no measurement here | 30.0254 ± 0.216155 (W 0.194777) | - | - | `*` one row has no measurement here | 40.5715 ± 0.583408 (W 0.188063) | - | - | `*` one row has no measurement here | 42.8849 ± 1.32239 (W 0.159941) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 26.0185 ± 0.304566 (W 0.294805) | 651.403 ± 30.0813 (W 41.2275) | 🔵 colmat 25.04× faster than `lapack-mkl` | `!` between-start range over 5% | 30.0416 ± 0.838286 (W 0.421154) | 620.245 ± 49.2 (W 37.4347) | 🔵 colmat 20.65× faster than `lapack-mkl` | `!` between-start range over 5% | 36.339 ± 1.02195 (W 0.258265) | 671.175 ± 174.778 (W 52.512) | 🔵 colmat 18.47× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 41.86 ± 0.827096 (W 0.463517) | 529.424 ± 39.2045 (W 34.5188) | 🔵 colmat 12.65× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 27.1191 ± 0.0301454 (W 0.21896) | - | - | `*` one row has no measurement here | 29.6743 ± 0.223949 (W 0.25094) | - | - | `*` one row has no measurement here | 39.1506 ± 2.14814 (W 0.348953) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 41.5918 ± 0.0463657 (W 0.169151) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n2048/b1` | 258.72 ± 0.151991 (W 1.7294) | 229.378 ± 12.6485 (W 77.8238) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 294.9 ± 2.27796 (W 1.51307) | 348.304 ± 22.2812 (W 91.4761) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 398.669 ± 6.5401 (W 1.84539) | 250.602 ± 15.1455 (W 25.091) | 🔴 colmat 1.59× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 611.574 ± 4.57308 (W 3.42232) | 333.712 ± 2.23052 (W 2.8073) | 🔴 colmat 1.83× slower than `lapack-mkl` |  |
| `eigh/n2048/b1 [api-inclusive]` | 266.724 ± 2.18239 (W 2.12182) | - | - | `*` one row has no measurement here | 302.746 ± 6.08765 (W 2.30305) | - | - | `*` one row has no measurement here | 388.307 ± 13.1594 (W 10.6039) | - | - | `*` one row has no measurement here | 612.89 ± 0.341705 (W 11.6311) | - | - | `*` one row has no measurement here |

### eigh, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1023/b1` | 71.4341 ± 0.778849 (W 0.971327) | 172.338 ± 6.48065 (W 62.7599) | 🔵 colmat 2.41× faster than `lapack-mkl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5% | 76.4349 ± 3.11066 (W 1.2883) | 136.457 ± 118.581 (W 23.1585) | · | `!` between-start range over 5%; `p` position effect over 5% | 112.051 ± 4.919 (W 0.371159) | 72.3759 ± 0.556349 (W 9.2773) | 🔴 colmat 1.55× slower than `lapack-mkl` | `!` between-start range over 5% | 171.602 ± 0.62475 (W 1.52145) | 93.4171 ± 2.92888 (W 1.21571) | 🔴 colmat 1.84× slower than `lapack-mkl` |  |
| `eigh/n1023/b1 [api-inclusive]` | 75.5129 ± 1.99332 (W 1.43979) | - | - | `*` one row has no measurement here | 79.1569 ± 2.03754 (W 0.850275) | - | - | `*` one row has no measurement here | 120.419 ± 3.34081 (W 1.04428) | - | - | `*` one row has no measurement here | 177.639 ± 1.11714 (W 3.32627) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 73.5043 ± 2.01279 (W 1.00241) | 141.984 ± 44.3404 (W 39.4567) | 🔵 colmat 1.93× faster than `lapack-mkl` (marginal: spread 0.92 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 77.4535 ± 1.18001 (W 0.418831) | 103.491 ± 4.12147 (W 10.0937) | 🔵 colmat 1.34× faster than `lapack-mkl` | `!` between-start range over 5% | 113.729 ± 2.52149 (W 0.447852) | 86.0183 ± 18.3628 (W 6.74083) | 🔴 colmat 1.32× slower than `lapack-mkl` (marginal: spread 0.94 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 175.759 ± 0.999674 (W 1.6422) | 96.9318 ± 2.72282 (W 0.47335) | 🔴 colmat 1.81× slower than `lapack-mkl` |  |
| `eigh/n1025/b1 [api-inclusive]` | 76.3532 ± 0.474865 (W 0.667851) | - | - | `*` one row has no measurement here | 82.4449 ± 3.71426 (W 0.562227) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 119.687 ± 2.2654 (W 1.06411) | - | - | `*` one row has no measurement here | 183.838 ± 0.888471 (W 4.04583) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 33.3709 ± 0.195408 (W 0.0656941) | 53.118 ± 3.79614 (W 10.547) | 🔵 colmat 1.59× faster than `lapack-mkl` | `!` between-start range over 5% | 40.5054 ± 0.236009 (W 0.0998423) | 45.6005 ± 1.08649 (W 76.8219) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  | 42.8682 ± 0.252366 (W 0.0923063) | 46.0481 ± 0.0503121 (W 1.29228) | 🔵 colmat 1.07× faster than `lapack-mkl` |  | 52.3634 ± 0.24076 (W 0.180501) | 42.9812 ± 2.57213 (W 1.93144) | 🔴 colmat 1.22× slower than `lapack-mkl` | `!` between-start range over 5% |

### qr_factor, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/2048x128/b1` | 3.07007 ± 0.0567022 (W 0.0273825) | 34.6655 ± 42.4718 (W 175.696) | · | `!` between-start range over 5%; `p` position effect over 5% | 3.67758 ± 0.0114509 (W 0.0157953) | 20.5613 ± 20.1649 (W 89.3572) | · | `!` between-start range over 5%; `p` position effect over 5% | 3.83466 ± 0.0270574 (W 0.0300204) | 2.00423 ± 0.104768 (W 0.0638426) | 🔴 colmat 1.91× slower than `lapack-mkl` | `!` between-start range over 5% | 4.68914 ± 0.0344757 (W 0.0810879) | 1.44199 ± 0.015673 (W 0.103521) | 🔴 colmat 3.25× slower than `lapack-mkl` |  |

### qr_factor, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/128x2048/b1` | 0.852863 ± 0.0161779 (W 0.00823156) | 0.409355 ± 0.0399261 (W 0.00703994) | 🔴 colmat 2.08× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.920015 ± 0.00179605 (W 0.0134966) | 1.25393 ± 0.0347967 (W 0.164938) | 🔵 colmat 1.36× faster than `lapack-mkl` |  | 0.903712 ± 0.0141492 (W 0.0110556) | 0.568736 ± 0.0156023 (W 0.0306303) | 🔴 colmat 1.59× slower than `lapack-mkl` |  | 1.09542 ± 0.0231146 (W 0.0329533) | 0.486822 ± 0.0211927 (W 0.0389939) | 🔴 colmat 2.25× slower than `lapack-mkl` | `!` between-start range over 5% |

### qr_factor, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1023/b1` | 8.3738 ± 0.077943 (W 0.135986) | 7.67042 ± 0.039412 (W 0.21703) | 🔴 colmat 1.09× slower than `lapack-mkl` |  | 11.1848 ± 0.223823 (W 0.0289355) | 11.7033 ± 5.99195 (W 2.3799) | · | `!` between-start range over 5%; `p` position effect over 5% | 12.2362 ± 0.297116 (W 0.040276) | 7.18864 ± 0.214358 (W 0.228475) | 🔴 colmat 1.70× slower than `lapack-mkl` |  | 15.0834 ± 0.0272088 (W 0.129835) | 7.61877 ± 0.0504874 (W 0.251351) | 🔴 colmat 1.98× slower than `lapack-mkl` |  |
| `qr_factor/n1025/b1` | 9.58667 ± 0.058564 (W 0.104732) | 7.72395 ± 0.22865 (W 0.219776) | 🔴 colmat 1.24× slower than `lapack-mkl` |  | 11.3725 ± 0.095941 (W 0.0466655) | 7.92166 ± 0.391288 (W 0.125059) | 🔴 colmat 1.44× slower than `lapack-mkl` | `!` between-start range over 5% | 12.4279 ± 0.375306 (W 0.0703112) | 7.62626 ± 0.349757 (W 0.39279) | 🔴 colmat 1.63× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 15.4532 ± 0.0389078 (W 0.108731) | 7.8043 ± 0.0393173 (W 0.3418) | 🔴 colmat 1.98× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n2048/b1` | 52.4257 ± 0.24753 (W 0.131208) | 78.4218 ± 3.02524 (W 89.7274) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 53.1821 ± 0.0915017 (W 0.104893) | 64.8099 ± 5.08706 (W 68.3973) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 54.4188 ± 0.279809 (W 0.123663) | 57.3986 ± 0.230596 (W 0.571242) | 🔵 colmat 1.05× faster than `lapack-mkl` |  | 62.8505 ± 0.0356799 (W 0.209957) | 49.3443 ± 1.26063 (W 0.535631) | 🔴 colmat 1.27× slower than `lapack-mkl` |  |
| `qr/n2048/b1 [api-inclusive]` | 81.8195 ± 0.474519 (W 0.389083) | - | - | `*` one row has no measurement here | 82.6295 ± 0.44287 (W 0.0678901) | - | - | `*` one row has no measurement here | 84.3682 ± 0.0380346 (W 0.127035) | - | - | `*` one row has no measurement here | 93.0678 ± 0.0873843 (W 1.03506) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/2048x128/b1` | 3.42799 ± 0.0705092 (W 0.0189959) | 64.1332 ± 69.3711 (W 125.283) | · | `!` between-start range over 5%; `p` position effect over 5% | 4.03575 ± 0.00643396 (W 0.0269171) | 65.211 ± 87.4178 (W 28.584) | · | `!` between-start range over 5%; `p` position effect over 5% | 4.31464 ± 0.0448313 (W 0.0219618) | 34.2334 ± 45.3304 (W 19.3865) | · | `!` between-start range over 5%; `p` position effect over 5% | 5.12982 ± 0.0391773 (W 0.0581755) | 2.08556 ± 0.0502498 (W 0.0631974) | 🔴 colmat 2.46× slower than `lapack-mkl` |  |
| `qr/2048x128/b1 [api-inclusive]` | 5.39499 ± 0.0487395 (W 0.0180281) | - | - | `*` one row has no measurement here | 5.72991 ± 0.0604343 (W 0.0238825) | - | - | `*` one row has no measurement here | 6.44223 ± 0.0246526 (W 0.0502931) | - | - | `*` one row has no measurement here | 6.99461 ± 0.654656 (W 0.0821876) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### qr, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/128x2048/b1` | 0.916562 ± 0.00587464 (W 0.0128068) | 1.06785 ± 0.75791 (W 0.0677509) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.01598 ± 0.00236457 (W 0.014538) | 0.679968 ± 0.307705 (W 0.22679) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.07983 ± 0.000201525 (W 0.0164401) | 0.62852 ± 0.0157756 (W 0.118027) | 🔴 colmat 1.72× slower than `lapack-mkl` |  | 1.26901 ± 0.0158279 (W 0.0226086) | 1.06159 ± 0.00598354 (W 0.0428301) | 🔴 colmat 1.20× slower than `lapack-mkl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.05152 ± 0.000661852 (W 0.00396366) | - | - | `*` one row has no measurement here | 1.11107 ± 0.00637881 (W 0.00909501) | - | - | `*` one row has no measurement here | 1.39886 ± 0.00504096 (W 0.0148639) | - | - | `*` one row has no measurement here | 1.40076 ± 0.0105861 (W 0.0180407) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1023/b1` | 10.9597 ± 0.15167 (W 0.03599) | 11.7829 ± 1.87181 (W 6.38148) | · | `!` between-start range over 5%; `p` position effect over 5% | 13.0607 ± 0.126265 (W 0.0466906) | 9.75005 ± 0.369134 (W 1.19747) | 🔴 colmat 1.34× slower than `lapack-mkl` | `!` between-start range over 5% | 14.274 ± 0.0768731 (W 0.070541) | 8.68375 ± 0.0512122 (W 0.146122) | 🔴 colmat 1.64× slower than `lapack-mkl` |  | 17.8681 ± 0.166797 (W 0.203539) | 9.18338 ± 0.363488 (W 0.240545) | 🔴 colmat 1.95× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n1023/b1 [api-inclusive]` | 18.3456 ± 0.280349 (W 0.0549921) | - | - | `*` one row has no measurement here | 15.7545 ± 0.157377 (W 0.0452352) | - | - | `*` one row has no measurement here | 21.8207 ± 0.142124 (W 0.154762) | - | - | `*` one row has no measurement here | 23.6661 ± 0.682198 (W 0.140085) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 12.3385 ± 0.160131 (W 0.0462673) | 14.6646 ± 0.175251 (W 2.07261) | 🔵 colmat 1.19× faster than `lapack-mkl` (marginal: spread 0.89 of the difference) |  | 13.463 ± 0.118809 (W 0.0649982) | 9.59295 ± 0.101269 (W 0.0763205) | 🔴 colmat 1.40× slower than `lapack-mkl` |  | 14.5411 ± 0.141924 (W 0.0643546) | 8.85117 ± 0.298354 (W 0.260124) | 🔴 colmat 1.64× slower than `lapack-mkl` |  | 17.7605 ± 0.0196979 (W 0.0847807) | 9.4009 ± 0.16769 (W 0.115974) | 🔴 colmat 1.89× slower than `lapack-mkl` |  |
| `qr/n1025/b1 [api-inclusive]` | 15.2997 ± 0.305689 (W 0.0370349) | - | - | `*` one row has no measurement here | 15.4612 ± 0.0582614 (W 0.0511512) | - | - | `*` one row has no measurement here | 21.2304 ± 0.21246 (W 0.0656327) | - | - | `*` one row has no measurement here | 19.1501 ± 0.0725442 (W 0.0929521) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n2048/b1` | 496.771 ± 1.8386 (W 0.541051) | 365.18 ± 0.330664 (W 68.9968) | 🔴 colmat 1.36× slower than `lapack-mkl` |  | 482.149 ± 1.73956 (W 0.385048) | 404.778 ± 112.368 (W 80.4899) | · | `!` between-start range over 5%; `p` position effect over 5% | 616.953 ± 4.34428 (W 0.435412) | 404.849 ± 22.5325 (W 1.05953) | 🔴 colmat 1.52× slower than `lapack-mkl` | `!` between-start range over 5% | 853.006 ± 0.181632 (W 2.62629) | 456.026 ± 1.84608 (W 2.30981) | 🔴 colmat 1.87× slower than `lapack-mkl` |  |
| `svd_values/n2048/b1 [api-inclusive]` | 503.559 ± 1.44865 (W 0.626348) | - | - | `*` one row has no measurement here | 494.185 ± 2.91123 (W 1.61381) | - | - | `*` one row has no measurement here | 621.844 ± 6.47822 (W 0.648741) | - | - | `*` one row has no measurement here | 855.883 ± 2.18941 (W 3.58464) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/2048x128/b1` | 7.09148 ± 0.151316 (W 0.123162) | 44.598 ± 52.8468 (W 90.6689) | · | `!` between-start range over 5%; `p` position effect over 5% | 7.307 ± 0.294509 (W 0.135582) | 41.7064 ± 46.8206 (W 87.3972) | · | `!` between-start range over 5%; `p` position effect over 5% | 8.06302 ± 0.0621837 (W 0.0936061) | 28.8297 ± 35.3626 (W 21.7512) | · | `!` between-start range over 5%; `p` position effect over 5% | 9.32075 ± 0.344845 (W 0.298554) | 3.88711 ± 0.277243 (W 0.0937442) | 🔴 colmat 2.40× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 7.35302 ± 0.318241 (W 0.158491) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 7.06932 ± 0.677104 (W 0.0913338) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 7.94079 ± 0.0290536 (W 0.134745) | - | - | `*` one row has no measurement here | 9.00568 ± 0.320004 (W 0.259631) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_values, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/128x2048/b1` | 7.64793 ± 0.00860054 (W 0.119189) | 48.1588 ± 9.44138 (W 9.38557) | 🔵 colmat 6.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 8.23773 ± 0.196233 (W 0.143391) | 33.2712 ± 8.84452 (W 11.9186) | 🔵 colmat 4.04× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 9.01347 ± 0.0316367 (W 0.182655) | 30.5694 ± 6.50272 (W 0.0980805) | 🔵 colmat 3.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 10.3215 ± 0.258496 (W 0.213827) | 27.0012 ± 0.0428344 (W 0.0869317) | 🔵 colmat 2.62× faster than `lapack-mkl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 7.89981 ± 0.0659087 (W 0.228433) | - | - | `*` one row has no measurement here | 8.17381 ± 0.00282489 (W 0.177076) | - | - | `*` one row has no measurement here | 8.96099 ± 0.455083 (W 0.104921) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 8.99879 ± 0.031904 (W 0.0911353) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1023/b1` | 110.973 ± 1.64841 (W 0.218143) | 217.379 ± 10.9745 (W 71.4633) | 🔵 colmat 1.96× faster than `lapack-mkl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5% | 119.59 ± 0.744018 (W 0.159212) | 179.574 ± 3.02713 (W 46.8584) | 🔵 colmat 1.50× faster than `lapack-mkl` (marginal: spread 0.78 of the difference) |  | 161.635 ± 6.86336 (W 0.229096) | 150.849 ± 53.0149 (W 19.4408) | · | `!` between-start range over 5%; `p` position effect over 5% | 211.835 ± 1.03102 (W 1.52041) | 132.213 ± 1.20942 (W 0.925411) | 🔴 colmat 1.60× slower than `lapack-mkl` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 114.416 ± 1.29867 (W 1.06666) | - | - | `*` one row has no measurement here | 120.161 ± 0.395876 (W 0.233548) | - | - | `*` one row has no measurement here | 165.539 ± 4.60675 (W 1.29705) | - | - | `*` one row has no measurement here | 207.941 ± 0.273415 (W 2.29319) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 114.086 ± 0.144173 (W 0.270887) | 174.13 ± 71.3606 (W 93.9813) | · | `!` between-start range over 5%; `p` position effect over 5% | 120.215 ± 0.680869 (W 0.304762) | 161.751 ± 84.1335 (W 61.1495) | · | `!` between-start range over 5%; `p` position effect over 5% | 162.876 ± 4.57815 (W 0.209178) | 113.576 ± 3.75341 (W 31.3829) | 🔴 colmat 1.43× slower than `lapack-mkl` (marginal: spread 0.64 of the difference) |  | 211.803 ± 0.617526 (W 0.538594) | 134.825 ± 2.16138 (W 5.57978) | 🔴 colmat 1.57× slower than `lapack-mkl` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 114.179 ± 1.13295 (W 0.431673) | - | - | `*` one row has no measurement here | 120.665 ± 2.65013 (W 0.3711) | - | - | `*` one row has no measurement here | 165.169 ± 3.06023 (W 1.00361) | - | - | `*` one row has no measurement here | 209.936 ± 0.33908 (W 2.32157) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n2048/b1` | 742.58 ± 2.15745 (W 1.58029) | 844.002 ± 42.3348 (W 13.3527) | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5% | 699.184 ± 0.733449 (W 1.43613) | 798.884 ± 19.7186 (W 80.3215) | 🔵 colmat 1.14× faster than `lapack-mkl` (marginal: spread 0.81 of the difference) |  | 851.514 ± 10.8106 (W 3.93251) | 931.793 ± 9.66563 (W 1.88003) | 🔵 colmat 1.09× faster than `lapack-mkl` |  | 1098.62 ± 2.92331 (W 3.55149) | 988.443 ± 39.3031 (W 3.03616) | 🔴 colmat 1.11× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 752.258 ± 3.40246 (W 3.06549) | - | - | `*` one row has no measurement here | 714.035 ± 4.76504 (W 0.633892) | - | - | `*` one row has no measurement here | 849.825 ± 0.512433 (W 0.868562) | - | - | `*` one row has no measurement here | 1107.32 ± 2.44153 (W 1.78312) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/2048x128/b1` | 8.78063 ± 0.188851 (W 0.0955781) | 175.667 ± 187.66 (W 105.13) | · | `!` between-start range over 5%; `p` position effect over 5% | 9.10655 ± 0.0653204 (W 0.12644) | 132.686 ± 168.66 (W 171.814) | · | `!` between-start range over 5%; `p` position effect over 5% | 10.5709 ± 0.0384914 (W 0.08232) | 8.75634 ± 0.523169 (W 0.0469441) | 🔴 colmat 1.21× slower than `lapack-mkl` | `!` between-start range over 5% | 11.6776 ± 0.20632 (W 0.116737) | 10.6299 ± 0.997368 (W 0.132865) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 9.17139 ± 0.321201 (W 0.125927) | - | - | `*` one row has no measurement here | 9.48173 ± 0.0835171 (W 0.145878) | - | - | `*` one row has no measurement here | 10.9052 ± 0.0785164 (W 0.132802) | - | - | `*` one row has no measurement here | 12.0486 ± 0.40995 (W 0.13032) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-wide

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/128x2048/b1` | 9.54501 ± 0.288136 (W 0.158616) | 60.2957 ± 17.6014 (W 14.3309) | 🔵 colmat 6.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 10.1624 ± 0.100853 (W 0.166937) | 65.3563 ± 6.23888 (W 2.85958) | 🔵 colmat 6.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 11.366 ± 0.149068 (W 0.140956) | 38.7057 ± 5.00252 (W 11.9217) | 🔵 colmat 3.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 12.528 ± 0.176549 (W 0.140141) | 32.4842 ± 0.106567 (W 0.138262) | 🔵 colmat 2.59× faster than `lapack-mkl` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 9.80795 ± 0.296225 (W 0.14323) | - | - | `*` one row has no measurement here | 10.5901 ± 0.0890481 (W 0.139453) | - | - | `*` one row has no measurement here | 11.6102 ± 0.0880461 (W 0.130168) | - | - | `*` one row has no measurement here | 12.8761 ± 0.116851 (W 0.235869) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-boundary

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1023/b1` | 167.702 ± 1.31796 (W 0.372321) | 254.985 ± 3.73937 (W 72.0378) | 🔵 colmat 1.52× faster than `lapack-mkl` (marginal: spread 0.83 of the difference) |  | 176.732 ± 0.714017 (W 0.443438) | 270.81 ± 46.2533 (W 20.2628) | 🔵 colmat 1.53× faster than `lapack-mkl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 223.662 ± 3.73944 (W 0.861578) | 192.966 ± 5.33893 (W 4.70032) | 🔴 colmat 1.16× slower than `lapack-mkl` |  | 278.24 ± 0.102851 (W 0.612665) | 228.371 ± 16.018 (W 20.5359) | 🔴 colmat 1.22× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 174.364 ± 0.933015 (W 0.646051) | - | - | `*` one row has no measurement here | 182.708 ± 1.02693 (W 0.471628) | - | - | `*` one row has no measurement here | 229.879 ± 5.18354 (W 0.895123) | - | - | `*` one row has no measurement here | 282.29 ± 1.59845 (W 1.69033) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 171.886 ± 1.10541 (W 0.535632) | 251.017 ± 32.9816 (W 55.1288) | 🔵 colmat 1.46× faster than `lapack-mkl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 179.854 ± 2.89259 (W 0.439623) | 264.939 ± 66.7081 (W 21.1397) | · | `!` between-start range over 5%; `p` position effect over 5% | 222.67 ± 0.364051 (W 0.793168) | 193.539 ± 2.02828 (W 10.2524) | 🔴 colmat 1.15× slower than `lapack-mkl` |  | 284.565 ± 0.776982 (W 0.740018) | 223.943 ± 8.30095 (W 9.84432) | 🔴 colmat 1.27× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 178.246 ± 0.406353 (W 0.644523) | - | - | `*` one row has no measurement here | 184.834 ± 0.0773483 (W 0.358148) | - | - | `*` one row has no measurement here | 230.115 ± 1.12475 (W 0.604277) | - | - | `*` one row has no measurement here | 287.71 ± 0.043748 (W 1.41177) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 35.6661 ± 2.17476 (W 1.64374) | 131.689 ± 8.61511 (W 22.7652) | 🔵 colmat 3.69× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 26.8495 ± 0.273457 (W 0.0592321) | 142.844 ± 28.6777 (W 6.17136) | 🔵 colmat 5.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 27.0351 ± 1.23308 (W 0.325544) | 127.872 ± 13.7573 (W 3.51083) | 🔵 colmat 4.73× faster than `lapack-mkl` | `!` between-start range over 5% | 29.3104 ± 0.623611 (W 0.132571) | 121.221 ± 26.3233 (W 3.0758) | 🔵 colmat 4.14× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 34.9223 ± 0.232661 (W 1.68701) | 25.6191 ± 0.0479645 (W 0.0479912) | 🔴 colmat 1.36× slower than `lapack-mkl` |  | 27.3854 ± 0.0221445 (W 0.540724) | 13.9093 ± 0.156333 (W 0.176591) | 🔴 colmat 1.97× slower than `lapack-mkl` |  | 39.9993 ± 3.39873 (W 0.597144) | 9.95934 ± 0.771407 (W 0.032819) | 🔴 colmat 4.02× slower than `lapack-mkl` | `!` between-start range over 5% | 48.1353 ± 1.9061 (W 3.51604) | 7.54761 ± 0.143909 (W 0.120746) | 🔴 colmat 6.38× slower than `lapack-mkl` | `!` between-start range over 5% |

### householder_apply, linalg-ohtaka-tall

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 0.850123 ± 0.00282348 (W 0.0346944) | 0.850988 ± 0.313304 (W 0.00969342) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.0925 ± 0.0322773 (W 0.0120033) | 2.05529 ± 0.586772 (W 0.583472) | 🔵 colmat 1.88× faster than `lapack-mkl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.954097 ± 0.0238599 (W 0.0273309) | 0.811311 ± 0.331623 (W 0.0100308) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.12478 ± 0.0423062 (W 0.022947) | 1.35381 ± 0.0848316 (W 0.0172126) | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 0.875081 ± 0.0448992 (W 0.035253) | 0.408977 ± 0.00427305 (W 0.0034612) | 🔴 colmat 2.14× slower than `lapack-mkl` | `!` between-start range over 5% | 1.12236 ± 0.000829436 (W 0.00831472) | 0.984166 ± 0.250645 (W 0.026276) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.00685 ± 0.0151625 (W 0.0334835) | 0.712643 ± 0.29616 (W 0.0147475) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.10443 ± 0.0279682 (W 0.0330389) | 0.550188 ± 0.0142532 (W 0.018171) | 🔴 colmat 2.01× slower than `lapack-mkl` |  |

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
- command: `scripts/record_run.py ohtaka-fat faer-kernels-ohtaka-fat-small --vendor mkl --checkout /home/k0156/k015600/work/p3.1-5job/fat-1/extern/colmat --upstream /home/k0156/k015600/work/p3.1-5job/fat-1/extern/upstream-faer --label p31-fat1-small-mkl --reps 5 --aa 2 --prime-ms 250`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-fat`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-fat/faer-kernels-ohtaka-fat-small/20261215T173912Z-p31-fat1-small-mkl/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-fat-small.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 16T: min 999324 kHz, mean 3223346.964 kHz, median 3499999.0 kHz; max 76 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (10 cell(s), 262 sample(s))
  - 32T: min 999273 kHz, mean 3258031.628 kHz, median 3493546.5 kHz; max 78 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (10 cell(s), 212 sample(s))
  - 64T: min 999206 kHz, mean 2869341.842 kHz, median 2944834.0 kHz; max 83 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (10 cell(s), 169 sample(s))
  - 112T: min 999206 kHz, mean 2718246.531 kHz, median 2851626.0 kHz; max 76 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); no frequency floor declared (10 cell(s), 133 sample(s))
</details>

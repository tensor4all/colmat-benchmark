# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T07:59:08.991862Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `aocl` 5.2.0, linked shared, kernel `blis=zen5, flame=avx512`, openmp threading, config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.11%, worst 487.23% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 121 of 1128 engine cells exceed 5% and carry `!`; median within-process relative SD 0.54%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001 ± 1.1547e-05 (W 4.32435e-05) | 0.00228 ± 4.16333e-05 (W 0.000143979) | 0.00091 ± 5.7735e-06 (W 3.27109e-05) | 🔵 colmat 2.28× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00173 ± 4e-05 (W 2.88097e-05) | 0.0046 ± 7.84241e-05 (W 8.52596e-05) | 0.00312 ± 2e-05 (W 8.72135e-05) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00357 ± 8.32666e-05 (W 7.24514e-05) | 0.009479 ± 0.000131493 (W 0.000107923) | 0.00496 ± 3.10966e-05 (W 0.000147503) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007319 ± 1.0504e-05 (W 2.86583e-05) | 0.069568 ± 0.016898 (W 0.0148773) | 0.00882 ± 1.0504e-05 (W 7.5454e-05) | 🔵 colmat 9.51× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021119 ± 6.4291e-05 (W 5.37047e-05) | 0.114756 ± 0.025955 (W 0.0193593) | 0.02162 ± 5.27289e-05 (W 0.00017067) | 🔵 colmat 5.43× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.052099 ± 0.000344137 (W 0.000182738) | 0.104787 ± 0.0309001 (W 0.0246185) | 0.052298 ± 0.00126834 (W 0.000275275) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.159865 ± 0.000588586 (W 0.000348898) | 0.245553 ± 0.00218072 (W 0.00494775) | 0.175394 ± 0.00456414 (W 0.00210609) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.415827 ± 0.00182179 (W 0.00309587) | 0.474115 ± 0.00413058 (W 0.00509945) | 0.813705 ± 0.126644 (W 0.00442713) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.33803 ± 0.00512239 (W 0.00633227) | 1.34087 ± 0.00680216 (W 0.00812924) | 1.57 ± 0.0352041 (W 0.00493136) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068068 ± 0.00661979 (W 0.000447887) | 0.187834 ± 0.000318957 (W 0.00130418) | 0.073028 ± 0.0017287 (W 0.000703024) | 🔵 colmat 2.76× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.138845 ± 0.0152734 (W 0.00114868) | 0.139916 ± 0.000226495 (W 0.00229387) | 0.136536 ± 0.00099954 (W 0.00102544) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.050048 ± 0.000275627 (W 0.000870932) | 0.093198 ± 0.00397985 (W 0.0055479) | 0.051618 ± 0.000238607 (W 0.000145499) | 🔵 colmat 1.86× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052669 ± 0.000152513 (W 0.000238729) | 0.075427 ± 0.000317501 (W 0.000206591) | 0.063288 ± 0.000391067 (W 0.000403795) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00105 ± 0.000110604 (W 0.000155338) | 0.00239 ± 8.5049e-05 (W 0.000151493) | 0.00087 ± 0 (W 3.34664e-05) | 🔵 colmat 2.28× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00178 ± 1.73205e-05 (W 3.36155e-05) | 0.00459 ± 0.000121533 (W 0.000130676) | 0.00317 ± 3.05505e-05 (W 0.000123577) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00344 ± 4.32474e-05 (W 4.5926e-05) | 0.00962 ± 0.000164986 (W 0.000220919) | 0.00488 ± 3.17857e-05 (W 8.78305e-05) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00795 ± 5.7735e-06 (W 5.55626e-05) | 0.068038 ± 0.00181299 (W 0.0127698) | 0.00884 ± 0.000100664 (W 0.000172419) | 🔵 colmat 8.56× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022649 ± 9.84886e-05 (W 4.4891e-05) | 0.122346 ± 0.00108556 (W 0.00873116) | 0.02146 ± 5.61278e-05 (W 0.00010838) | 🔵 colmat 5.40× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.051098 ± 0.000629391 (W 6.27877e-05) | 0.134076 ± 0.0274364 (W 0.0328331) | 0.052538 ± 0.00268813 (W 0.000876206) | 🔵 colmat 2.62× faster than `faer` (marginal: spread 0.65 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.167035 ± 0.000387028 (W 0.000985727) | 0.242142 ± 0.000289517 (W 0.00869752) | 0.167464 ± 0.00110801 (W 0.00123726) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.416847 ± 0.000234307 (W 0.00372747) | 0.472695 ± 0.0046768 (W 0.0103196) | 0.548653 ± 0.126369 (W 0.00998981) | 🔵 colmat 1.13× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.34096 ± 0.000666508 (W 0.0028644) | 1.33742 ± 0.00241347 (W 0.00579635) | 1.4684 ± 0.0473219 (W 0.0035799) | · | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052538 ± 0.000246002 (W 0.000120384) | 0.754626 ± 0.00291266 (W 0.0122708) | 0.054389 ± 0.000730041 (W 0.000222462) | 🔵 colmat 14.36× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.132435 ± 0.00526738 (W 0.00843476) | 0.166355 ± 0.0145707 (W 0.0126413) | 0.166645 ± 0.00068099 (W 0.0089596) | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052749 ± 0.000164531 (W 0.000175972) | 0.075187 ± 0.000539117 (W 0.000399608) | 0.058648 ± 0.000240624 (W 0.000954191) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.049829 ± 7.07602e-05 (W 0.000189505) | 0.095647 ± 0.000588246 (W 0.00147611) | 0.051359 ± 0.000315437 (W 0.00122674) | 🔵 colmat 1.92× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 1e-05 (W 2.77489e-05) | 0.003239 ± 1.51767e-05 (W 3.08253e-05) | 0.00271 ± 7.54983e-05 (W 0.000120765) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004039 ± 9.26841e-05 (W 5.71507e-05) | 0.010519 ± 6.11583e-05 (W 9.00683e-05) | 0.005739 ± 5.56776e-05 (W 0.000127237) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010979 ± 5.64535e-05 (W 6.54698e-05) | 0.014939 ± 4.03361e-05 (W 7.93492e-05) | 0.012579 ± 0.000130564 (W 0.000146141) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025319 ± 0.000112947 (W 6.57442e-05) | 0.067637 ± 0.00377004 (W 0.00686158) | 0.028709 ± 6.9282e-05 (W 0.000133903) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078078 ± 0.000130347 (W 8.16535e-05) | 0.116296 ± 0.000709366 (W 0.00133552) | 0.084687 ± 0.000255396 (W 0.00015582) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.183944 ± 0.00157102 (W 0.00104037) | 0.218973 ± 0.0018851 (W 0.00489532) | 0.254592 ± 0.00105589 (W 0.00141619) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.63276 ± 0.00030065 (W 0.00170491) | 0.62992 ± 0.00136473 (W 0.00539167) | 0.685678 ± 0.00271986 (W 0.00184509) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49654 ± 0.000440909 (W 0.00252041) | 1.49725 ± 0.00100797 (W 0.00304674) | 2.02357 ± 0.00784018 (W 0.0041575) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.02366 ± 0.0051572 (W 0.00853483) | 5.00938 ± 0.00656575 (W 0.00332862) | 6.58088 ± 0.0308223 (W 0.0103472) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.218543 ± 0.00349806 (W 0.00121914) | 0.28889 ± 0.00108232 (W 0.00204684) | 0.245852 ± 0.00537472 (W 0.000902568) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.31805 ± 0.00253279 (W 0.00587194) | 0.288771 ± 0.00748356 (W 0.000895648) | 0.283231 ± 0.022019 (W 0.00335356) | 🔴 colmat 1.10× slower than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.187804 ± 0.000682349 (W 0.00108754) | 0.241313 ± 0.0108132 (W 0.0128775) | 0.199294 ± 0.000190841 (W 0.000204503) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194144 ± 0.000544675 (W 0.00158941) | 0.201714 ± 8.77515e-05 (W 0.00127906) | 0.239262 ± 0.00300058 (W 0.00120159) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00131 ± 2.88675e-05 (W 2.58844e-05) | 0.00325 ± 9.50438e-06 (W 2.97019e-05) | 0.00274 ± 2.88675e-05 (W 0.000130499) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004179 ± 2.52389e-05 (W 2.51436e-05) | 0.0104 ± 3.4356e-05 (W 0.000109335) | 0.0056 ± 3.60555e-05 (W 6.90652e-05) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01112 ± 5.56776e-05 (W 5.31441e-05) | 0.01498 ± 6.9282e-05 (W 0.00011692) | 0.012339 ± 1.53948e-05 (W 8.76487e-05) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024389 ± 0.000126361 (W 5.23001e-05) | 0.067507 ± 0.00954352 (W 0.011963) | 0.027739 ± 5.50757e-05 (W 0.000158808) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.079387 ± 0.000435749 (W 9.66706e-05) | 0.115307 ± 0.00126626 (W 0.00333679) | 0.080358 ± 0.000225943 (W 0.000761092) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.197004 ± 0.000246644 (W 0.000784003) | 0.219873 ± 0.00361519 (W 0.00318726) | 0.231863 ± 0.00212942 (W 0.000920724) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.633361 ± 0.00156779 (W 0.00247765) | 0.631671 ± 0.0011254 (W 0.00286823) | 0.63924 ± 0.00433474 (W 0.00143538) | · | · |  |
| `gemm/512x512x512/b1` | 1.49961 ± 0.00508826 (W 0.00251972) | 1.49648 ± 0.00352518 (W 0.00337368) | 1.75216 ± 0.0103438 (W 0.00530932) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.0289 ± 0.0117647 (W 0.00937067) | 5.0147 ± 0.00271796 (W 0.00748319) | 6.58913 ± 0.0148491 (W 0.011385) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188134 ± 0.00113315 (W 0.00105692) | 1.59652 ± 0.00650026 (W 0.0199627) | 0.205993 ± 0.000936317 (W 0.00120716) | 🔵 colmat 8.49× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.278211 ± 0.00269975 (W 0.0199475) | 0.324949 ± 0.00106113 (W 0.00173007) | 0.334309 ± 0.00197661 (W 0.0019241) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.194754 ± 0.000816891 (W 0.00125936) | 0.200254 ± 0.000502693 (W 0.0011712) | 0.209443 ± 0.00171607 (W 0.00107087) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.188594 ± 0.000293995 (W 0.00121512) | 0.215873 ± 0.00958203 (W 0.0163249) | 0.190494 ± 0.000304856 (W 0.000710563) | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.64 of the difference) | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.73205e-05 (W 2.07364e-05) | 0.00216 ± 2.3094e-05 (W 0.000211849) | 0.00239 ± 4e-05 (W 8.67756e-05) | 🔵 colmat 3.54× faster than `faer` | 🔵 colmat 3.92× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0016 ± 5.7735e-06 (W 3.89872e-05) | 0.0031 ± 6.9282e-05 (W 0.000141067) | 0.00289 ± 6.4291e-05 (W 0.000131453) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00287 ± 4.04145e-05 (W 3.36155e-05) | 0.00489 ± 1.52753e-05 (W 0.000133724) | 0.00379 ± 2.64575e-05 (W 0.000156289) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00449 ± 0.000100167 (W 7.52409e-05) | 0.046119 ± 0.000701855 (W 0.00417712) | 0.00561 ± 7.0946e-05 (W 9.75766e-05) | 🔵 colmat 10.27× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011369 ± 3.55012e-05 (W 6.3744e-05) | 0.156885 ± 0.0412821 (W 0.039273) | 0.01529 ± 3.55949e-05 (W 0.00012612) | 🔵 colmat 13.80× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025159 ± 5.56776e-05 (W 7.49353e-05) | 0.118496 ± 0.0523957 (W 0.0593484) | 0.025989 ± 0.000141067 (W 0.000195339) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079668 ± 0.00027399 (W 0.000113646) | 0.273701 ± 0.0641325 (W 0.0697488) | 0.079378 ± 5.04017e-05 (W 0.000186995) | 🔵 colmat 3.44× faster than `faer` (marginal: spread 0.64 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.196934 ± 0.000355715 (W 0.00102926) | 0.392797 ± 0.0140352 (W 0.0495994) | 0.252772 ± 0.00971517 (W 0.00124886) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.689309 ± 0.00169956 (W 0.0030697) | 0.803864 ± 0.00275959 (W 0.0119015) | 0.644829 ± 0.00130382 (W 0.00192994) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036479 ± 6.55769e-05 (W 0.000230096) | 0.179385 ± 0.000259519 (W 0.00169216) | 0.054508 ± 0.0065358 (W 0.00128147) | 🔵 colmat 4.92× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` (marginal: spread 0.63 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.0258 ± 5.23482e-05 (W 0.000217351) | 0.058108 ± 0.00150208 (W 0.00265752) | 0.029429 ± 0.000291433 (W 0.0002614) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.024749 ± 0.000460688 (W 7.12615e-05) | 0.048758 ± 0.000197477 (W 0.00110948) | 0.025379 ± 0.0001249 (W 0.000139176) | 🔵 colmat 1.97× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027039 ± 0.000650577 (W 6.76018e-05) | 0.039648 ± 0.00100251 (W 0.000869714) | 0.031779 ± 0.000520481 (W 0.00035557) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 0 (W 3.78153e-05) | 0.00226 ± 0.00018037 (W 0.000176432) | 0.00237 ± 5.68624e-05 (W 0.000106954) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 3.82× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0014 ± 2.08167e-05 (W 4.5607e-05) | 0.00309 ± 8.5049e-05 (W 0.000152217) | 0.003009 ± 0.000130641 (W 8.61522e-05) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00225 ± 2.95014e-05 (W 2.23652e-05) | 0.00501 ± 4.72582e-05 (W 0.000137048) | 0.00388 ± 8.544e-05 (W 9.88433e-05) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00401 ± 3.05505e-05 (W 4.71169e-05) | 0.046258 ± 0.00095495 (W 0.00480479) | 0.0055 ± 9.25041e-05 (W 0.000143109) | 🔵 colmat 11.54× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011429 ± 4.03361e-05 (W 3.54725e-05) | 0.157645 ± 0.00552445 (W 0.0385815) | 0.01501 ± 0.000217026 (W 0.000144382) | 🔵 colmat 13.79× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026819 ± 0.000107858 (W 6.10737e-05) | 0.113636 ± 0.0243647 (W 0.0522692) | 0.02563 ± 3.23574e-05 (W 0.000192762) | 🔵 colmat 4.24× faster than `faer` (marginal: spread 0.60 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.081847 ± 0.000268887 (W 0.00011297) | 0.269832 ± 0.0190506 (W 0.0684673) | 0.078247 ± 0.000447698 (W 0.000806059) | 🔵 colmat 3.30× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.193794 ± 0.00046343 (W 0.00189409) | 0.392638 ± 0.0113447 (W 0.0523708) | 0.241852 ± 0.00283674 (W 0.00131269) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.686838 ± 0.00254327 (W 0.00274918) | 0.801965 ± 0.0039975 (W 0.0063116) | 0.657159 ± 0.00305358 (W 0.00143587) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045569 ± 8.0829e-05 (W 7.21332e-05) | 0.381898 ± 0.00553244 (W 0.00905261) | 0.064238 ± 0.000204206 (W 0.00103113) | 🔵 colmat 8.38× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.027829 ± 0.000339559 (W 0.000198553) | 0.047219 ± 0.000534525 (W 0.000851142) | 0.032879 ± 0.000554286 (W 0.000521939) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.02803 ± 0.000556666 (W 0.00017407) | 0.038279 ± 0.000881533 (W 0.000339236) | 0.031139 ± 0.000225906 (W 0.000180748) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.0245 ± 0.000362791 (W 7.85958e-05) | 0.049448 ± 0.00102832 (W 0.00192755) | 0.025359 ± 7.81025e-05 (W 0.000101465) | 🔵 colmat 2.02× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00127 ± 4.16333e-05 (W 2.88097e-05) | 0.00301 ± 7.02377e-05 (W 9.57601e-05) | 0.00254 ± 3.51188e-05 (W 8.25833e-05) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00264 ± 5.7735e-06 (W 1.47716e-05) | 0.007669 ± 3.76431e-05 (W 0.000160219) | 0.00389 ± 9.60902e-05 (W 0.00010376) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00582 ± 4e-05 (W 8.79159e-05) | 0.01458 ± 7.81025e-05 (W 9.04168e-05) | 0.00715 ± 4.09919e-05 (W 8.91628e-05) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01258 ± 8.03762e-05 (W 5.08252e-05) | 0.075977 ± 0.00058281 (W 0.0136629) | 0.014189 ± 0.0001305 (W 0.000138771) | 🔵 colmat 6.04× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039619 ± 0.000112694 (W 5.0052e-05) | 0.140526 ± 0.026676 (W 0.0088629) | 0.040519 ± 0.000210713 (W 0.000165558) | 🔵 colmat 3.55× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.096137 ± 0.000445234 (W 0.000101833) | 0.178905 ± 0.0108111 (W 0.0147506) | 0.095827 ± 0.00236011 (W 0.000779631) | 🔵 colmat 1.86× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.306891 ± 0.000398774 (W 0.00119149) | 0.378898 ± 0.000524595 (W 0.00192753) | 0.3127 ± 0.000925275 (W 0.00130447) | 🔵 colmat 1.23× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.760776 ± 0.00193764 (W 0.00216129) | 0.785875 ± 0.00537374 (W 0.00640016) | 1.65741 ± 0.0168114 (W 0.0160381) | · | 🔵 colmat 2.18× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.51501 ± 0.00275808 (W 0.00767345) | 2.50604 ± 0.00242054 (W 0.00354749) | 2.64719 ± 0.0392294 (W 0.0111897) | · | 🔵 colmat 1.05× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101947 ± 0.000416221 (W 0.000221967) | 0.284421 ± 0.000955202 (W 0.00159009) | 0.107977 ± 0.000792992 (W 0.00122168) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.162135 ± 0.00158341 (W 0.00265704) | 0.172415 ± 0.000344452 (W 0.000963975) | 0.174764 ± 0.00124536 (W 0.00303868) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.097587 ± 0.000102144 (W 0.000172714) | 0.141325 ± 0.00577452 (W 0.00443679) | 0.094687 ± 0.00199475 (W 0.00117833) | 🔵 colmat 1.45× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.095477 ± 0.000687338 (W 0.000156748) | 0.109597 ± 0.00025036 (W 0.000759709) | 0.124186 ± 0.00166982 (W 0.000741654) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 6.71342e-05 (W 2.96007e-05) | 0.00301 ± 3.05505e-05 (W 0.000132929) | 0.00253 ± 2e-05 (W 6.29937e-05) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00254 ± 4.3589e-05 (W 3.50714e-05) | 0.00766 ± 4.72582e-05 (W 0.000159399) | 0.00388 ± 6.08276e-05 (W 0.000146697) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00605 ± 5.31068e-05 (W 3.01861e-05) | 0.01463 ± 6.245e-05 (W 0.000135556) | 0.00721 ± 8.66025e-05 (W 6.4103e-05) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013179 ± 5.13842e-05 (W 4.17888e-05) | 0.075288 ± 0.0157129 (W 0.0147741) | 0.01385 ± 0.000119626 (W 8.64766e-05) | 🔵 colmat 5.71× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039959 ± 7.78267e-05 (W 9.57512e-05) | 0.141886 ± 0.00105916 (W 0.00380659) | 0.040209 ± 8.35484e-05 (W 0.000141008) | 🔵 colmat 3.55× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.093037 ± 0.00101737 (W 0.000118533) | 0.167154 ± 0.00655523 (W 0.0151079) | 0.092507 ± 0.00116323 (W 0.00463592) | 🔵 colmat 1.80× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31196 ± 0.00185777 (W 0.0014029) | 0.379628 ± 0.00100884 (W 0.00248231) | 0.3101 ± 0.00147903 (W 0.00134389) | 🔵 colmat 1.22× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.762605 ± 0.000134552 (W 0.00253753) | 0.791875 ± 0.0019276 (W 0.00444438) | 1.31271 ± 0.0107563 (W 0.0206783) | · | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50827 ± 0.00556753 (W 0.00712587) | 2.50278 ± 0.00519679 (W 0.00536794) | 2.63116 ± 0.00692939 (W 0.00724594) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109756 ± 0.000343851 (W 0.000195743) | 0.798185 ± 0.00423077 (W 0.00701606) | 0.094327 ± 0.000415812 (W 0.00088126) | 🔵 colmat 7.27× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.141946 ± 0.0134043 (W 0.00117866) | 0.168715 ± 0.000841212 (W 0.00106182) | 0.165535 ± 0.000766572 (W 0.00826714) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.88 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.095217 ± 0.000545008 (W 0.000150167) | 0.109767 ± 3.4641e-05 (W 0.000112344) | 0.110207 ± 0.00138 (W 0.000151057) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097657 ± 0.00019 (W 0.000159844) | 0.138725 ± 0.00286597 (W 0.00573864) | 0.093237 ± 0.000102144 (W 0.000967501) | 🔵 colmat 1.42× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.154455 ± 0.000818535 (W 0.00102098) | 0.62359 ± 0.00339095 (W 0.00788088) | - | 🔵 colmat 4.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.181044 ± 0.00159343 (W 0.000550489) | 0.285311 ± 0.00538563 (W 0.00248834) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.84832 ± 0.024594 (W 0.00498008) | 21.6941 ± 0.223843 (W 0.0431449) | - | 🔵 colmat 11.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.87557 ± 0.0377356 (W 0.0207439) | 7.7108 ± 0.0126684 (W 0.027556) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02313 ± 0.0158816 (W 0.00443075) | 20.1941 ± 0.427864 (W 0.0858919) | - | 🔵 colmat 19.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.27865 ± 0.0803797 (W 0.0273273) | 7.28469 ± 1.84085 (W 0.301785) | - | 🔵 colmat 2.22× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.063858 ± 0.000700084 (W 0.00108909) | 0.63619 ± 0.00872184 (W 0.101536) | - | 🔵 colmat 9.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.111916 ± 0.000485582 (W 0.000905098) | 0.227412 ± 0.0156573 (W 0.00676529) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.28979 ± 0.000170119 (W 0.00167381) | 0.806854 ± 0.00373168 (W 0.00286444) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.32111 ± 0.00225542 (W 0.00167694) | 0.541373 ± 0.0109813 (W 0.0052686) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.16523 ± 0.0123805 (W 0.0233375) | 27.2927 ± 0.334203 (W 0.0459703) | - | 🔵 colmat 5.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.50646 ± 0.0336975 (W 0.0483334) | 10.809 ± 0.0270493 (W 0.0530664) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.76006 ± 0.0148578 (W 0.00785281) | 7.14422 ± 0.0807888 (W 0.0160396) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.96256 ± 0.0662837 (W 0.173385) | 24.0574 ± 2.25558 (W 0.242125) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.213133 ± 0.00304687 (W 0.00199877) | 0.512104 ± 0.00120471 (W 0.0022793) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.303341 ± 0.00248148 (W 0.00167525) | 0.831024 ± 0.00803407 (W 0.00508874) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.353059 ± 0.001237 (W 0.00125534) | 2.05183 ± 0.00417167 (W 0.0919789) | - | 🔵 colmat 5.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 5.1845 ± 0.0155217 (W 0.00788615) | 47.4528 ± 0.0807906 (W 0.117647) | - | 🔵 colmat 9.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.45744 ± 0.33753 (W 0.0176046) | 5.23056 ± 0.0486011 (W 0.083277) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.360258 ± 0.00144282 (W 0.00285112) | 0.481455 ± 0.00549802 (W 0.00764642) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.435997 ± 0.00203182 (W 0.00250733) | 2.10026 ± 0.0131248 (W 0.0726908) | - | 🔵 colmat 4.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.61966 ± 0.00228355 (W 0.00282536) | 0.758505 ± 0.0039552 (W 0.00756856) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.53592 ± 0.0238958 (W 0.0224867) | 51.2591 ± 0.38122 (W 0.109065) | - | 🔵 colmat 6.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 12.5921 ± 0.0717131 (W 0.0281803) | 19.607 ± 0.888548 (W 1.79537) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.51883 ± 0.203569 (W 0.0110242) | 5.59001 ± 0.227438 (W 0.0735799) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.37635 ± 0.041933 (W 0.0562391) | 9.87712 ± 0.670078 (W 0.0844598) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.373728 ± 0.00390751 (W 0.00352651) | 0.499325 ± 0.00652009 (W 0.00405075) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.189004 ± 0.00421108 (W 0.0020468) | 0.380868 ± 0.0162803 (W 0.00218942) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.554073 ± 0.0014302 (W 0.00332396) | 1.0574 ± 0.00714146 (W 0.00490482) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.557902 ± 0.00156496 (W 0.00796974) | 1.05087 ± 0.0075002 (W 0.00502309) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.4596 ± 0.0229572 (W 0.0154583) | 20.8761 ± 0.0825349 (W 0.0469071) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.7926 ± 1.35618 (W 0.0163916) | 20.8689 ± 0.0806621 (W 0.0521689) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.40173 ± 0.096765 (W 0.0071389) | 16.7983 ± 0.0937673 (W 0.0427367) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.41151 ± 0.0133641 (W 0.0109502) | 16.6649 ± 0.102467 (W 0.0311814) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.502095 ± 0.000731929 (W 0.00180231) | 1.00817 ± 0.00384729 (W 0.00469513) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.502464 ± 0.00264948 (W 0.00156161) | 1.01175 ± 0.00564264 (W 0.00312579) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.799364 ± 0.00286786 (W 0.00361738) | 1.42819 ± 0.00391799 (W 0.00658197) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.809864 ± 0.00525671 (W 0.00683688) | 1.4326 ± 0.00571969 (W 0.00856601) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 16.8707 ± 0.0112909 (W 0.0333879) | 27.0317 ± 0.104515 (W 0.0922166) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 16.9438 ± 0.0897202 (W 0.0461662) | 27.3108 ± 0.794568 (W 0.0892469) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 12.7391 ± 0.0151284 (W 0.0171561) | 23.1945 ± 0.115908 (W 0.115231) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 12.8367 ± 0.0887626 (W 0.0187356) | 23.2664 ± 0.164751 (W 2.34142) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.744397 ± 0.00345724 (W 0.00243663) | 1.39308 ± 0.004749 (W 0.00525458) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.752457 ± 0.0016344 (W 0.00193895) | 1.40569 ± 0.00482353 (W 0.00776465) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.065708 ± 0.00124933 (W 0.00307972) | 0.073008 ± 0.000356791 (W 0.00222862) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.061198 ± 0.00244246 (W 0.00128695) | 0.070768 ± 0.0035258 (W 0.00194461) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.2428 ± 0.071698 (W 0.0113141) | 2.71499 ± 0.0305255 (W 0.0343158) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.17416 ± 0.090132 (W 0.0181758) | 2.71902 ± 0.307679 (W 0.243718) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.99 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.108296 ± 0.000835959 (W 0.000485295) | 0.214433 ± 0.0014368 (W 0.00165975) | 0.168755 ± 0.474014 (W 0.00545698) | 🔵 colmat 1.98× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.127006 ± 0.000562406 (W 0.00128573) | 0.230292 ± 0.00111216 (W 0.00146254) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.48454 ± 0.0102912 (W 0.00328337) | 3.36191 ± 0.0263081 (W 0.0096584) | 4.20955 ± 0.0232355 (W 0.0093073) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.77574 ± 0.00893437 (W 0.00341252) | 3.66027 ± 0.00457738 (W 0.0112161) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.856223 ± 0.00166645 (W 0.00329386) | 1.74927 ± 0.0320985 (W 0.0828643) | 4.64463 ± 0.00407369 (W 0.00933052) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 5.42× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.12905 ± 0.0155227 (W 0.00284177) | 1.86935 ± 0.0419974 (W 0.0708655) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.038519 ± 0.000434749 (W 0.000213701) | 0.070628 ± 0.000831284 (W 0.00225847) | 0.063898 ± 0.000392088 (W 0.000848929) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.055108 ± 0.000129642 (W 0.000305863) | 0.089627 ± 0.00017673 (W 0.0034734) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.244472 ± 0.00317232 (W 0.00242144) | 0.528323 ± 0.00816213 (W 0.00133084) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.265941 ± 0.00781967 (W 0.00174543) | 0.485954 ± 0.00235808 (W 0.00168411) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.23968 ± 0.0427248 (W 0.0482697) | 7.00662 ± 0.0495613 (W 0.076898) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.14137 ± 0.030873 (W 0.0072519) | 6.76177 ± 0.0408253 (W 0.0533995) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.00938 ± 0.0999804 (W 0.0048644) | 18.0928 ± 0.101271 (W 0.0358692) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.67817 ± 0.0157119 (W 0.165927) | 17.3711 ± 0.0386302 (W 0.0297806) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.235752 ± 0.0026102 (W 0.00170534) | 0.739167 ± 0.00282191 (W 0.0021331) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.243673 ± 0.00196635 (W 0.00136489) | 0.685578 ± 0.000954795 (W 0.00305496) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30635 ± 0.00188691 (W 0.0023957) | 0.582101 ± 0.00249414 (W 0.00714453) | 0.405687 ± 0.00418557 (W 0.00417261) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 4.80045 ± 0.00909759 (W 0.00517796) | 9.23856 ± 0.14021 (W 0.0515605) | 3.67213 ± 0.00952603 (W 0.0196338) | 🔵 colmat 1.92× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.77959 ± 0.00652786 (W 0.00563053) | 2.6801 ± 0.0208683 (W 0.0341928) | 10.6795 ± 0.0587101 (W 0.0456064) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 6.00× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.102377 ± 0.00042395 (W 0.000629166) | 0.200843 ± 0.00373168 (W 0.00350264) | 0.667429 ± 0.0099146 (W 0.005005) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 6.52× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.364889 ± 0.00224734 (W 0.0015769) | 0.673949 ± 0.00154249 (W 0.00465241) | 0.747056 ± 0.00270324 (W 0.00435373) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.557042 ± 0.00305212 (W 0.00323798) | 0.741517 ± 0.0191439 (W 0.0225624) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.20729 ± 0.0434341 (W 0.017816) | 13.3232 ± 0.0272415 (W 0.0448788) | 10.225 ± 1.97032 (W 0.0287523) | 🔵 colmat 1.85× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 10.8059 ± 0.150611 (W 0.0348154) | 14.2062 ± 0.269391 (W 0.324842) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.91079 ± 0.00557238 (W 0.00415849) | 2.96199 ± 0.0101853 (W 0.063423) | 12.0413 ± 0.0438734 (W 0.03556) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 6.30× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.20546 ± 0.00565778 (W 0.00236891) | 3.23263 ± 0.0349554 (W 0.0835102) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.113196 ± 0.00145056 (W 0.000540115) | 0.218833 ± 0.00127326 (W 0.00278351) | 0.762955 ± 0.00796072 (W 0.0043698) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 6.74× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.128246 ± 0.00139524 (W 0.000651667) | 0.240353 ± 0.00403423 (W 0.00257954) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.501904 ± 0.00159939 (W 0.00207723) | 0.991438 ± 0.00675732 (W 0.00324778) | 0.607371 ± 0.000670604 (W 0.00305929) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.503224 ± 0.00150364 (W 0.00139229) | 0.998708 ± 0.00775022 (W 0.00193282) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.33898 ± 0.0101668 (W 0.0114924) | 16.6511 ± 0.00713235 (W 0.0345568) | 9.82392 ± 0.147175 (W 0.0207115) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.36191 ± 0.0736096 (W 0.0189403) | 16.6963 ± 0.0333921 (W 0.0448906) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.4369 ± 0.0340349 (W 0.0454104) | 21.0015 ± 0.082109 (W 0.072935) | 39.5441 ± 0.419991 (W 0.11482) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.3837 ± 0.10513 (W 0.023649) | 20.9333 ± 0.0303489 (W 0.0857201) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.550632 ± 0.00363933 (W 0.00411163) | 1.03645 ± 0.00846634 (W 0.00534723) | 1.36054 ± 0.00481816 (W 0.00682737) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.552492 ± 0.00134337 (W 0.00295694) | 1.04679 ± 0.00213744 (W 0.00399164) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.745336 ± 0.00199899 (W 0.00192246) | 1.38635 ± 0.00384515 (W 0.0060527) | 1.30562 ± 0.00617403 (W 0.00640371) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.753286 ± 0.000807217 (W 0.00228416) | 1.40401 ± 0.00236642 (W 0.00638112) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 12.8338 ± 0.0600247 (W 0.0211727) | 23.0352 ± 0.0600725 (W 0.0562742) | 21.0372 ± 0.284829 (W 0.0392505) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 12.8928 ± 0.0262138 (W 0.0201389) | 23.1699 ± 0.134072 (W 0.0765487) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 16.864 ± 0.0416855 (W 0.0216016) | 27.178 ± 0.117719 (W 0.0521019) | 82.5619 ± 0.668418 (W 0.387423) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 4.90× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 16.8959 ± 0.050405 (W 0.0709209) | 27.4349 ± 0.734047 (W 0.148413) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.794965 ± 0.00127022 (W 0.00654286) | 1.44454 ± 0.0124859 (W 0.00949497) | 3.0101 ± 0.0454573 (W 0.0472414) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 3.79× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.808804 ± 0.00276308 (W 0.005223) | 1.4445 ± 0.00553921 (W 0.00422662) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.071538 ± 0.00181445 (W 0.000772832) | 0.095467 ± 0.00529159 (W 0.00410813) | 0.182814 ± 0.00235398 (W 0.00305728) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.070037 ± 0.00318087 (W 0.00049499) | 0.097397 ± 0.000863732 (W 0.00140729) | 0.342949 ± 0.00505338 (W 0.00963134) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 4.90× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.06341 ± 0.0458987 (W 0.0142894) | 3.17537 ± 0.0356169 (W 0.282878) | 4.55527 ± 0.179782 (W 0.011179) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.21571 ± 0.0738059 (W 0.144285) | 3.22153 ± 0.0907069 (W 0.282727) | 6.33077 ± 0.114545 (W 0.0321889) | 🔴 colmat 1.31× slower than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32258 ± 0.000825288 (W 0.0014265) | 0.885262 ± 0.0299301 (W 0.013211) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.364759 ± 0.00115552 (W 0.00148566) | 0.481845 ± 0.00915628 (W 0.00179652) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.90357 ± 0.0243289 (W 0.0216812) | 39.8012 ± 0.256369 (W 0.100337) | - | 🔵 colmat 6.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 9.12596 ± 0.106575 (W 0.075126) | 16.2509 ± 0.0300569 (W 0.0375636) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.64151 ± 0.0114347 (W 0.00637186) | 22.0338 ± 1.0693 (W 0.326686) | - | 🔵 colmat 8.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.84851 ± 0.0462267 (W 0.0370227) | 9.48113 ± 0.85252 (W 0.149902) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.114736 ± 0.000440542 (W 0.000666889) | 0.682058 ± 0.132994 (W 0.13203) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.184864 ± 0.00333812 (W 0.00124171) | 0.32048 ± 0.0381757 (W 0.00545617) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.449586 ± 0.00904198 (W 0.00243658) | 1.83884 ± 0.0857468 (W 0.0158063) | - | 🔵 colmat 4.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.508604 ± 0.0139042 (W 0.0028647) | 1.19734 ± 0.0155525 (W 0.00370298) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.6264 ± 0.0331215 (W 0.0274887) | 46.2986 ± 0.154005 (W 0.0955443) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.1454 ± 0.00591153 (W 0.0647953) | 26.3431 ± 2.71737 (W 0.0480875) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 10.0643 ± 0.0102375 (W 0.0153784) | 12.8671 ± 0.100533 (W 0.0195456) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.6788 ± 0.0482777 (W 0.0304293) | 37.095 ± 3.19584 (W 2.08824) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.32501 ± 0.00380305 (W 0.00141452) | 1.06858 ± 0.00334 (W 0.00183273) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.404677 ± 0.00465354 (W 0.00386055) | 1.60203 ± 0.0366417 (W 0.00954991) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.618701 ± 0.00117791 (W 0.00286862) | 2.45186 ± 0.0753989 (W 0.0415939) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 12.3203 ± 0.0514393 (W 0.038013) | 79.8798 ± 1.05312 (W 0.901927) | - | 🔵 colmat 6.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.6052 ± 0.203824 (W 0.00879603) | 9.53603 ± 0.146872 (W 0.221164) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.429316 ± 0.00289752 (W 0.00521661) | 0.596831 ± 0.00416652 (W 0.00603915) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.782724 ± 0.001894 (W 0.00292599) | 2.5735 ± 0.0230983 (W 0.0460501) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.20794 ± 0.00271158 (W 0.00353211) | 1.37532 ± 0.0681982 (W 0.154483) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 20.8582 ± 0.107788 (W 0.114894) | 92.1033 ± 1.10071 (W 0.372473) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 31.1234 ± 0.36365 (W 0.103941) | 41.9227 ± 0.248857 (W 0.656343) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.79488 ± 0.0173926 (W 0.0150844) | 10.1048 ± 0.440221 (W 0.24921) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.36825 ± 0.0515022 (W 0.0389352) | 16.8082 ± 4.48308 (W 2.07749) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.445506 ± 0.00316306 (W 0.00308017) | 0.64877 ± 0.0151701 (W 0.0064948) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.349019 ± 0.0035621 (W 0.00125283) | 0.578752 ± 0.00620201 (W 0.0101778) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.929509 ± 0.00483903 (W 0.00147159) | 1.49814 ± 0.00563321 (W 0.00511033) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.93585 ± 0.00336409 (W 0.00241012) | 1.49695 ± 0.00591427 (W 0.00440124) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 24.7735 ± 0.144371 (W 0.106859) | 39.8521 ± 0.133118 (W 0.138034) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 24.9068 ± 0.226815 (W 0.142693) | 39.9147 ± 0.0650093 (W 0.101974) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 16.2338 ± 0.0391137 (W 0.0257672) | 30.7431 ± 0.124392 (W 0.0874007) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 16.1896 ± 0.0447139 (W 0.0271734) | 30.8445 ± 0.100797 (W 0.184646) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.873672 ± 0.00504559 (W 0.00185401) | 1.44387 ± 0.00133315 (W 0.00433824) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.879112 ± 0.00695301 (W 0.00163877) | 1.44313 ± 0.00301415 (W 0.00521647) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.34116 ± 0.027508 (W 0.00247655) | 2.11161 ± 0.00875083 (W 0.00856747) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.32368 ± 0.00278836 (W 0.00307565) | 2.12351 ± 0.00854546 (W 0.0154616) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 36.5292 ± 0.0650242 (W 0.111347) | 55.5172 ± 0.196943 (W 0.192609) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 36.6661 ± 0.0886636 (W 0.0680933) | 55.8816 ± 1.50736 (W 4.44465) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 28.4033 ± 0.183817 (W 0.0393664) | 46.9673 ± 0.254821 (W 0.420591) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 28.7073 ± 0.069966 (W 0.0394155) | 50.0614 ± 1.77722 (W 4.96205) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.27866 ± 0.0011425 (W 0.00276356) | 2.08627 ± 0.00192274 (W 0.00968619) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.28902 ± 0.0143058 (W 0.00295588) | 2.11153 ± 0.0082892 (W 0.202059) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.154975 ± 0.00183178 (W 0.0021873) | 0.191174 ± 0.00104615 (W 0.0119364) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.151765 ± 0.00318522 (W 0.00241318) | 0.175494 ± 0.0115542 (W 0.0116357) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 8.58053 ± 0.152807 (W 0.171227) | 9.2285 ± 0.0282923 (W 1.19048) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 8.55278 ± 0.0217095 (W 0.0740958) | 9.18983 ± 0.0334186 (W 0.973163) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.271531 ± 0.00119982 (W 0.00117923) | 0.372868 ± 0.00238548 (W 0.00192556) | 0.351459 ± 0.0023386 (W 0.00228792) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31148 ± 0.00155238 (W 0.00184898) | 0.412427 ± 0.00131366 (W 0.00231293) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.5848 ± 0.0639074 (W 0.00612633) | 6.73327 ± 0.0313067 (W 0.014461) | 5.34012 ± 0.0190653 (W 0.017186) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 5.24159 ± 0.0200785 (W 0.0140029) | 7.34607 ± 0.0167226 (W 0.0133577) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.46165 ± 0.00263493 (W 0.0032959) | 4.38147 ± 0.0769546 (W 0.203333) | 5.29944 ± 0.00844645 (W 0.0109199) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 3.09201 ± 0.00471489 (W 0.0126032) | 4.75206 ± 0.0379316 (W 0.151384) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.084247 ± 0.000196571 (W 0.000377762) | 0.126566 ± 0.000502693 (W 0.0106106) | 0.126396 ± 0.000810267 (W 0.000810555) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.117126 ± 0.000140096 (W 0.000535349) | 0.161315 ± 0.00100271 (W 0.00921502) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.392398 ± 0.00290588 (W 0.00222919) | 1.09927 ± 0.0034639 (W 0.00317264) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.434347 ± 0.00184761 (W 0.00215075) | 1.10411 ± 0.000350048 (W 0.00252286) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0926 ± 0.00919904 (W 0.0255483) | 12.8916 ± 0.0205794 (W 0.0305239) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3799 ± 0.0208244 (W 0.0166808) | 13.2879 ± 0.0259452 (W 0.0209684) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 10.7808 ± 0.0673737 (W 0.0138241) | 31.6218 ± 0.126801 (W 0.0607481) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.7749 ± 0.130302 (W 0.0126492) | 31.0927 ± 0.199477 (W 0.144167) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31468 ± 0.00733525 (W 0.00135057) | 1.50745 ± 0.00617586 (W 0.0112654) | - | 🔵 colmat 4.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.33281 ± 0.0154343 (W 0.002428) | 1.48742 ± 0.0527067 (W 0.0112663) | - | 🔵 colmat 4.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.565512 ± 0.0027582 (W 0.00230028) | 0.9551 ± 0.00508337 (W 0.00286203) | 0.856143 ± 0.0101937 (W 0.00427774) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 10.7101 ± 0.0148662 (W 0.0112805) | 19.1019 ± 0.0583528 (W 0.11625) | 32.4273 ± 0.100381 (W 0.153202) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.31287 ± 0.0160034 (W 0.0132927) | 7.2593 ± 0.103676 (W 0.259132) | 44.8319 ± 0.292654 (W 0.131176) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 8.44× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.221683 ± 0.0023135 (W 0.000861783) | 0.375598 ± 0.00182659 (W 0.00754259) | 1.22957 ± 0.00906421 (W 0.0020862) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 5.55× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.724726 ± 0.00795872 (W 0.00213563) | 1.19972 ± 0.0074463 (W 0.00868152) | 1.34982 ± 0.00823916 (W 0.0109201) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.13126 ± 0.00508481 (W 0.00403472) | 1.25002 ± 0.0065631 (W 0.0322111) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 19.5061 ± 0.0946935 (W 0.0344132) | 31.3803 ± 0.0341428 (W 0.364266) | 48.331 ± 2.04773 (W 0.32291) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 28.5435 ± 0.26585 (W 0.189336) | 33.2776 ± 0.414571 (W 1.23353) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.67676 ± 0.0240918 (W 0.0183206) | 7.704 ± 0.220405 (W 0.280857) | 43.6561 ± 0.946458 (W 0.188359) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 7.69× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.15405 ± 0.0266868 (W 0.00853464) | 8.75196 ± 0.185317 (W 2.05116) | - | 🔵 colmat 1.42× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.243962 ± 0.00239308 (W 0.000861967) | 0.417206 ± 0.00285133 (W 0.010455) | 1.30579 ± 0.0145762 (W 0.00381736) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 5.35× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.285721 ± 0.00130104 (W 0.00137084) | 0.468095 ± 0.00731434 (W 0.00589994) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.878872 ± 0.00444839 (W 0.00219586) | 1.43849 ± 0.00417076 (W 0.00274546) | 1.14751 ± 0.0103555 (W 0.00496261) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.880793 ± 0.000956527 (W 0.00256548) | 1.43798 ± 0.00637201 (W 0.00480661) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 16.1542 ± 0.131649 (W 0.0261113) | 30.8897 ± 0.129028 (W 0.152075) | 40.5673 ± 0.319934 (W 0.0831214) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 16.1955 ± 0.0202876 (W 0.0247137) | 30.871 ± 0.0865399 (W 0.111512) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 24.7315 ± 0.22907 (W 0.114357) | 39.846 ± 2.04705 (W 0.286477) | 112.961 ± 0.686683 (W 0.228728) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 4.57× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 24.8419 ± 0.101927 (W 0.132319) | 39.8483 ± 2.63423 (W 0.246298) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.934541 ± 0.00106522 (W 0.00151884) | 1.4905 ± 0.00250678 (W 0.00354963) | 2.33349 ± 0.0374329 (W 0.0105613) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.93618 ± 0.0042944 (W 0.00208553) | 1.50221 ± 0.0069719 (W 0.00266281) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.25008 ± 0.00108932 (W 0.00522613) | 2.05212 ± 0.0150119 (W 0.00835271) | 2.36779 ± 0.0237091 (W 0.00653496) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.2656 ± 0.0112121 (W 0.00423896) | 2.06952 ± 0.00178557 (W 0.00946606) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 27.9992 ± 0.0868688 (W 0.0448447) | 46.6699 ± 0.221684 (W 0.183396) | 79.1951 ± 0.391495 (W 0.244549) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 28.2327 ± 0.0599105 (W 0.0454028) | 47.327 ± 1.82297 (W 2.18802) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 37.1149 ± 0.262489 (W 0.0470228) | 55.6211 ± 0.338499 (W 0.381993) | 229.062 ± 5.92545 (W 3.72496) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 6.17× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 37.0994 ± 0.0763434 (W 0.0427621) | 56.1717 ± 0.324455 (W 4.84497) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.33514 ± 0.00794586 (W 0.00405218) | 2.14144 ± 0.00573832 (W 0.00471527) | 4.96019 ± 0.0508937 (W 0.00837012) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 3.72× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.33962 ± 0.00506691 (W 0.00199089) | 2.2157 ± 0.0313212 (W 0.00832726) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.190333 ± 0.00495318 (W 0.00119226) | 0.203713 ± 0.013843 (W 0.0125041) | 0.369968 ± 0.00350339 (W 0.00304973) | · | 🔵 colmat 1.94× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.196854 ± 0.00167512 (W 0.00113532) | 0.223013 ± 0.0148319 (W 0.0146217) | 0.473145 ± 0.00149064 (W 0.00389503) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.99 of the difference) | 🔵 colmat 2.40× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 11.5427 ± 0.456886 (W 0.0418084) | 10.7328 ± 0.0104947 (W 0.937181) | 9.65371 ± 0.305441 (W 0.033732) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.20× slower than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 10.8321 ± 0.90464 (W 0.0359642) | 10.7954 ± 0.0648718 (W 1.02247) | 14.3108 ± 0.081073 (W 0.0334825) | · | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.127426 ± 0.00192344 (W 0.000505203) | 0.552113 ± 0.00584877 (W 0.00429713) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161315 ± 0.00150514 (W 0.00136844) | 0.200324 ± 0.00152677 (W 0.00407634) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.44478 ± 0.00995852 (W 0.0217054) | 15.9037 ± 0.163766 (W 0.0278356) | - | 🔵 colmat 11.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.55307 ± 0.0163455 (W 0.0315942) | 4.7289 ± 0.0192807 (W 0.0127905) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.711997 ± 0.0116122 (W 0.00351007) | 12.9162 ± 0.310917 (W 0.0691225) | - | 🔵 colmat 18.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.90808 ± 0.104884 (W 0.077413) | 7.21848 ± 4.81623 (W 0.369164) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.044138 ± 0.000259288 (W 0.000579911) | 0.63342 ± 0.00686811 (W 0.108838) | - | 🔵 colmat 14.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110166 ± 0.000781403 (W 0.000800897) | 0.208043 ± 0.000831625 (W 0.00181751) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.237115 ± 0.00495092 (W 0.00332658) | 0.609655 ± 0.00406782 (W 0.00421164) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.274211 ± 0.00302659 (W 0.00287715) | 0.332802 ± 0.00376488 (W 0.0057972) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.43598 ± 0.0149234 (W 0.0121977) | 16.5846 ± 0.0898233 (W 0.0237514) | - | 🔵 colmat 4.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.56775 ± 0.00972051 (W 0.0317167) | 6.85944 ± 0.0140057 (W 0.0297886) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 2.87649 ± 0.00324557 (W 0.00930463) | 4.71624 ± 0.0739202 (W 0.0125178) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.99664 ± 0.0310777 (W 0.0312887) | 14.9868 ± 3.06102 (W 0.0474252) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.168695 ± 0.00107627 (W 0.000854261) | 0.302301 ± 0.00144648 (W 0.00161382) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.301961 ± 0.000490378 (W 0.00250996) | 0.703617 ± 0.00507336 (W 0.00334544) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.281321 ± 0.0010961 (W 0.00127081) | 1.44906 ± 0.03106 (W 0.0325081) | - | 🔵 colmat 5.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.50861 ± 0.0162131 (W 0.00796583) | 33.4916 ± 0.231072 (W 0.162399) | - | 🔵 colmat 9.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.30039 ± 0.0560405 (W 0.0134637) | 4.25982 ± 0.369185 (W 0.0356786) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.349809 ± 0.00286487 (W 0.00492598) | 0.469815 ± 0.00129268 (W 0.00382203) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.348849 ± 0.00219805 (W 0.00192691) | 1.52607 ± 0.0139763 (W 0.0246816) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.437876 ± 0.000878465 (W 0.00292276) | 0.671649 ± 0.00528916 (W 0.00997135) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.89211 ± 0.0340406 (W 0.0196081) | 35.7665 ± 0.0712712 (W 0.103236) | - | 🔵 colmat 7.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.09156 ± 0.0174181 (W 0.0132147) | 12.4298 ± 0.269925 (W 0.784598) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.47393 ± 0.102258 (W 0.0151324) | 4.43111 ± 0.0443939 (W 0.0561077) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 3.67665 ± 0.0259283 (W 0.0550967) | 7.54968 ± 0.186618 (W 0.0244424) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.361329 ± 0.00226752 (W 0.00354639) | 0.492545 ± 0.0063954 (W 0.00243545) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.207194 ± 0.00207954 (W 0.00232435) | 0.360398 ± 0.00531927 (W 0.00336218) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.451236 ± 0.000472899 (W 0.00239561) | 0.882512 ± 0.00907589 (W 0.00189748) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.449836 ± 0.0034746 (W 0.00335056) | 0.879982 ± 0.00597264 (W 0.00580821) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.11028 ± 0.0241126 (W 0.011086) | 14.4548 ± 0.092927 (W 0.0522158) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.16379 ± 0.0180739 (W 0.00649105) | 14.3237 ± 0.0862954 (W 0.0276559) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.02964 ± 0.00917453 (W 0.00474489) | 12.1665 ± 0.0830485 (W 0.0406661) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.04101 ± 0.0313573 (W 0.0116806) | 12.0938 ± 0.13803 (W 0.0499186) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.410837 ± 0.00195244 (W 0.00225769) | 0.860463 ± 0.0057281 (W 0.0045823) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.410927 ± 0.00105432 (W 0.00160391) | 0.857493 ± 0.0053971 (W 0.00271281) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.6247 ± 0.00123138 (W 0.00299198) | 1.04727 ± 0.00661043 (W 0.00559578) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.63279 ± 0.00170849 (W 0.00225453) | 1.05406 ± 0.00601898 (W 0.00344563) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 10.1118 ± 0.0374714 (W 0.0126401) | 17.7186 ± 0.0298983 (W 0.0814479) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 10.2946 ± 0.0266294 (W 0.0163396) | 17.9454 ± 0.367573 (W 0.0643159) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.97665 ± 0.0191761 (W 0.02431) | 15.987 ± 0.0101435 (W 0.0571527) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 8.16521 ± 0.0367559 (W 0.0245906) | 16.0376 ± 0.0477266 (W 0.0431205) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.591691 ± 0.00148412 (W 0.00556815) | 1.03984 ± 0.00225837 (W 0.0116228) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.594831 ± 0.000877971 (W 0.00165373) | 1.0588 ± 0.0183804 (W 0.00674117) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.046478 ± 0.000682373 (W 0.00157787) | 0.051448 ± 0.00138864 (W 0.00160254) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.046898 ± 0.000795005 (W 0.0015921) | 0.051308 ± 0.000881083 (W 0.000928723) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.06498 ± 0.00660282 (W 0.0122027) | 1.32085 ± 0.00336477 (W 0.106392) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.05751 ± 0.00264777 (W 0.00853979) | 1.1365 ± 0.116307 (W 0.108406) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086848 ± 0.000405944 (W 0.000753594) | 0.156165 ± 0.000471516 (W 0.00120471) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094967 ± 0.000551272 (W 0.000679007) | 0.166364 ± 0.00107911 (W 0.00155049) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.12841 ± 0.00342015 (W 0.00507147) | 2.38125 ± 0.0164467 (W 0.00945952) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.26959 ± 0.00720612 (W 0.00423325) | 2.53207 ± 0.0272825 (W 0.0105608) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.590101 ± 0.00176929 (W 0.00195058) | 1.11054 ± 0.0180968 (W 0.0448396) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.704357 ± 0.0010379 (W 0.00325993) | 1.26493 ± 0.0254994 (W 0.0724447) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034418 ± 0.000264796 (W 0.000354542) | 0.062898 ± 0.000288675 (W 0.00298642) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.042019 ± 0.000302875 (W 0.000363464) | 0.071288 ± 0.00201009 (W 0.00334614) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.198114 ± 0.000640859 (W 0.0016147) | 0.317212 ± 0.00201606 (W 0.00199226) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.206443 ± 0.00136426 (W 0.00560731) | 0.30092 ± 0.000414264 (W 0.00158544) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.3235 ± 0.00644301 (W 0.00873802) | 4.68154 ± 0.0480489 (W 0.00760884) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.26036 ± 0.00968406 (W 0.00964381) | 4.63945 ± 0.0119955 (W 0.008823) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 2.87574 ± 0.0138682 (W 0.00621731) | 9.9842 ± 0.0499988 (W 0.0206408) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.77284 ± 0.00593505 (W 0.00298171) | 9.79917 ± 0.0332084 (W 0.0238461) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.236532 ± 0.000842022 (W 0.00121066) | 0.564412 ± 0.010453 (W 0.00481887) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.236212 ± 0.00297903 (W 0.00188298) | 0.555242 ± 0.00367676 (W 0.0049225) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.244852 ± 0.00185453 (W 0.00132477) | 0.539663 ± 0.00213486 (W 0.00190085) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.1535 ± 0.0151289 (W 0.00496244) | 7.56656 ± 0.0609619 (W 0.0202856) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.16232 ± 0.00564975 (W 0.00151338) | 2.1633 ± 0.0114771 (W 0.02411) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.078528 ± 0.000113578 (W 0.000222269) | 0.181034 ± 0.0017257 (W 0.00196573) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.281261 ± 0.000269506 (W 0.00100616) | 0.611601 ± 0.00653915 (W 0.00385576) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.367349 ± 0.000788258 (W 0.00163992) | 0.647039 ± 0.00893601 (W 0.0149135) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.43467 ± 0.0174507 (W 0.00672364) | 9.59667 ± 0.0302897 (W 0.0203199) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 5.92348 ± 0.0347779 (W 0.0106869) | 9.78994 ± 0.223124 (W 0.220948) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.24828 ± 0.00354733 (W 0.00204697) | 2.35495 ± 0.0287431 (W 0.0340757) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.40158 ± 0.00160804 (W 0.00690824) | 2.57494 ± 0.013823 (W 0.030988) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.086787 ± 0.000133493 (W 0.000397894) | 0.204144 ± 0.00192636 (W 0.00302259) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.138945 ± 0.00160827 (W 0.00319968) | 0.218263 ± 0.00184262 (W 0.00221709) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.415077 ± 0.00211228 (W 0.00129268) | 0.853673 ± 0.00926983 (W 0.00247287) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.413007 ± 0.00159067 (W 0.00169532) | 0.857853 ± 0.00467796 (W 0.00489778) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 5.97511 ± 0.0133298 (W 0.00412182) | 12.1737 ± 0.0157759 (W 0.0625279) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.00249 ± 0.0345958 (W 0.0100973) | 12.1306 ± 0.0685073 (W 0.042273) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.06958 ± 0.0128038 (W 0.00902614) | 14.3957 ± 0.0132184 (W 0.0508745) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.1187 ± 0.0292184 (W 0.0102005) | 14.3728 ± 0.0536441 (W 0.0510223) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.450826 ± 0.00385391 (W 0.00152893) | 0.891781 ± 0.00453751 (W 0.00582246) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.447096 ± 0.00290449 (W 0.00261801) | 0.892902 ± 0.00429956 (W 0.00454311) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.589511 ± 0.00329351 (W 0.00210086) | 1.05608 ± 0.0028487 (W 0.00528183) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.594791 ± 0.00247222 (W 0.00112818) | 1.06223 ± 0.00888024 (W 0.0149114) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 8.09811 ± 0.0232791 (W 0.0127946) | 15.9128 ± 0.0991748 (W 0.052981) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 8.24269 ± 0.045332 (W 0.0181496) | 15.9816 ± 0.0118542 (W 0.0584181) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 10.1037 ± 0.0662693 (W 0.0150471) | 17.7718 ± 0.0416419 (W 0.0786952) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 10.2485 ± 0.0694841 (W 0.00925725) | 17.8085 ± 0.0914228 (W 0.028361) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.62471 ± 0.00165617 (W 0.0024651) | 1.04249 ± 0.00324688 (W 0.00516594) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.6251 ± 0.00199074 (W 0.00297102) | 1.04857 ± 0.00488042 (W 0.00724234) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.039909 ± 0.000365509 (W 0.000675894) | 0.061288 ± 0.000750022 (W 0.00166183) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.039429 ± 0.000500317 (W 0.000599647) | 0.061968 ± 0.00124557 (W 0.00191943) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.39755 ± 0.00911414 (W 0.0159741) | 1.40018 ± 0.14702 (W 0.136821) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.42209 ± 0.0262424 (W 0.0129442) | 1.60682 ± 0.137369 (W 0.118117) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.264871 ± 0.00062941 (W 0.000987446) | 0.62142 ± 0.00448786 (W 0.00462864) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.30762 ± 0.000371663 (W 0.00121339) | 0.31908 ± 0.0049218 (W 0.000959894) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.91362 ± 0.00711946 (W 0.0079603) | 21.3759 ± 0.169722 (W 0.0667739) | - | 🔵 colmat 5.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.31414 ± 0.0230665 (W 0.0424736) | 8.3895 ± 0.00207594 (W 0.00847272) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.60706 ± 0.0104215 (W 0.00414372) | 20.0535 ± 0.539344 (W 0.170714) | - | 🔵 colmat 12.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.27852 ± 0.0211624 (W 0.024709) | 7.94136 ± 0.958488 (W 0.225855) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.091527 ± 2.6839e-05 (W 0.00109486) | 0.692768 ± 0.00468753 (W 0.112387) | - | 🔵 colmat 7.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.154165 ± 0.000456023 (W 0.000415473) | 0.263602 ± 0.00684563 (W 0.00965465) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.370918 ± 0.00255018 (W 0.0016674) | 0.899502 ± 0.007314 (W 0.00154305) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.416587 ± 0.00330491 (W 0.00202718) | 0.708168 ± 0.00571644 (W 0.00237883) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.9442 ± 0.00832354 (W 0.0096033) | 27.7854 ± 0.123531 (W 0.0450539) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.34782 ± 0.0302547 (W 0.0129809) | 12.5103 ± 0.0165296 (W 0.0129053) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.23867 ± 0.00958834 (W 0.0173006) | 7.63323 ± 0.00975079 (W 0.0107248) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.25663 ± 0.079799 (W 0.0218424) | 24.7626 ± 5.31323 (W 0.55667) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.227573 ± 0.00090644 (W 0.00181338) | 0.571342 ± 0.00103053 (W 0.00196196) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.343819 ± 0.00109368 (W 0.00254925) | 0.9493 ± 0.00477672 (W 0.00222989) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.447656 ± 0.000410054 (W 0.002091) | 2.04314 ± 0.0402485 (W 0.0737613) | - | 🔵 colmat 4.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 8.06211 ± 0.00657701 (W 0.00904731) | 46.1294 ± 0.370521 (W 0.300499) | - | 🔵 colmat 5.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.35876 ± 0.312145 (W 0.00875802) | 6.47587 ± 0.0976266 (W 0.106414) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.368188 ± 0.00172201 (W 0.00304776) | 0.482665 ± 0.00475774 (W 0.00726358) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.544803 ± 0.00100743 (W 0.0022904) | 2.17586 ± 0.0446663 (W 0.0719709) | - | 🔵 colmat 3.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.766075 ± 0.000486476 (W 0.00485151) | 1.07376 ± 0.0365468 (W 0.0257783) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 11.6412 ± 0.0226787 (W 0.0262622) | 52.0499 ± 0.415669 (W 0.309724) | - | 🔵 colmat 4.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 17.0738 ± 0.0787129 (W 0.0160308) | 25.256 ± 1.96244 (W 0.387034) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.4862 ± 0.196588 (W 0.014456) | 6.81774 ± 0.0500731 (W 0.0877882) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.15329 ± 0.0209391 (W 0.0173607) | 10.5177 ± 0.1751 (W 0.0733298) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.382398 ± 0.000549303 (W 0.00180659) | 0.501434 ± 0.00255825 (W 0.00557775) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.265661 ± 0.00367064 (W 0.00132237) | 0.477885 ± 0.00312252 (W 0.00514485) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.643849 ± 0.00116687 (W 0.00517333) | 1.19476 ± 0.00176984 (W 0.00505607) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.644828 ± 0.00310806 (W 0.0036289) | 1.19208 ± 0.00774642 (W 0.00533719) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.8946 ± 0.0167938 (W 0.0151256) | 24.9419 ± 0.0958287 (W 0.0818532) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.8904 ± 0.336123 (W 0.0333857) | 24.9021 ± 0.0413362 (W 0.0667233) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.9255 ± 0.00443995 (W 0.00983145) | 20.7596 ± 0.0151898 (W 0.0628694) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.9209 ± 0.13226 (W 0.00754042) | 20.7293 ± 0.0102818 (W 0.0497416) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.605371 ± 0.000969948 (W 0.00185271) | 1.14674 ± 0.00713926 (W 0.00434834) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.60469 ± 0.00109434 (W 0.00266418) | 1.1416 ± 0.00351282 (W 0.00319021) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.896411 ± 0.00422515 (W 0.00462346) | 1.45775 ± 0.0163795 (W 0.00646209) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.904562 ± 0.00289129 (W 0.00331664) | 1.47512 ± 0.00561292 (W 0.00750454) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 20.3931 ± 0.0451096 (W 0.0660203) | 32.9077 ± 0.129319 (W 0.137045) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 20.441 ± 1.38611 (W 0.0344735) | 33.3252 ± 0.88872 (W 2.24795) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 16.6035 ± 0.0289939 (W 0.0221814) | 29.0482 ± 0.126407 (W 0.15431) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 16.7023 ± 0.0408937 (W 0.0228887) | 29.2627 ± 0.19149 (W 0.162528) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.866933 ± 0.00180598 (W 0.00120194) | 1.4682 ± 0.0164152 (W 0.005888) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.871443 ± 0.00203036 (W 0.00212275) | 1.47404 ± 0.0023387 (W 0.00523942) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.097537 ± 0.00209119 (W 0.00313555) | 0.109967 ± 0.00584876 (W 0.00595752) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.095886 ± 0.00155795 (W 0.00099936) | 0.108036 ± 0.000553236 (W 0.00603579) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.38162 ± 0.0119273 (W 0.0282759) | 4.43344 ± 0.542062 (W 0.533991) | - | 🔵 colmat 1.31× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.35607 ± 0.0175643 (W 0.0190001) | 4.44237 ± 0.568111 (W 0.480273) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.214654 ± 0.00196264 (W 0.00140954) | 0.243112 ± 0.00033559 (W 0.00182757) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.234162 ± 0.000641275 (W 0.000604095) | 0.262532 ± 0.00109169 (W 0.00177528) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.38761 ± 0.0137035 (W 0.00575066) | 4.03967 ± 0.011674 (W 0.00695476) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.66933 ± 0.0061526 (W 0.00472313) | 4.3123 ± 0.0133835 (W 0.00937704) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.46336 ± 0.00159508 (W 0.00433945) | 1.98455 ± 0.00905189 (W 0.0917075) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.75419 ± 0.0037511 (W 0.00363256) | 2.25478 ± 0.0270456 (W 0.0744007) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.060098 ± 0.000236432 (W 0.000186091) | 0.095297 ± 0.00253032 (W 0.006345) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.077078 ± 0.000457118 (W 0.00012779) | 0.113397 ± 0.00114241 (W 0.00220117) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.317499 ± 0.00115294 (W 0.00169103) | 0.64582 ± 0.0014438 (W 0.000858753) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.337209 ± 0.00122908 (W 0.00136394) | 0.65053 ± 0.00123348 (W 0.00266166) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.60006 ± 0.00889195 (W 0.0084801) | 8.44455 ± 0.00953552 (W 0.00832655) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.78535 ± 0.00743684 (W 0.00896055) | 8.54913 ± 0.0270398 (W 0.00674334) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.57969 ± 0.0287761 (W 0.00732053) | 18.8868 ± 0.170092 (W 0.0767925) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.64495 ± 0.0369865 (W 0.00862814) | 18.4957 ± 0.112672 (W 0.096588) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.249682 ± 0.00300237 (W 0.00191091) | 0.805285 ± 0.00543104 (W 0.00130747) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.261862 ± 0.00258988 (W 0.00204428) | 0.801834 ± 0.00174064 (W 0.00248904) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.394987 ± 0.00168526 (W 0.00150277) | 0.810775 ± 0.00326695 (W 0.00389651) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.54301 ± 0.0214424 (W 0.007831) | 14.0712 ± 0.0628483 (W 0.0663352) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.08562 ± 0.00475239 (W 0.00750187) | 4.32499 ± 0.090968 (W 0.131295) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.152485 ± 0.00157361 (W 0.00102788) | 0.282251 ± 0.00394989 (W 0.00634707) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.483814 ± 0.00294178 (W 0.00239532) | 0.95414 ± 0.00355656 (W 0.00336018) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.684748 ± 0.00174749 (W 0.00286064) | 0.974857 ± 0.00291368 (W 0.0251587) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 11.4177 ± 0.0324639 (W 0.0268695) | 19.9296 ± 0.127102 (W 0.113158) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 14.8591 ± 0.030256 (W 0.0263179) | 21.1816 ± 0.754797 (W 1.68663) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.3078 ± 0.0157932 (W 0.00408924) | 4.75518 ± 0.0122582 (W 0.0765523) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.57903 ± 0.0209529 (W 0.00377812) | 5.10462 ± 0.0792511 (W 0.0958631) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.168515 ± 0.000771272 (W 0.000873173) | 0.30792 ± 0.0044974 (W 0.00524612) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.187464 ± 0.00104409 (W 0.00125997) | 0.33749 ± 0.00361261 (W 0.00258033) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.60678 ± 0.000865388 (W 0.00293616) | 1.136 ± 0.00582115 (W 0.00592554) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.606971 ± 0.00235505 (W 0.0013254) | 1.13778 ± 0.00392364 (W 0.00212077) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.8914 ± 0.0975832 (W 0.0148213) | 20.7622 ± 0.139008 (W 0.0617698) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.0155 ± 0.0978254 (W 0.00746778) | 20.8544 ± 0.109443 (W 0.053304) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.8724 ± 0.01118 (W 0.0135165) | 24.8076 ± 0.0512588 (W 0.0789865) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.9524 ± 1.35928 (W 0.0314016) | 24.8331 ± 0.0500659 (W 0.053595) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.64967 ± 0.00293722 (W 0.00275146) | 1.19774 ± 0.0101609 (W 0.00707818) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.6453 ± 0.00139124 (W 0.00397347) | 1.19673 ± 0.0105005 (W 0.00448824) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.850293 ± 0.00253457 (W 0.00187197) | 1.44012 ± 0.00689488 (W 0.00524351) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.857172 ± 0.00421033 (W 0.00196076) | 1.46014 ± 0.0054543 (W 0.00432758) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 16.343 ± 0.0194258 (W 0.02236) | 28.6888 ± 0.113152 (W 0.0809991) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 16.4247 ± 0.129106 (W 0.0264922) | 29.1117 ± 0.118327 (W 0.830565) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 20.6298 ± 0.0222654 (W 0.0289118) | 32.9752 ± 0.149353 (W 0.108371) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 20.6728 ± 0.0460676 (W 0.0520107) | 33.4673 ± 0.150129 (W 0.242419) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.916411 ± 0.00185554 (W 0.00433125) | 1.4791 ± 0.00647237 (W 0.00886087) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.918791 ± 0.00217946 (W 0.00407933) | 1.48414 ± 0.00842153 (W 0.00763011) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.098057 ± 0.00136338 (W 0.000821845) | 0.140076 ± 0.00121039 (W 0.00421607) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.096157 ± 0.00139307 (W 0.000464134) | 0.137695 ± 0.0038311 (W 0.00402548) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 5.33994 ± 0.119484 (W 0.110054) | 5.01477 ± 0.0432786 (W 0.436182) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 5.07486 ± 0.0522928 (W 0.197503) | 5.01497 ± 0.00276571 (W 0.0234922) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `ab39658f140be79f406e1c48cacec6b523c0b233`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `657219a9141d94d4d2b40f1ea8f02451185526016483f8e703d3d39a93bfbb00`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-small-aocl-t8-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T073712Z-p276.2-small-aocl-t8-a/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.2.0; kernel dispatched to `blis=zen5, flame=avx512`; openmp threading; config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 24 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2863804 kHz, mean 2973824.508 kHz, median 2970747.0 kHz; max 55.125 °C; observer `8-15`; min_freq_khz 2850000 (18 cell(s), 5043 sample(s))
</details>

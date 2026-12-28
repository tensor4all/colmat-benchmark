# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T09:01:56.773609Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.02%, worst 707.55% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 102 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.65%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001259 ± 3.80832e-05 (W 1.80887e-05) | 0.00239 ± 5.82266e-05 (W 0.000236506) | 0.00077 ± 1.1547e-05 (W 2.19089e-05) | 🔵 colmat 1.90× faster than `faer` | 🔴 colmat 1.64× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002699 ± 3.76431e-05 (W 2.70185e-05) | 0.00473 ± 9.92321e-05 (W 0.000570579) | 0.00574 ± 2.70247e-05 (W 2.91239e-05) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003929 ± 6.09945e-05 (W 3.76829e-05) | 0.00933 ± 4.58258e-05 (W 0.000115954) | 0.019279 ± 3.78594e-05 (W 3.97781e-05) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 4.91× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00776 ± 3.60555e-05 (W 4.59053e-05) | 0.045818 ± 0.0159562 (W 0.0162958) | 0.012099 ± 5.80259e-05 (W 0.000795957) | 🔵 colmat 5.90× faster than `faer` (marginal: spread 0.79 of the difference) | 🔵 colmat 1.56× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02153 ± 4.56107e-05 (W 3.41204e-05) | 0.121626 ± 0.00198948 (W 0.0255421) | 0.033908 ± 0.000133043 (W 0.000104925) | 🔵 colmat 5.65× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052949 ± 0.000129114 (W 0.00019397) | 0.154085 ± 0.00186406 (W 0.0368151) | 0.071667 ± 0.000109986 (W 0.000820412) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.161614 ± 0.000636781 (W 0.0001996) | 0.245242 ± 0.00227617 (W 0.00576459) | 0.208264 ± 0.000932491 (W 0.0011283) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.417977 ± 0.0041622 (W 0.00268772) | 0.472195 ± 0.00854244 (W 0.0139063) | 0.483035 ± 0.00120179 (W 0.00149555) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.34469 ± 0.00073797 (W 0.00712858) | 1.34008 ± 0.00281039 (W 0.00584413) | 1.58663 ± 0.00757223 (W 0.0068904) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068438 ± 0.000549939 (W 0.000396839) | 0.188984 ± 0.00042 (W 0.000655034) | 0.128416 ± 0.00114643 (W 0.00140901) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.137496 ± 0.00563234 (W 0.0269823) | 0.147575 ± 0.00316242 (W 0.00173629) | 0.146845 ± 0.000860204 (W 0.00484968) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.051528 ± 0.000142163 (W 0.000247476) | 0.095547 ± 0.00273805 (W 0.00206355) | 0.079828 ± 0.00052 (W 0.000714001) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053109 ± 0.000350681 (W 0.000174454) | 0.075358 ± 0.000310548 (W 0.000279162) | 0.086197 ± 0.000610437 (W 0.000794389) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0013 ± 3.78594e-05 (W 2.07364e-05) | 0.00238 ± 5.56776e-05 (W 0.000211847) | 0.00079 ± 5.7735e-06 (W 1.92354e-05) | 🔵 colmat 1.83× faster than `faer` | 🔴 colmat 1.65× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00285 ± 3.09892e-05 (W 0.000104887) | 0.00475 ± 0.000145029 (W 0.000146336) | 0.00574 ± 3.05505e-05 (W 3.57939e-05) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00377 ± 6.80686e-05 (W 4.43847e-05) | 0.00965 ± 9.88956e-05 (W 0.000165536) | 0.019269 ± 0.000172946 (W 3.65964e-05) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 5.11× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00849 ± 3.21455e-05 (W 7.38668e-05) | 0.042649 ± 0.0169236 (W 0.016302) | 0.01209 ± 1.1547e-05 (W 6.5881e-05) | 🔵 colmat 5.02× faster than `faer` (marginal: spread 0.90 of the difference) | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022999 ± 0.000174356 (W 5.25195e-05) | 0.116016 ± 0.0233352 (W 0.0267823) | 0.034049 ± 4.04145e-05 (W 0.000225274) | 🔵 colmat 5.04× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051688 ± 0.000346252 (W 0.000124641) | 0.166705 ± 0.00535498 (W 0.0264143) | 0.071837 ± 0.000198411 (W 0.000990852) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.167105 ± 0.000359212 (W 0.000378254) | 0.241333 ± 0.00210103 (W 0.00343011) | 0.209003 ± 0.000859122 (W 0.00109896) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.417897 ± 0.00385673 (W 0.00383224) | 0.467166 ± 0.0070721 (W 0.0061354) | 0.484365 ± 0.000574195 (W 0.00203909) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.34877 ± 0.00152907 (W 0.0059327) | 1.33703 ± 0.0019201 (W 0.00554339) | 1.58463 ± 0.00549415 (W 0.0118003) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.053408 ± 0.000403188 (W 0.000165555) | 0.743827 ± 0.00874432 (W 0.016581) | 0.102147 ± 0.00081257 (W 0.000182886) | 🔵 colmat 13.93× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.140435 ± 0.0139636 (W 0.00834827) | 0.163284 ± 0.000440318 (W 0.000934949) | 0.194124 ± 0.0138213 (W 0.00423911) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.052958 ± 0.000458498 (W 0.000102011) | 0.075498 ± 0.000210927 (W 0.000406791) | 0.086137 ± 0.000816721 (W 0.000786468) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051828 ± 0.000288271 (W 0.000104959) | 0.093947 ± 0.00150053 (W 0.0041932) | 0.079908 ± 0.000345278 (W 0.0002834) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00182 ± 1.1547e-05 (W 3.97492e-05) | 0.003259 ± 3.61985e-05 (W 3.17994e-05) | 0.004589 ± 1.70392e-05 (W 2.95669e-05) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00422 ± 2.3094e-05 (W 4.64887e-05) | 0.010429 ± 7.78267e-05 (W 0.000182522) | 0.010419 ± 7.26659e-05 (W 0.000130688) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01147 ± 4.50925e-05 (W 6.36655e-05) | 0.015009 ± 7.508e-05 (W 0.000116324) | 0.022319 ± 9.81495e-05 (W 8.52719e-05) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02599 ± 6.97878e-05 (W 4.14632e-05) | 0.065438 ± 0.00136654 (W 0.0106155) | 0.036979 ± 0.000166103 (W 9.83377e-05) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.079447 ± 0.00056072 (W 0.000107081) | 0.115616 ± 0.000781366 (W 0.00339441) | 0.113567 ± 0.000115529 (W 0.000817254) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.188454 ± 0.00070088 (W 0.0010446) | 0.221013 ± 0.00407236 (W 0.00427128) | 0.256112 ± 0.00129323 (W 0.000821226) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.63115 ± 0.00198094 (W 0.0022085) | 0.62982 ± 0.00204182 (W 0.00200246) | 0.803075 ± 0.00117868 (W 0.00189889) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.50023 ± 0.00450852 (W 0.00488113) | 1.49824 ± 0.00282987 (W 0.00522394) | 1.8897 ± 0.00261781 (W 0.00323475) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.02616 ± 0.00334021 (W 0.00598352) | 5.01656 ± 0.00625509 (W 0.00541224) | 6.40304 ± 0.00773217 (W 0.0100061) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.213774 ± 0.00405058 (W 0.00101949) | 0.288391 ± 0.000666133 (W 0.00109406) | 0.375678 ± 0.00303388 (W 0.00205212) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.31435 ± 0.00203927 (W 0.012852) | 0.290041 ± 0.0178235 (W 0.011288) | 0.549152 ± 0.00140944 (W 0.00739161) | · | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.189554 ± 0.000479305 (W 0.00112353) | 0.243652 ± 0.00298974 (W 0.0169754) | 0.258662 ± 0.000654319 (W 0.00112558) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194674 ± 0.00148689 (W 0.00142237) | 0.201914 ± 0.001861 (W 0.0014429) | 0.296231 ± 0.00211556 (W 0.000690617) | · | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00188 ± 4.72582e-05 (W 4.12311e-05) | 0.00326 ± 1.18462e-05 (W 3.1132e-05) | 0.00458 ± 1.76163e-05 (W 2.28298e-05) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00451 ± 2.88675e-05 (W 3.6169e-05) | 0.01036 ± 4.56107e-05 (W 0.000147093) | 0.01027 ± 1e-05 (W 7.05705e-05) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01152 ± 3.45977e-05 (W 3.56693e-05) | 0.014979 ± 3.52184e-05 (W 0.000119416) | 0.022449 ± 0.000156622 (W 9.20994e-05) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025009 ± 9.71253e-05 (W 4.71169e-05) | 0.062958 ± 0.00209772 (W 0.00876586) | 0.037089 ± 4.16333e-05 (W 0.000124997) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.079678 ± 0.000147886 (W 0.000124861) | 0.115377 ± 0.00197055 (W 0.001995) | 0.113246 ± 0.000215361 (W 0.000794393) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.199884 ± 0.00206416 (W 0.000882885) | 0.220733 ± 0.00215857 (W 0.00437699) | 0.255842 ± 0.00080575 (W 0.000706951) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.632051 ± 0.00352037 (W 0.00327177) | 0.62965 ± 0.00341698 (W 0.00289925) | 0.802595 ± 0.00271998 (W 0.00174404) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.50092 ± 0.000701071 (W 0.00271375) | 1.49945 ± 0.00214106 (W 0.00528104) | 1.88239 ± 0.00144758 (W 0.00322244) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.03687 ± 0.00408361 (W 0.0108573) | 5.01857 ± 0.00652313 (W 0.00652511) | 6.42243 ± 0.0153808 (W 0.0115674) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.192174 ± 0.00192511 (W 0.00103999) | 1.59704 ± 0.00486551 (W 0.01717) | 0.32621 ± 0.00341987 (W 0.00165322) | 🔵 colmat 8.31× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.3185 ± 0.00253277 (W 0.0048047) | 0.32445 ± 0.000244199 (W 0.0122293) | 0.572312 ± 0.0108931 (W 0.00150856) | · | 🔵 colmat 1.80× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.195744 ± 0.00630755 (W 0.000978811) | 0.202013 ± 0.00316698 (W 0.00106696) | 0.296641 ± 0.00109342 (W 0.00179773) | · | 🔵 colmat 1.52× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.190644 ± 0.000771168 (W 0.000945849) | 0.244232 ± 0.0161681 (W 0.0136241) | 0.259972 ± 0.000681347 (W 0.000944081) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1e-05 (W 3.56371e-05) | 0.00227 ± 0.000123249 (W 0.000295708) | 0.00045 ± 5.7735e-06 (W 2.44949e-05) | 🔵 colmat 3.60× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00197 ± 3.78594e-05 (W 3.31662e-05) | 0.00308 ± 6.65833e-05 (W 0.00011929) | 0.00288 ± 5.7735e-06 (W 2.6119e-05) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00422 ± 4.0501e-05 (W 5.72556e-05) | 0.00504 ± 5.50757e-05 (W 0.000426881) | 0.00954 ± 5.7735e-06 (W 2.90379e-05) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00469 ± 8.0829e-05 (W 6.56978e-05) | 0.044499 ± 0.00477341 (W 0.00630625) | 0.00657 ± 3.00056e-05 (W 7.00307e-05) | 🔵 colmat 9.49× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011769 ± 9.53939e-05 (W 3.45297e-05) | 0.156925 ± 0.0414688 (W 0.0389997) | 0.015989 ± 9.05373e-05 (W 9.8551e-05) | 🔵 colmat 13.33× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026239 ± 4.45758e-05 (W 5.1548e-05) | 0.201884 ± 0.0139474 (W 0.0624259) | 0.032579 ± 0.000196977 (W 0.000676572) | 🔵 colmat 7.69× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.080417 ± 0.000196266 (W 0.000101328) | 0.272842 ± 0.0106388 (W 0.0564841) | 0.095567 ± 0.000112694 (W 0.000422054) | 🔵 colmat 3.39× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.198564 ± 0.0010922 (W 0.0008634) | 0.383918 ± 0.0633189 (W 0.0648573) | 0.229833 ± 0.00159291 (W 0.0011143) | 🔵 colmat 1.93× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.690628 ± 0.000821361 (W 0.00389232) | 0.806234 ± 0.0011295 (W 0.00477143) | 0.672379 ± 0.00167479 (W 0.00199706) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036829 ± 5.7735e-06 (W 0.000240735) | 0.179564 ± 0.000450333 (W 0.0013368) | 0.062648 ± 0.000494683 (W 0.000348684) | 🔵 colmat 4.88× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.026569 ± 0.000190875 (W 0.000254781) | 0.059568 ± 0.00262387 (W 0.00228861) | 0.047799 ± 0.000350457 (W 0.000384379) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.025269 ± 4.52806e-05 (W 6.87328e-05) | 0.048799 ± 0.000630928 (W 0.00109846) | 0.036449 ± 0.000251064 (W 0.000298066) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.028679 ± 0.000763577 (W 0.000181191) | 0.039129 ± 0.000657368 (W 0.000530094) | 0.056279 ± 0.00128091 (W 0.00103924) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 2.94958e-05) | 0.00215 ± 0.000244336 (W 0.000520701) | 0.00044 ± 5.7735e-06 (W 2.28035e-05) | 🔵 colmat 3.47× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00193 ± 1.21244e-05 (W 3.78153e-05) | 0.00309 ± 7.23418e-05 (W 0.000109864) | 0.002879 ± 1.00167e-05 (W 2.48998e-05) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00294 ± 4.72582e-05 (W 2.60768e-05) | 0.00489 ± 0.000125381 (W 0.000110717) | 0.00951 ± 3.78594e-05 (W 4.26415e-05) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00443 ± 4.16333e-05 (W 3.24037e-05) | 0.045529 ± 0.00436495 (W 0.00555665) | 0.00651 ± 4.3589e-05 (W 9.64168e-05) | 🔵 colmat 10.28× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011809 ± 0.000153353 (W 6.27391e-05) | 0.157095 ± 0.0409483 (W 0.0312657) | 0.01599 ± 5.50757e-06 (W 0.000197206) | 🔵 colmat 13.30× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027359 ± 6.96443e-05 (W 0.00010304) | 0.097047 ± 0.0621918 (W 0.0523603) | 0.032739 ± 0.000153731 (W 0.000952927) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082237 ± 0.00010591 (W 9.55369e-05) | 0.272071 ± 0.00237756 (W 0.0472041) | 0.095607 ± 0.00020664 (W 0.000427048) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.195204 ± 0.00049933 (W 0.000925902) | 0.388567 ± 0.0206328 (W 0.0558218) | 0.230853 ± 0.00116092 (W 0.00156965) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.686898 ± 0.0032428 (W 0.00390926) | 0.804094 ± 0.00415903 (W 0.00598222) | 0.674978 ± 0.00221711 (W 0.00130894) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045929 ± 0.000180583 (W 9.44526e-05) | 0.391088 ± 0.00743825 (W 0.00821991) | 0.055528 ± 0.000168395 (W 0.00012631) | 🔵 colmat 8.52× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.030629 ± 0.00203296 (W 0.000192016) | 0.047379 ± 0.000308443 (W 0.000626987) | 0.084977 ± 0.00838238 (W 0.00162078) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.027649 ± 6.65833e-05 (W 6.10737e-05) | 0.038189 ± 0.000115036 (W 0.000235117) | 0.057278 ± 0.00214007 (W 0.000693924) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02528 ± 0.000109409 (W 7.43519e-05) | 0.049089 ± 0.000900672 (W 0.00169251) | 0.036959 ± 0.000766312 (W 0.000166725) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00184 ± 5.7735e-06 (W 1.48324e-05) | 0.00294 ± 9.65419e-05 (W 0.000171191) | 0.00224 ± 1.1547e-05 (W 1.30384e-05) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00448 ± 7.45453e-05 (W 4.32435e-05) | 0.00764 ± 9.59184e-05 (W 0.000164104) | 0.005049 ± 5.50757e-06 (W 0.000125033) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00611 ± 4.16333e-05 (W 4.64241e-05) | 0.014779 ± 1.58219e-05 (W 0.000114809) | 0.010349 ± 3.66106e-05 (W 5.11683e-05) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013129 ± 0.000246847 (W 5.82263e-05) | 0.076608 ± 0.00128002 (W 0.0124393) | 0.01695 ± 0.000107858 (W 9.36979e-05) | 🔵 colmat 5.84× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040149 ± 4.00042e-05 (W 3.35291e-05) | 0.140216 ± 0.0072639 (W 0.00958303) | 0.050948 ± 0.000133593 (W 0.000391131) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.097327 ± 0.000262742 (W 0.000125698) | 0.167905 ± 0.0144998 (W 0.0143007) | 0.115256 ± 0.000603117 (W 0.000340324) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.30928 ± 0.00110218 (W 0.00112581) | 0.380038 ± 0.00121897 (W 0.0030134) | 0.33617 ± 0.000542236 (W 0.00171818) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.763876 ± 0.00205052 (W 0.00269906) | 0.790255 ± 0.00748982 (W 0.00666598) | 0.808665 ± 0.0020636 (W 0.00245376) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.51105 ± 0.00200097 (W 0.00527904) | 2.50895 ± 0.00432527 (W 0.00742342) | 2.60177 ± 0.00529713 (W 0.0188702) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101847 ± 0.000968616 (W 0.000189201) | 0.283891 ± 0.000569298 (W 0.00112398) | 0.161684 ± 0.00175793 (W 0.00180595) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.161045 ± 0.000882742 (W 0.00241232) | 0.173744 ± 0.000390816 (W 0.00129726) | 0.255802 ± 0.000237557 (W 0.00131563) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.099457 ± 0.00120666 (W 0.000126599) | 0.142416 ± 0.00466846 (W 0.00454277) | 0.119416 ± 0.000115036 (W 0.000313222) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096397 ± 0.00243254 (W 0.000246331) | 0.109346 ± 9.07377e-05 (W 0.000200301) | 0.131546 ± 0.000481069 (W 0.00129202) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00158 ± 2e-05 (W 1.51658e-05) | 0.0029 ± 6.9282e-05 (W 0.000127766) | 0.00226 ± 1.1547e-05 (W 1.34164e-05) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00341 ± 1.95021e-05 (W 2.16795e-05) | 0.007539 ± 9.06661e-05 (W 0.000104701) | 0.00495 ± 8.02517e-05 (W 6.42044e-05) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006399 ± 3.00056e-05 (W 0.000460044) | 0.014639 ± 0.000214593 (W 0.000216862) | 0.01027 ± 3.82143e-05 (W 0.0001196) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013699 ± 9.45533e-05 (W 3.19734e-05) | 0.049498 ± 0.0158619 (W 0.0163411) | 0.01686 ± 0.000113359 (W 0.000173762) | 🔵 colmat 3.61× faster than `faer` (marginal: spread 0.81 of the difference) | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040259 ± 4.04145e-05 (W 6.87117e-05) | 0.120657 ± 0.018921 (W 0.00400551) | 0.051229 ± 0.000256028 (W 0.00063972) | 🔵 colmat 3.00× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.093717 ± 0.000315647 (W 0.000322444) | 0.181724 ± 0.0131115 (W 0.0168234) | 0.115106 ± 0.00071492 (W 0.000532374) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31305 ± 0.00127516 (W 0.000999385) | 0.377828 ± 0.00147726 (W 0.00411897) | 0.336999 ± 0.00114474 (W 0.0014514) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.765125 ± 0.00206629 (W 0.00190236) | 0.787555 ± 0.00424777 (W 0.0076725) | 0.828693 ± 0.00211351 (W 0.0016324) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.51417 ± 0.00583306 (W 0.00557351) | 2.51293 ± 0.00620482 (W 0.00859541) | 2.60119 ± 0.00658487 (W 0.0165535) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109687 ± 0.000130577 (W 0.000254614) | 0.804235 ± 0.00995029 (W 0.0161427) | 0.153665 ± 0.000528867 (W 0.000384058) | 🔵 colmat 7.33× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.142525 ± 0.0125807 (W 0.00228781) | 0.166425 ± 0.00053507 (W 0.00178341) | 0.266461 ± 0.00105237 (W 0.0219726) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.93 of the difference) | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.097787 ± 0.000495779 (W 0.000256281) | 0.109427 ± 0.000320776 (W 0.00034313) | 0.136505 ± 0.000923573 (W 0.0012962) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099627 ± 0.000307078 (W 9.11115e-05) | 0.142585 ± 0.000102715 (W 0.00250288) | 0.119687 ± 0.000330465 (W 0.000260768) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00453 ± 6.97161e-05 (W 3.9802e-05) | 0.00518 ± 5.72742e-05 (W 2.88097e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00581 ± 9.50438e-05 (W 8.02571e-05) | 0.00501 ± 2.08167e-05 (W 0.000739507) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.016559 ± 0.000193124 (W 0.000122001) | 0.02433 ± 0.000161494 (W 0.000208327) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.02009 ± 0.000171931 (W 0.000121591) | 0.020369 ± 0.000147309 (W 0.000195088) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.038569 ± 0.000265141 (W 0.000476256) | 0.058708 ± 0.000422465 (W 0.000348758) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040198 ± 3.50761e-05 (W 0.000133451) | 0.049608 ± 0.000244357 (W 0.000406558) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075228 ± 0.000795885 (W 0.000712852) | 0.175514 ± 0.000533667 (W 0.00128688) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070167 ± 0.00077646 (W 0.000307877) | 0.093887 ± 0.000293087 (W 0.000816045) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.203794 ± 0.00152858 (W 0.00123524) | 1.5054 ± 0.00963791 (W 0.0158449) | - | 🔵 colmat 7.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.426247 ± 0.00429937 (W 0.00241172) | 0.494385 ± 0.018556 (W 0.0185871) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.739826 ± 0.00148541 (W 0.00158778) | 8.64657 ± 0.04143 (W 0.0687433) | - | 🔵 colmat 11.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.67749 ± 0.0192936 (W 0.0068768) | 3.90452 ± 0.0224366 (W 0.0492278) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.158725 ± 0.000304467 (W 0.001021) | 0.62808 ± 0.0136412 (W 0.00667657) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.182404 ± 0.00194641 (W 0.000569366) | 0.287231 ± 0.00584146 (W 0.00160805) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.89453 ± 0.0056756 (W 0.00666574) | 21.8956 ± 0.164423 (W 0.0335826) | - | 🔵 colmat 11.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.93335 ± 0.0292568 (W 0.0271379) | 7.74186 ± 0.236559 (W 0.0226249) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.04777 ± 0.00920864 (W 0.00445213) | 20.1542 ± 1.1432 (W 0.027953) | - | 🔵 colmat 19.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.45782 ± 0.187235 (W 0.0158647) | 7.68034 ± 31.3198 (W 0.43391) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.062378 ± 0.000271539 (W 0.000744768) | 0.63941 ± 0.0110267 (W 0.0132356) | - | 🔵 colmat 10.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.115666 ± 0.00210915 (W 0.00033433) | 0.247462 ± 0.0128985 (W 0.0040905) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00257 ± 5.7735e-06 (W 2.09332e-05) | 0.00273 ± 6.62596e-05 (W 1.22556e-05) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0022 ± 1.52753e-05 (W 2.58844e-05) | 0.00233 ± 5.7735e-06 (W 2.94958e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00807 ± 0.000237887 (W 6.176e-05) | 0.019569 ± 7.0946e-05 (W 2.30933e-05) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00755 ± 0.000276466 (W 4.63487e-05) | 0.011329 ± 2.00083e-05 (W 3.07132e-05) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01867 ± 4.33628e-05 (W 5.44995e-05) | 0.032699 ± 0.000247588 (W 0.000297248) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01796 ± 1.95021e-05 (W 8.45358e-05) | 0.025139 ± 0.000360555 (W 0.000236603) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029869 ± 0.000175594 (W 0.000200674) | 0.064228 ± 0.000863655 (W 0.0287267) | - | 🔵 colmat 2.15× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034269 ± 0.000287112 (W 0.000229107) | 0.046529 ± 0.000344814 (W 0.00111196) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.096757 ± 0.000450814 (W 0.000736125) | 0.354559 ± 0.00293933 (W 0.0291896) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.125646 ± 0.000701926 (W 0.000506774) | 0.221953 ± 0.00641468 (W 0.0181388) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.32211 ± 0.00366796 (W 0.00192761) | 1.24959 ± 0.0213925 (W 0.0227515) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.457196 ± 0.0112962 (W 0.00145308) | 1.42789 ± 0.337275 (W 0.0133072) | - | 🔵 colmat 3.12× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00472 ± 5.7735e-06 (W 3.79368e-05) | 0.00557 ± 1.09697e-05 (W 4.05611e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00682 ± 2.02567e-05 (W 4.87155e-05) | 0.005839 ± 1.12694e-05 (W 0.000146285) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01574 ± 3.56417e-05 (W 9.27162e-05) | 0.024979 ± 0.00014 (W 0.000222848) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021339 ± 1.73205e-05 (W 9.48008e-05) | 0.02015 ± 0.000113725 (W 0.000149801) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.032229 ± 0.000161391 (W 0.000253022) | 0.055508 ± 9.26661e-05 (W 0.000246303) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.041529 ± 0.000276062 (W 0.000119659) | 0.047619 ± 5.87963e-05 (W 0.000231176) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.058298 ± 0.000625508 (W 0.000447404) | 0.140555 ± 0.000721374 (W 0.00129025) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071148 ± 3.60555e-05 (W 0.000413937) | 0.091907 ± 0.000791707 (W 0.000619298) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.201963 ± 0.000761597 (W 0.00287834) | 1.10723 ± 0.0139746 (W 0.0177947) | - | 🔵 colmat 5.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.253202 ± 0.00341158 (W 0.00141022) | 0.442857 ± 0.0289633 (W 0.0169052) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.703808 ± 0.000975004 (W 0.00261355) | 7.16048 ± 0.295125 (W 0.0684368) | - | 🔵 colmat 10.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.94049 ± 0.0192324 (W 0.00295928) | 3.6491 ± 0.0280037 (W 0.0506742) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00361 ± 1.47309e-05 (W 3.90794e-05) | 0.00395 ± 1.76163e-05 (W 2.18449e-05) | 0.00486 ± 6.55744e-05 (W 7.1624e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00465 ± 5.7735e-06 (W 8.0661e-05) | 0.00489 ± 2.64575e-05 (W 4e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01424 ± 0.000145294 (W 0.0001245) | 0.016409 ± 6.28517e-05 (W 0.000171182) | 0.01819 ± 4.04145e-05 (W 6.53475e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016579 ± 0.000273478 (W 0.000105044) | 0.01967 ± 0.000242487 (W 0.000213348) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026969 ± 7.2111e-05 (W 0.000101278) | 0.037059 ± 0.00033828 (W 0.00101559) | 0.040599 ± 0.00010504 (W 0.000114862) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032149 ± 0.000158745 (W 0.000234243) | 0.048329 ± 0.000362492 (W 0.00112002) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049869 ± 0.000439068 (W 0.000327173) | 0.069858 ± 0.000150766 (W 0.00103732) | 0.077938 ± 0.000235018 (W 0.00024025) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057028 ± 0.000489629 (W 0.000497784) | 0.079437 ± 0.000811316 (W 0.000989348) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.173885 ± 0.00020502 (W 0.00107538) | 0.384068 ± 0.0109098 (W 0.0185803) | 0.214683 ± 0.000651997 (W 0.00166803) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.366918 ± 0.00111578 (W 0.00162032) | 0.421187 ± 0.016476 (W 0.0146779) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.64234 ± 0.00445054 (W 0.00154192) | 1.76759 ± 0.0136478 (W 0.0486786) | 0.833574 ± 0.001933 (W 0.00603636) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.43612 ± 0.00815377 (W 0.00163356) | 1.8393 ± 0.0266243 (W 0.0386233) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.109527 ± 0.000328664 (W 0.000775104) | 0.211783 ± 0.00143591 (W 0.00177976) | 0.104246 ± 0.00086525 (W 0.00134967) | 🔵 colmat 1.93× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128346 ± 0.000269506 (W 0.000614925) | 0.233013 ± 0.00095296 (W 0.00170405) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.52707 ± 0.017625 (W 0.00292426) | 3.42106 ± 0.0742687 (W 0.00984105) | 1.89205 ± 0.00444081 (W 0.00361065) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.81322 ± 0.017664 (W 0.00654481) | 3.6781 ± 0.0266393 (W 0.011802) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.860822 ± 0.00370381 (W 0.00526096) | 1.77205 ± 0.0517292 (W 0.0656335) | 4.59574 ± 0.00622802 (W 0.00625078) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 5.34× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.13498 ± 0.00436159 (W 0.00302803) | 1.8496 ± 0.0373007 (W 0.0729826) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.038999 ± 0.000217945 (W 0.000196163) | 0.070068 ± 0.00150662 (W 0.00209332) | 0.257331 ± 0.000264172 (W 0.00144682) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 6.60× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.055949 ± 9.58662e-05 (W 0.000355235) | 0.088597 ± 0.000694644 (W 0.00517476) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0017 ± 2.3094e-05 (W 1.30384e-05) | 0.00189 ± 0.00011547 (W 1.64317e-05) | 0.00189 ± 1.1547e-05 (W 1.81659e-05) | · | 🔵 colmat 1.11× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00216 ± 1.52753e-05 (W 3.08221e-05) | 0.00231 ± 5.7735e-06 (W 3.70135e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00619 ± 5.7735e-06 (W 1.66493e-05) | 0.01009 ± 3.78594e-05 (W 2.48254e-05) | 0.00774 ± 2.82902e-05 (W 7.09662e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00752 ± 2.70247e-05 (W 4.93275e-05) | 0.01136 ± 5.05008e-05 (W 3.75273e-05) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.015099 ± 0.000153157 (W 6.48406e-05) | 0.021359 ± 3.60555e-05 (W 0.000203841) | 0.01762 ± 6.55006e-05 (W 6.47094e-05) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01759 ± 6.40859e-05 (W 8.12361e-05) | 0.025269 ± 0.000208087 (W 0.000204925) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025259 ± 0.000539546 (W 0.000108167) | 0.037499 ± 7.54983e-05 (W 0.000277363) | 0.039598 ± 0.000277705 (W 0.000653591) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030679 ± 0.000162194 (W 0.000170353) | 0.043239 ± 0.000463573 (W 0.000685999) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.081347 ± 0.000777775 (W 0.000476204) | 0.164535 ± 0.0176753 (W 0.0170021) | 0.138305 ± 0.00162532 (W 0.00140348) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.101087 ± 0.000884251 (W 0.000354072) | 0.183144 ± 0.00317295 (W 0.0158768) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.303361 ± 0.00180082 (W 0.00170732) | 0.562833 ± 0.0363235 (W 0.0267808) | 0.599791 ± 0.00294551 (W 0.00332952) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.369959 ± 0.00100777 (W 0.00188414) | 0.64048 ± 0.0126399 (W 0.0284902) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004209 ± 3.23574e-05 (W 2.58109e-05) | 0.00422 ± 2.64575e-05 (W 4.15114e-05) | 0.00491 ± 1.73205e-05 (W 3.58776e-05) | · | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005599 ± 5.5109e-05 (W 5.59464e-05) | 0.0055 ± 3.25115e-05 (W 6.91462e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.014729 ± 8.44413e-05 (W 7.13253e-05) | 0.01623 ± 1.0504e-05 (W 0.000124524) | 0.01781 ± 0.000320219 (W 4.69393e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0171 ± 2.5632e-05 (W 0.000106997) | 0.01897 ± 0.000219728 (W 0.000130871) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028669 ± 0.000155349 (W 0.000167183) | 0.034409 ± 0.000336204 (W 0.000311609) | 0.040699 ± 0.000111447 (W 6.83315e-05) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033318 ± 0.000105642 (W 0.000152414) | 0.046219 ± 0.000127738 (W 0.000327437) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047039 ± 0.000308058 (W 0.000286111) | 0.064198 ± 0.000134288 (W 0.000304385) | 0.090658 ± 0.00156393 (W 0.00081029) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.056978 ± 0.000354034 (W 0.000220636) | 0.075927 ± 0.000215152 (W 0.00033267) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.167915 ± 0.000177858 (W 0.00116588) | 0.344409 ± 0.0108548 (W 0.0161008) | 0.232363 ± 0.00234711 (W 0.00171267) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.368978 ± 0.00203178 (W 0.00198837) | 0.351029 ± 0.00616364 (W 0.0132737) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.601441 ± 0.000905778 (W 0.00245128) | 1.51525 ± 0.019785 (W 0.0338616) | 0.828484 ± 0.00256578 (W 0.00324314) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.40952 ± 0.0146024 (W 0.00354961) | 1.6126 ± 0.0496921 (W 0.0503174) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00937 ± 3.55949e-05 (W 4.62839e-05) | 0.00732 ± 1.57162e-05 (W 4.60565e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01108 ± 0.000125831 (W 0.000102109) | 0.00808 ± 7.89958e-05 (W 6.63114e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.034368 ± 0.000295314 (W 0.000228867) | 0.032899 ± 0.000112398 (W 0.000170646) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039169 ± 0.00015019 (W 0.000315768) | 0.032139 ± 0.000109697 (W 9.49737e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.081477 ± 0.000712907 (W 0.00089709) | 0.083217 ± 0.000456837 (W 0.000415563) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119407 ± 0.00222059 (W 0.000934783) | 0.081907 ± 0.000307832 (W 0.000510186) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.130046 ± 0.000696348 (W 0.000600566) | 0.362958 ± 0.00171156 (W 0.00173149) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.214934 ± 0.00149036 (W 0.00217448) | 0.176324 ± 0.00092479 (W 0.00168056) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.418806 ± 0.00949302 (W 0.000873934) | 2.71772 ± 0.00297151 (W 0.0218232) | - | 🔵 colmat 6.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.857583 ± 0.00636792 (W 0.00364833) | 1.02832 ± 0.0167373 (W 0.00467549) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.49543 ± 0.00650947 (W 0.00245039) | 9.19831 ± 0.0378666 (W 0.0905652) | - | 🔵 colmat 6.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.27497 ± 0.0229765 (W 0.00729771) | 4.59131 ± 0.022383 (W 0.0239619) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.31988 ± 0.000691761 (W 0.00199121) | 0.884453 ± 0.010641 (W 0.0101102) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.369109 ± 0.00138558 (W 0.000870329) | 0.476675 ± 0.00198253 (W 0.00160707) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.78831 ± 0.0786424 (W 0.0258265) | 39.9986 ± 0.23193 (W 0.100068) | - | 🔵 colmat 6.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.74561 ± 0.0245497 (W 0.0220225) | 16.5211 ± 0.140946 (W 0.0272244) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.66281 ± 0.039864 (W 0.00820956) | 22.017 ± 1.57968 (W 3.40148) | - | 🔵 colmat 8.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.8215 ± 0.0485131 (W 0.0238908) | 9.226 ± 0.0827334 (W 0.183337) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.115227 ± 0.00210189 (W 0.000739754) | 0.697768 ± 0.0218226 (W 0.0110826) | - | 🔵 colmat 6.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.194563 ± 0.00458739 (W 0.000876025) | 0.274741 ± 0.0474006 (W 0.00271776) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00398 ± 6.67108e-05 (W 1.80887e-05) | 0.0069 ± 1e-05 (W 1.80056e-05) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00346 ± 3e-05 (W 4.15933e-05) | 0.00349 ± 3.60555e-05 (W 2.77489e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018499 ± 5.7735e-05 (W 0.00011809) | 0.050378 ± 0.0951647 (W 0.000154894) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017949 ± 8.0829e-05 (W 0.000215797) | 0.02032 ± 8.66045e-05 (W 4.50921e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044349 ± 0.000103684 (W 0.000123269) | 0.083777 ± 0.0023185 (W 0.0010683) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044889 ± 0.000224225 (W 0.000187431) | 0.050819 ± 0.000106444 (W 0.000859818) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077058 ± 0.000313784 (W 0.00028959) | 0.169645 ± 0.0914679 (W 0.0872843) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.085187 ± 0.000215523 (W 0.0002018) | 0.098167 ± 0.000314696 (W 0.000472388) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.241943 ± 0.000669679 (W 0.00110898) | 0.883912 ± 0.0737024 (W 0.130224) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.283581 ± 0.000934897 (W 0.00157413) | 0.492425 ± 0.0346531 (W 0.0159741) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.755426 ± 0.000779679 (W 0.002745) | 2.26926 ± 0.099991 (W 0.12866) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.17518 ± 0.00373386 (W 0.0327242) | 1.91156 ± 0.124431 (W 0.0250009) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00948 ± 2.64575e-05 (W 4.14403e-05) | 0.00799 ± 1.18462e-05 (W 3.28664e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01213 ± 4.58258e-05 (W 4.31891e-05) | 0.00877 ± 4.16333e-05 (W 2.62336e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031239 ± 0.000137477 (W 0.000145017) | 0.034139 ± 0.000119304 (W 8.24621e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040909 ± 7e-05 (W 0.000195825) | 0.033829 ± 0.00015308 (W 8.51469e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.064388 ± 0.000425242 (W 0.00021163) | 0.084237 ± 0.000261203 (W 0.000356162) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080198 ± 0.000180602 (W 0.000132651) | 0.084778 ± 9.17624e-05 (W 0.000444469) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108137 ± 0.000297232 (W 0.000648758) | 0.250572 ± 0.000942408 (W 0.00214397) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.134155 ± 0.000701855 (W 0.000374783) | 0.170474 ± 0.000239563 (W 0.00175368) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.405137 ± 0.000724523 (W 0.00177913) | 2.10566 ± 0.00736988 (W 0.0229584) | - | 🔵 colmat 5.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.503834 ± 0.00250951 (W 0.00158878) | 0.95336 ± 0.16454 (W 0.006954) | - | 🔵 colmat 1.89× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.47279 ± 0.00482276 (W 0.00300884) | 7.54737 ± 0.060009 (W 0.0324679) | - | 🔵 colmat 5.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.21966 ± 0.00447978 (W 0.0377632) | 4.41937 ± 0.274348 (W 0.0337267) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008309 ± 4.00042e-05 (W 6.14435e-05) | 0.00674 ± 2.25167e-05 (W 3.66497e-05) | 0.00687 ± 5.64535e-05 (W 7.38058e-05) | 🔴 colmat 1.23× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00975 ± 4.03361e-05 (W 8.51481e-05) | 0.00816 ± 7.02163e-05 (W 4.81799e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029949 ± 0.000399291 (W 0.000231776) | 0.027509 ± 3.60555e-05 (W 7.05634e-05) | 0.029869 ± 0.000111355 (W 0.00012478) | 🔴 colmat 1.09× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034649 ± 0.000490544 (W 0.000306506) | 0.030929 ± 0.000155886 (W 5.35182e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060888 ± 0.000352467 (W 0.000346742) | 0.072498 ± 0.000191572 (W 0.000380736) | 0.076647 ± 0.000253812 (W 0.000191589) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107617 ± 0.00143667 (W 0.000953766) | 0.079668 ± 0.000295127 (W 0.000185839) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104237 ± 0.000505997 (W 0.000764761) | 0.145276 ± 0.00067046 (W 0.000344883) | 0.120846 ± 7.55447e-05 (W 0.00188399) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.196264 ± 0.000503048 (W 0.00145186) | 0.156905 ± 0.00116432 (W 0.00219834) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.377428 ± 0.00097632 (W 0.00223266) | 0.714208 ± 0.00605067 (W 0.00646782) | 0.427067 ± 0.00163696 (W 0.00145951) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.781436 ± 0.00384715 (W 0.00136753) | 0.777656 ± 0.00590107 (W 0.00862176) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.4202 ± 0.00361426 (W 0.00214294) | 2.50925 ± 0.00708517 (W 0.0225444) | 1.34217 ± 0.00169064 (W 0.00356709) | 🔵 colmat 1.77× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 2.93369 ± 0.0114208 (W 0.0038144) | 2.71281 ± 0.00406127 (W 0.0251402) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.263762 ± 0.000875062 (W 0.000961366) | 0.371339 ± 0.0023321 (W 0.000959187) | 0.252212 ± 0.00157488 (W 0.00175276) | 🔵 colmat 1.41× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.30351 ± 0.0010637 (W 0.00115597) | 0.411717 ± 0.000791223 (W 0.00149092) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.08502 ± 0.45763 (W 0.0133348) | 6.73323 ± 0.246947 (W 0.0139005) | 6.22259 ± 1.47443 (W 0.0109496) | 🔵 colmat 1.32× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.07766 ± 0.0728129 (W 0.00865099) | 7.62013 ± 0.166272 (W 0.00846643) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.4563 ± 0.0147405 (W 0.00579165) | 4.43431 ± 0.011774 (W 0.146972) | 10.5733 ± 0.0352173 (W 0.00781808) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 4.30× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 3.00085 ± 0.010499 (W 0.00734746) | 4.71098 ± 0.0888527 (W 0.100798) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.087127 ± 0.000163707 (W 0.000375452) | 0.126716 ± 0.000420991 (W 0.00171381) | 0.336639 ± 0.000711154 (W 0.00174158) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.86× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.120006 ± 0.000651076 (W 0.000237329) | 0.160585 ± 0.000638775 (W 0.00311966) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0028 ± 2e-05 (W 1.92354e-05) | 0.00298 ± 2.64575e-05 (W 1.55628e-05) | 0.00331 ± 0.000104083 (W 3.76829e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00339 ± 2.51661e-05 (W 2.48998e-05) | 0.00351 ± 3.60555e-05 (W 3.30484e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015579 ± 3.25115e-05 (W 0.00010523) | 0.018459 ± 0.000111894 (W 8.70362e-05) | 0.019959 ± 0.000106522 (W 0.000381112) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017879 ± 5.55608e-05 (W 8.65407e-05) | 0.020179 ± 5.67186e-05 (W 5.32569e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038469 ± 8.3865e-05 (W 9.00789e-05) | 0.045438 ± 0.000447426 (W 0.000808901) | 0.046779 ± 0.000796074 (W 0.000639908) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044419 ± 2.88675e-05 (W 6.49792e-05) | 0.050198 ± 0.000568736 (W 0.000215839) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067588 ± 0.000179258 (W 0.000133492) | 0.082778 ± 0.000279887 (W 0.000244328) | 0.075668 ± 0.000658435 (W 0.00103789) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.076828 ± 0.000382727 (W 0.00019424) | 0.089987 ± 0.000169766 (W 0.000402188) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.219393 ± 0.000691689 (W 0.00147021) | 0.368189 ± 0.00469393 (W 0.007581) | 0.260891 ± 0.00169359 (W 0.00180286) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.253332 ± 0.00200111 (W 0.00196244) | 0.395098 ± 0.0124599 (W 0.0159121) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.748856 ± 0.00448269 (W 0.00296679) | 1.09213 ± 0.0264903 (W 0.0281523) | 0.995019 ± 0.000205029 (W 0.00304982) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.00181 ± 0.0135021 (W 0.0116588) | 1.1795 ± 0.0439249 (W 0.0130306) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00919 ± 0 (W 3.8824e-05) | 0.00735 ± 2.64575e-05 (W 3.72317e-05) | 0.007649 ± 4.00042e-05 (W 5.27276e-05) | 🔴 colmat 1.25× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01057 ± 5.7735e-06 (W 7.86842e-05) | 0.008619 ± 4.57202e-05 (W 2.97859e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031279 ± 0.000123423 (W 0.000203396) | 0.028719 ± 0.000209841 (W 4.91935e-05) | 0.032529 ± 0.000100167 (W 7.66812e-05) | 🔴 colmat 1.09× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.036399 ± 9.07377e-05 (W 0.000273593) | 0.032389 ± 8.0829e-05 (W 6.87023e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.058948 ± 0.000489524 (W 0.000358302) | 0.073777 ± 0.000408787 (W 0.000383931) | 0.082357 ± 8.98907e-05 (W 0.00071954) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.069508 ± 0.00026839 (W 0.000555458) | 0.082178 ± 0.000112829 (W 0.000317988) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.102896 ± 0.000452206 (W 0.000346555) | 0.139655 ± 0.00033447 (W 0.00070904) | 0.123276 ± 0.000237136 (W 0.00145519) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.196144 ± 0.000566657 (W 0.00162611) | 0.149496 ± 0.000662571 (W 0.00138793) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.360198 ± 0.00129743 (W 0.0015686) | 0.631591 ± 0.00223476 (W 0.00491875) | 0.438086 ± 0.00818978 (W 0.00278101) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.769816 ± 0.00188322 (W 0.0025516) | 0.674898 ± 0.00597836 (W 0.0110395) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.36505 ± 0.00693029 (W 0.00299784) | 2.35841 ± 0.00933817 (W 0.0262142) | 1.37235 ± 0.00886105 (W 0.00527033) | 🔵 colmat 1.73× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.86284 ± 0.00688178 (W 0.00268209) | 2.57316 ± 0.0101976 (W 0.0275543) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00424 ± 3.05505e-05 (W 2.60768e-05) | 0.00509 ± 3.09892e-05 (W 3.17836e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0056 ± 7.53459e-05 (W 9.63961e-05) | 0.00465 ± 5.55908e-05 (W 0.000101775) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01311 ± 0.000106209 (W 6.19782e-05) | 0.023389 ± 0.000246334 (W 0.000170012) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01729 ± 0.000256392 (W 0.000159431) | 0.017429 ± 0.000193573 (W 0.000117134) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.029839 ± 0.000249393 (W 0.00021312) | 0.059608 ± 0.00149373 (W 0.000525766) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036659 ± 9.2376e-05 (W 0.000163335) | 0.040938 ± 0.000361133 (W 0.000350969) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.046739 ± 0.00055496 (W 0.000225298) | 0.113817 ± 0.000404269 (W 0.00131057) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.064728 ± 0.00152591 (W 0.00134447) | 0.074788 ± 0.0004895 (W 0.000525094) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.153125 ± 0.000954835 (W 0.000521661) | 0.977659 ± 0.0028764 (W 0.0158611) | - | 🔵 colmat 6.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.287001 ± 0.000383145 (W 0.00140884) | 0.380748 ± 0.00510084 (W 0.00624305) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.538003 ± 0.00272783 (W 0.00357294) | 4.90671 ± 0.0665291 (W 0.0665797) | - | 🔵 colmat 9.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13949 ± 0.00652002 (W 0.00435089) | 1.95455 ± 0.0609543 (W 0.0655735) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.128986 ± 0.00108288 (W 0.0011596) | 0.552933 ± 0.0015044 (W 0.00625387) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160155 ± 0.000820731 (W 0.000707425) | 0.201424 ± 0.000259571 (W 0.00753044) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.53737 ± 0.0111651 (W 0.00585438) | 15.8838 ± 0.151656 (W 0.0305535) | - | 🔵 colmat 10.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.55355 ± 0.0314113 (W 0.0699297) | 4.76263 ± 0.0407968 (W 0.01447) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.66058 ± 0.0161536 (W 0.00415917) | 13.3738 ± 4.43197 (W 0.060668) | - | 🔵 colmat 20.25× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.96016 ± 0.0193521 (W 0.0741806) | 6.69624 ± 0.439742 (W 0.0588162) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.043878 ± 0.000802714 (W 0.000568598) | 0.6225 ± 0.00404041 (W 0.104568) | - | 🔵 colmat 14.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.111147 ± 0.000551005 (W 0.000498551) | 0.209364 ± 0.00141199 (W 0.00203623) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00221 ± 4.72582e-05 (W 1e-05) | 0.00268 ± 1e-05 (W 2.24767e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00177 ± 1.52753e-05 (W 2.1822e-05) | 0.00171 ± 1.1547e-05 (W 3.03315e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00922 ± 0.000125301 (W 2.48455e-05) | 0.019299 ± 6.245e-05 (W 1.85822e-05) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00675 ± 2.70247e-05 (W 4.26521e-05) | 0.00676 ± 1.52753e-05 (W 3.53582e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01683 ± 6.97878e-05 (W 3.73938e-05) | 0.030709 ± 7.81025e-05 (W 0.000252982) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01338 ± 2.13776e-05 (W 8.90971e-05) | 0.017639 ± 2.51064e-05 (W 0.000266457) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029139 ± 0.000150111 (W 0.000217302) | 0.058458 ± 0.000147422 (W 0.000903703) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024379 ± 0.000180093 (W 0.00014406) | 0.031409 ± 0.000302875 (W 0.000548069) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.089597 ± 0.000910165 (W 0.00032737) | 0.273612 ± 0.0628335 (W 0.0353981) | - | 🔵 colmat 3.05× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.106366 ± 0.000309726 (W 0.00106219) | 0.181154 ± 0.00225036 (W 0.00600128) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.32743 ± 0.00135837 (W 0.00160263) | 0.922301 ± 0.0378229 (W 0.05954) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.356379 ± 0.000452106 (W 0.00144335) | 0.790905 ± 0.0975074 (W 0.0324056) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004809 ± 2.66521e-05 (W 3.84708e-05) | 0.0055 ± 2.08167e-05 (W 2.72617e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0066 ± 1.47309e-05 (W 5.34154e-05) | 0.005449 ± 2.13776e-05 (W 3.6169e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01303 ± 1.00167e-05 (W 5.92731e-05) | 0.023999 ± 0.000375411 (W 0.000172567) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0192 ± 0.000112073 (W 7.57648e-05) | 0.018279 ± 0.000142584 (W 0.000142318) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029379 ± 0.000409186 (W 0.00105624) | 0.056189 ± 0.00112623 (W 0.000278069) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037899 ± 7.3328e-05 (W 0.000221572) | 0.039229 ± 0.000216333 (W 0.000216904) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041789 ± 0.000575007 (W 0.000209891) | 0.106576 ± 0.00133628 (W 0.00102771) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062068 ± 0.000325013 (W 0.000188149) | 0.074078 ± 0.00022942 (W 0.000567681) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.147765 ± 0.00146946 (W 0.000618264) | 0.683338 ± 0.00669849 (W 0.00644251) | - | 🔵 colmat 4.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.210903 ± 0.000567656 (W 0.00129092) | 0.366138 ± 0.00586852 (W 0.00366021) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.543683 ± 0.00250863 (W 0.00418024) | 3.91023 ± 0.0927044 (W 0.0747617) | - | 🔵 colmat 7.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.769146 ± 0.00256773 (W 0.00390852) | 2.10772 ± 0.0867117 (W 0.0703742) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0033 ± 6.08276e-05 (W 3.5344e-05) | 0.00364 ± 1.0504e-05 (W 4.35454e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00427 ± 2.08167e-05 (W 7.12825e-05) | 0.00445 ± 2.51661e-05 (W 3.78153e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01164 ± 2.52389e-05 (W 9.20994e-05) | 0.01432 ± 6.75056e-05 (W 0.000218099) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01322 ± 7.508e-05 (W 8.499e-05) | 0.016359 ± 6.1101e-05 (W 0.000161351) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023869 ± 6.65833e-05 (W 0.000286392) | 0.035269 ± 0.000297714 (W 0.000328557) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026779 ± 0.0001253 (W 0.000175006) | 0.038759 ± 0.000440946 (W 0.000426779) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.038499 ± 0.000415484 (W 0.00033354) | 0.064058 ± 0.0003188 (W 0.000842544) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.049109 ± 0.00137588 (W 0.0006656) | 0.070388 ± 0.000435546 (W 0.000560155) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.127406 ± 0.000894204 (W 0.000574587) | 0.29529 ± 0.00426741 (W 0.00877368) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.223083 ± 0.00216546 (W 0.00144956) | 0.31046 ± 0.00108347 (W 0.00455322) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.456006 ± 0.000817666 (W 0.00189043) | 1.21703 ± 0.0579304 (W 0.0354066) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.846903 ± 0.00392206 (W 0.00269356) | 1.30723 ± 0.00898808 (W 0.0316252) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086417 ± 0.000378946 (W 0.000541948) | 0.158115 ± 0.000983819 (W 0.00202696) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094407 ± 0.000430968 (W 0.000657663) | 0.166804 ± 0.000351369 (W 0.00161003) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.12395 ± 0.0028569 (W 0.00154953) | 2.38677 ± 0.00630916 (W 0.00872922) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28351 ± 0.00515593 (W 0.00383293) | 2.53209 ± 0.0224185 (W 0.0097591) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.586201 ± 0.00277549 (W 0.00164355) | 1.09016 ± 0.0223929 (W 0.0611074) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.690089 ± 0.00332584 (W 0.00122384) | 1.29139 ± 0.0135629 (W 0.0503841) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.035199 ± 0.00023516 (W 0.000325192) | 0.062838 ± 0.00013956 (W 0.00269913) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043459 ± 0.000330202 (W 0.000337981) | 0.071737 ± 0.000245398 (W 0.000802795) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 1e-05 (W 8.94427e-06) | 0.00129 ± 5.7735e-06 (W 1.94936e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00176 ± 5.7735e-06 (W 3.19374e-05) | 0.00166 ± 2.51661e-05 (W 2.62336e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00566 ± 0.000741912 (W 1.41421e-05) | 0.00565 ± 5.7735e-06 (W 1.93442e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00668 ± 5.7735e-06 (W 3.72451e-05) | 0.006589 ± 2.85832e-05 (W 3.7486e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01102 ± 6.84617e-05 (W 3.58092e-05) | 0.014499 ± 0.0002745 (W 0.000262839) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.0131 ± 0.000107858 (W 6.39164e-05) | 0.017099 ± 6.84617e-05 (W 0.000326434) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.01983 ± 0.00013502 (W 0.000117564) | 0.025709 ± 0.000159897 (W 0.000251585) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.024179 ± 0.000111355 (W 0.000136877) | 0.030399 ± 0.000470319 (W 0.000223897) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.068138 ± 0.000231157 (W 0.000839477) | 0.143365 ± 0.00190877 (W 0.0057296) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.082607 ± 0.000291902 (W 0.000424663) | 0.155165 ± 0.00144917 (W 0.00888928) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.204684 ± 0.0021235 (W 0.00229347) | 0.450375 ± 0.0266224 (W 0.0461509) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.256972 ± 0.00148628 (W 0.00187013) | 0.498864 ± 0.019992 (W 0.0300368) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004079 ± 1.12694e-05 (W 3.36155e-05) | 0.00417 ± 1.1547e-05 (W 4.4891e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00525 ± 6.05007e-05 (W 3.937e-05) | 0.00487 ± 2e-05 (W 3.78444e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01241 ± 0.000174356 (W 3.52321e-05) | 0.01473 ± 3.56417e-05 (W 0.000103727) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.014409 ± 0.000185023 (W 0.000100411) | 0.017149 ± 3.15753e-05 (W 0.000157205) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025189 ± 0.000290057 (W 0.000117776) | 0.033799 ± 0.000102144 (W 0.00037085) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027769 ± 2.0502e-05 (W 0.000149766) | 0.037129 ± 0.000117304 (W 0.000381113) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.039649 ± 0.000373229 (W 0.000295161) | 0.060878 ± 0.000945024 (W 0.000533273) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044239 ± 0.0001395 (W 0.000261705) | 0.067358 ± 0.000715984 (W 0.000782856) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.121706 ± 0.000299555 (W 0.000456507) | 0.265161 ± 0.00425197 (W 0.00613117) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.221323 ± 0.000818719 (W 0.00122518) | 0.29974 ± 0.00577399 (W 0.00507361) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.436996 ± 0.00367083 (W 0.0025374) | 1.21123 ± 0.0517121 (W 0.0751815) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.836533 ± 0.00194658 (W 0.00319428) | 1.29022 ± 0.0488539 (W 0.0584969) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00693 ± 2.3094e-05 (W 3.80289e-05) | 0.00652 ± 1.0504e-05 (W 4.43982e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00832 ± 5.7735e-07 (W 7.19319e-05) | 0.00628 ± 4.6188e-05 (W 6.05987e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028319 ± 7.93725e-05 (W 0.000514728) | 0.029639 ± 2.51661e-05 (W 0.000116962) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028349 ± 0.000150444 (W 0.000209714) | 0.025529 ± 8.5773e-05 (W 0.000164104) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060318 ± 0.000464432 (W 0.000719329) | 0.071577 ± 0.000132035 (W 0.000840791) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.058588 ± 0.000175214 (W 0.000156461) | 0.062628 ± 0.000440719 (W 0.00150336) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.099427 ± 0.000714633 (W 0.000837944) | 0.195174 ± 0.000929731 (W 0.00122905) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097707 ± 0.000691761 (W 0.000338321) | 0.116497 ± 0.000517104 (W 0.00110847) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.287841 ± 0.00146058 (W 0.00132684) | 1.55602 ± 0.00972101 (W 0.011377) | - | 🔵 colmat 5.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.524473 ± 0.000890618 (W 0.00270848) | 0.552452 ± 0.0175967 (W 0.0131535) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.13202 ± 0.00379538 (W 0.0023544) | 8.44943 ± 0.0464515 (W 0.124215) | - | 🔵 colmat 7.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.12972 ± 0.00261183 (W 0.00536294) | 3.90569 ± 0.0322744 (W 0.0248392) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.263391 ± 0.000814637 (W 0.000968528) | 0.62227 ± 0.00334156 (W 0.00396659) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.300501 ± 0.000125898 (W 0.00122771) | 0.31253 ± 0.00351346 (W 0.00214926) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.90524 ± 0.00292265 (W 0.00691375) | 21.2603 ± 0.126109 (W 0.0391378) | - | 🔵 colmat 5.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.50423 ± 0.0139508 (W 0.0614576) | 8.41608 ± 0.0225361 (W 0.014609) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.58184 ± 0.018568 (W 0.00400763) | 20.9782 ± 4.8539 (W 3.27924) | - | 🔵 colmat 13.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.38095 ± 0.0391183 (W 0.0124213) | 9.91729 ± 2.93525 (W 0.0703513) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.086077 ± 0.000505381 (W 0.000546655) | 0.703958 ± 0.0117118 (W 0.119403) | - | 🔵 colmat 8.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.148286 ± 0.000520577 (W 0.000376669) | 0.248092 ± 0.0256184 (W 0.00726443) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008559 ± 1.12694e-05 (W 3.26083e-05) | 0.00599 ± 1.52753e-05 (W 1.52381e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008149 ± 3.4356e-05 (W 3.53299e-05) | 0.008039 ± 1.00167e-05 (W 5.06981e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046979 ± 9.26661e-05 (W 0.000933155) | 0.046269 ± 0.115608 (W 0.000808477) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n64/b1 [api-inclusive]` | 0.044519 ± 7.93725e-05 (W 0.000125528) | 0.044658 ± 0.000113931 (W 0.000120442) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070628 ± 8.83195e-05 (W 0.000776018) | 0.072048 ± 0.000166233 (W 0.000455398) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068117 ± 0.000149901 (W 0.000140752) | 0.072167 ± 0.000312202 (W 0.000323566) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.121887 ± 0.000464748 (W 0.000787547) | 0.130745 ± 0.000556666 (W 0.00157799) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120976 ± 0.000259679 (W 0.000355801) | 0.128696 ± 0.000369639 (W 0.000472261) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.354819 ± 0.00126503 (W 0.00218316) | 0.6356 ± 0.0926306 (W 0.110681) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.338899 ± 0.000681347 (W 0.00103478) | 0.424857 ± 0.0174954 (W 0.0154078) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.968319 ± 0.00202162 (W 0.00325365) | 1.81979 ± 0.0941124 (W 0.0818905) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.986278 ± 0.00652053 (W 0.00136498) | 2.43444 ± 0.337511 (W 0.0264441) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00762 ± 5.19615e-06 (W 3.30651e-05) | 0.00725 ± 9.95004e-05 (W 4.36715e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00966 ± 5.50757e-06 (W 6.42129e-05) | 0.00732 ± 3.51188e-05 (W 6.28983e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026559 ± 0.000145717 (W 0.000203298) | 0.030789 ± 0.000200333 (W 0.000320203) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.029949 ± 0.000127671 (W 0.000117771) | 0.026249 ± 8.14269e-05 (W 0.000125141) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053208 ± 0.00036074 (W 0.000509072) | 0.069748 ± 0.00047585 (W 0.000756717) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.066898 ± 0.00117145 (W 0.00165956) | 0.061968 ± 0.000308599 (W 0.000265628) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.077627 ± 0.000279446 (W 0.000259781) | 0.154385 ± 0.00180326 (W 0.00124446) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.098967 ± 0.00049085 (W 0.000341188) | 0.115806 ± 0.00156545 (W 0.000902414) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.290351 ± 0.00177128 (W 0.00152196) | 1.18034 ± 0.0154841 (W 0.0160161) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.349509 ± 0.00113421 (W 0.00106945) | 0.523243 ± 0.0121618 (W 0.0151682) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.0377 ± 0.000841457 (W 0.00158084) | 6.93437 ± 0.131898 (W 0.0529175) | - | 🔵 colmat 6.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.37344 ± 0.00192425 (W 0.00297434) | 3.67772 ± 0.0215671 (W 0.0322403) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006 ± 4.16333e-05 (W 4.63379e-05) | 0.005209 ± 1.53948e-05 (W 4.97815e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0071 ± 4.0501e-05 (W 6.07141e-05) | 0.00616 ± 2.51064e-05 (W 5.75691e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02116 ± 0.000175244 (W 0.000161029) | 0.021899 ± 0.000255408 (W 0.00015664) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023579 ± 9.25761e-05 (W 0.000173385) | 0.02452 ± 0.000280054 (W 9.07094e-05) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042819 ± 0.000196266 (W 0.000154668) | 0.049699 ± 0.000497876 (W 0.000340638) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048188 ± 0.00010208 (W 0.00028567) | 0.061128 ± 0.000173877 (W 0.00150227) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.072788 ± 9.97848e-05 (W 0.000434831) | 0.092127 ± 0.000292632 (W 0.000287284) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.080857 ± 0.000131112 (W 0.00057204) | 0.103527 ± 0.000332666 (W 0.000709498) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.263421 ± 0.0013518 (W 0.00163991) | 0.438517 ± 0.0149974 (W 0.0159849) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.454346 ± 0.00134096 (W 0.00189404) | 0.458845 ± 0.0136868 (W 0.0113858) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.00776 ± 0.000185562 (W 0.00321857) | 1.78026 ± 0.00320277 (W 0.0475266) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.81727 ± 0.0025097 (W 0.00372377) | 1.8978 ± 0.0230034 (W 0.0393409) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.216524 ± 0.00322533 (W 0.00105673) | 0.244762 ± 0.00140466 (W 0.00113377) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.234443 ± 0.000462566 (W 0.000884315) | 0.263552 ± 0.00152511 (W 0.0013274) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.4212 ± 0.0110903 (W 0.00418237) | 4.05234 ± 0.00412581 (W 0.00538847) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.71708 ± 0.00483162 (W 0.00731654) | 4.33113 ± 0.00473431 (W 0.0056372) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.45018 ± 0.00280352 (W 0.0034982) | 1.98195 ± 0.0169743 (W 0.0827416) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.72422 ± 0.00250529 (W 0.00556906) | 2.33004 ± 0.043439 (W 0.0806754) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.060818 ± 0.000287855 (W 0.000145327) | 0.098126 ± 0.00105201 (W 0.00261999) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.078008 ± 0.000370433 (W 0.000345801) | 0.114877 ± 5.11892e-05 (W 0.00163649) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00761 ± 1.18462e-05 (W 3.1132e-05) | 0.00761 ± 2e-05 (W 3.57799e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00811 ± 5.7735e-06 (W 3.3003e-05) | 0.00799 ± 3.98372e-05 (W 3.92199e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043329 ± 6.51178e-05 (W 0.000611955) | 0.043078 ± 0.000107503 (W 0.000622521) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044509 ± 2.12211e-05 (W 0.000117104) | 0.044629 ± 9.60746e-05 (W 0.000141384) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064648 ± 0.000216333 (W 0.000916722) | 0.069127 ± 0.000211014 (W 0.000323836) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067678 ± 6.4291e-05 (W 0.00016342) | 0.072378 ± 0.000307799 (W 0.000431918) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112357 ± 0.000310334 (W 0.000257865) | 0.119126 ± 0.000110151 (W 0.000293157) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117206 ± 0.000311866 (W 0.000114237) | 0.124296 ± 0.000366652 (W 0.000187883) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.288791 ± 0.000761201 (W 0.00147232) | 0.360098 ± 0.00332305 (W 0.00531182) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.30998 ± 0.000111505 (W 0.00106222) | 0.379098 ± 0.000564054 (W 0.01408) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.776975 ± 0.00187335 (W 0.00195416) | 0.968239 ± 0.0152764 (W 0.0189889) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.853233 ± 0.00310005 (W 0.00297209) | 1.06657 ± 0.00725805 (W 0.0146737) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00677 ± 2.5632e-05 (W 1.95755e-05) | 0.00592 ± 2.08167e-05 (W 2.68328e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00825 ± 3e-05 (W 3.53582e-05) | 0.00707 ± 5.56776e-05 (W 4.22989e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022409 ± 0.000168613 (W 0.000124114) | 0.02286 ± 0.000101589 (W 0.000154607) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025009 ± 0.000205264 (W 9.06819e-05) | 0.025359 ± 0.000279702 (W 0.000244935) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.043788 ± 0.00020108 (W 8.11499e-05) | 0.049499 ± 0.00017674 (W 0.000194297) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056158 ± 0.000463735 (W 0.00174629) | 0.060798 ± 0.000407226 (W 0.000433797) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.070378 ± 0.000341223 (W 0.000434947) | 0.089747 ± 0.000393997 (W 0.00103028) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.081768 ± 0.000124231 (W 0.000264165) | 0.101027 ± 0.000189297 (W 0.000461747) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.253662 ± 0.000453468 (W 0.00138922) | 0.383578 ± 0.00060302 (W 0.0146179) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.456296 ± 0.00200608 (W 0.00194572) | 0.411957 ± 0.0177772 (W 0.00574298) | - | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.926631 ± 0.000896158 (W 0.00292681) | 1.56132 ± 0.0118002 (W 0.0287254) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.76176 ± 0.0102558 (W 0.00942784) | 1.67923 ± 0.0141156 (W 0.0283761) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `solve/1024x64`, `solve/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `solve/256x4096`, `solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `eab1664171b787e4d261ab3f5bdc619951092dfdd58c785f96aea2e60a0465d5`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/extern/upstream-faer --label evo2-small-openblas-j8581 --reps 5 --aa 3 --prime-ms 250 --threads 8 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T084249Z-evo2-small-openblas-j8581/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2945095.498 kHz, median 2969098.5 kHz; max 51.5 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4159 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (215 sample(s) across 19 cell(s); recorded; run kept).**
</details>

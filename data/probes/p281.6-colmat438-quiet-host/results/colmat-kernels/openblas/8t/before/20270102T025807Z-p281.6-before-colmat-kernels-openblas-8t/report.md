# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T03:04:31.547360Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.03%, worst 43.07% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 29 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.78%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00091 ± 2.64575e-05 (W 4.45444e-05) | 0.002379 ± 0.0001205 (W 0.000115022) | 0.00079 ± 1.52753e-05 (W 2.86356e-05) | 🔵 colmat 2.61× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00176 ± 3.05505e-05 (W 3.84708e-05) | 0.00465 ± 9.23418e-05 (W 0.00012902) | 0.00572 ± 1.52753e-05 (W 2.90551e-05) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00354 ± 6.02771e-05 (W 4.12456e-05) | 0.00944 ± 0.000113725 (W 0.000120333) | 0.01917 ± 6.68356e-05 (W 3.50043e-05) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 5.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007249 ± 4.38216e-05 (W 4.3292e-05) | 0.067548 ± 0.0160627 (W 0.0148225) | 0.01396 ± 0.000320354 (W 0.000386561) | 🔵 colmat 9.32× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02113 ± 9.61787e-05 (W 5.61899e-05) | 0.122606 ± 0.000780833 (W 0.0212022) | 0.035439 ± 0.00033546 (W 0.000421266) | 🔵 colmat 5.80× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051858 ± 0.000231805 (W 9.47117e-05) | 0.153395 ± 0.00283237 (W 0.0278951) | 0.073358 ± 0.000135242 (W 0.000868104) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.160405 ± 0.0010151 (W 0.000514519) | 0.241632 ± 0.00187164 (W 0.00337399) | 0.210013 ± 0.000477473 (W 0.00164514) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.417927 ± 0.00275937 (W 0.00285085) | 0.465546 ± 0.00807955 (W 0.0113035) | 0.494984 ± 0.00182617 (W 0.00176213) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.32992 ± 0.00497129 (W 0.00518601) | 1.33674 ± 0.00593004 (W 0.00698928) | 1.58062 ± 0.00173135 (W 0.0059419) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068418 ± 0.000172434 (W 0.000305908) | 0.187904 ± 0.000536315 (W 0.00155419) | 0.124146 ± 0.00117013 (W 0.00107414) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.137706 ± 0.0155174 (W 0.00112545) | 0.140795 ± 0.000426287 (W 0.000875377) | 0.148115 ± 0.000917159 (W 0.00111896) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.050019 ± 0.000387776 (W 0.000128489) | 0.093477 ± 0.000735482 (W 0.00713328) | 0.080697 ± 0.00108944 (W 0.000179809) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052768 ± 0.000236581 (W 0.000101677) | 0.075798 ± 0.000305669 (W 0.000440488) | 0.085927 ± 0.000215446 (W 0.000887131) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 3.78594e-05 (W 0.000534883) | 0.00228 ± 3.4641e-05 (W 0.000141464) | 0.00078 ± 5.19615e-06 (W 2.70185e-05) | 🔵 colmat 2.40× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00183 ± 3.05505e-05 (W 2.88097e-05) | 0.00482 ± 9.29157e-05 (W 9.71607e-05) | 0.00578 ± 2.88675e-05 (W 3.59054e-05) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00346 ± 4.93288e-05 (W 6.5192e-05) | 0.009459 ± 0.0001395 (W 0.000105761) | 0.01952 ± 4.55741e-05 (W 4.61227e-05) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 5.64× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.008 ± 7.93725e-05 (W 9.03061e-05) | 0.069648 ± 0.000369541 (W 0.0127005) | 0.01369 ± 0.000211266 (W 0.000288964) | 🔵 colmat 8.71× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022599 ± 0.000222419 (W 5.89763e-05) | 0.121206 ± 0.000419325 (W 0.00248379) | 0.035509 ± 0.000260558 (W 0.000466313) | 🔵 colmat 5.36× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051088 ± 0.000200666 (W 0.000129055) | 0.158685 ± 0.00191831 (W 0.0314057) | 0.073648 ± 0.000319719 (W 0.000607888) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.167155 ± 0.00130817 (W 0.000977793) | 0.246202 ± 0.00146602 (W 0.00516378) | 0.209924 ± 0.00135775 (W 0.00139193) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.416057 ± 0.00106226 (W 0.00331731) | 0.470535 ± 0.00245611 (W 0.0112444) | 0.494784 ± 0.00106885 (W 0.00219153) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.33923 ± 0.00282216 (W 0.00638956) | 1.34296 ± 0.00579608 (W 0.00590777) | 1.59184 ± 0.00503152 (W 0.0252787) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052598 ± 0.000157121 (W 0.000153585) | 0.741286 ± 0.0139013 (W 0.0117182) | 0.101897 ± 0.000244199 (W 0.000186971) | 🔵 colmat 14.09× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.140185 ± 0.00565229 (W 0.00106079) | 0.165125 ± 0.00128176 (W 0.00062075) | 0.193223 ± 0.000421165 (W 0.00305681) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052668 ± 0.000340162 (W 0.000130443) | 0.075768 ± 0.000486097 (W 0.00032749) | 0.086148 ± 0.000477839 (W 0.000650245) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050039 ± 0.000499357 (W 0.000248623) | 0.091617 ± 0.000815414 (W 0.00380874) | 0.080557 ± 0.000546105 (W 0.000204204) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00136 ± 2e-05 (W 4.06202e-05) | 0.00324 ± 1.1547e-05 (W 3.81209e-05) | 0.00457 ± 1.57162e-05 (W 2.55773e-05) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00397 ± 4.58258e-05 (W 4.26615e-05) | 0.01045 ± 3.05505e-05 (W 0.00016914) | 0.010939 ± 8.77895e-05 (W 0.000225147) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011049 ± 2.47049e-05 (W 5.15199e-05) | 0.01499 ± 0.000206568 (W 0.000132421) | 0.022799 ± 6.0803e-05 (W 0.000258898) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025119 ± 4e-05 (W 7.7313e-05) | 0.061378 ± 0.00552931 (W 0.00865804) | 0.037339 ± 0.000214516 (W 0.000235733) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078508 ± 0.000345515 (W 6.48251e-05) | 0.114377 ± 0.00173036 (W 0.00107238) | 0.114096 ± 0.00053508 (W 0.00102999) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.187094 ± 0.000787803 (W 0.00101119) | 0.219943 ± 0.00204745 (W 0.00349224) | 0.260191 ± 0.00097243 (W 0.00116551) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.62933 ± 0.00370492 (W 0.00324094) | 0.63056 ± 0.00174173 (W 0.00265712) | 0.809254 ± 0.00289965 (W 0.00196933) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49669 ± 0.000902792 (W 0.00375425) | 1.4964 ± 0.00275471 (W 0.00485265) | 1.89849 ± 0.00151619 (W 0.00422875) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.02046 ± 0.00422597 (W 0.00760215) | 5.02461 ± 0.00294123 (W 0.00651483) | 6.40797 ± 0.00475112 (W 0.00797765) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.217053 ± 0.00230591 (W 0.00106183) | 0.28891 ± 0.00103312 (W 0.00136959) | 0.373809 ± 0.0014227 (W 0.00140487) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.31738 ± 0.00375223 (W 0.00917396) | 0.31924 ± 0.000406735 (W 0.00190201) | 0.551222 ± 0.000480052 (W 0.00169082) | · | 🔵 colmat 1.74× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.188424 ± 0.00102144 (W 0.000958968) | 0.239712 ± 0.0135592 (W 0.0133945) | 0.260981 ± 0.00114317 (W 0.00113839) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196374 ± 0.000969938 (W 0.00145185) | 0.201764 ± 0.000350552 (W 0.00131365) | 0.297291 ± 0.000330238 (W 0.00106859) | · | 🔵 colmat 1.51× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00133 ± 5.63057e-05 (W 3.51739e-05) | 0.00325 ± 2e-05 (W 4.24264e-05) | 0.00458 ± 5.7735e-06 (W 2.44949e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00415 ± 1.1547e-05 (W 4.72356e-05) | 0.010389 ± 4.2194e-05 (W 0.000109906) | 0.01096 ± 0.000120554 (W 0.00017564) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01119 ± 3.9879e-05 (W 3.80959e-05) | 0.015019 ± 0.000134946 (W 9.08752e-05) | 0.022729 ± 6.71342e-05 (W 0.00022124) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024409 ± 0.00013 (W 4.93994e-05) | 0.059638 ± 0.00409083 (W 0.0107745) | 0.037609 ± 0.000155671 (W 0.000218975) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.079358 ± 0.00033669 (W 9.06052e-05) | 0.114557 ± 0.000961239 (W 0.00292643) | 0.114017 ± 8.02081e-05 (W 0.00102863) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.197633 ± 0.00106602 (W 0.00108465) | 0.221753 ± 0.000293087 (W 0.00398712) | 0.261621 ± 0.000253246 (W 0.00147352) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.62807 ± 0.00291774 (W 0.00310601) | 0.629671 ± 0.00169733 (W 0.00302841) | 0.809614 ± 0.00139884 (W 0.00128649) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.4971 ± 0.000451896 (W 0.00336426) | 1.4973 ± 0.00303955 (W 0.00334382) | 1.89825 ± 0.00523673 (W 0.00276787) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.01417 ± 0.00790711 (W 0.00882736) | 5.0333 ± 0.00486472 (W 0.00825479) | 6.41824 ± 0.0080157 (W 0.00467678) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188914 ± 0.000748487 (W 0.0011558) | 1.57871 ± 0.0129025 (W 0.018906) | 0.323569 ± 0.000400995 (W 0.00169812) | 🔵 colmat 8.36× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.276311 ± 0.0225527 (W 0.00240712) | 0.32391 ± 0.000565084 (W 0.00263192) | 0.564212 ± 0.00168968 (W 0.0131532) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 2.04× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.193794 ± 0.000496622 (W 0.00106205) | 0.200233 ± 0.000680759 (W 0.00112146) | 0.29789 ± 0.000903881 (W 0.00144536) | · | 🔵 colmat 1.54× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.188084 ± 0.000791854 (W 0.00105236) | 0.238383 ± 0.0134441 (W 0.0149659) | 0.260992 ± 9.45163e-05 (W 0.00115768) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 3.64692e-05) | 0.00221 ± 4.72582e-05 (W 0.000244438) | 0.00044 ± 1e-05 (W 2.34521e-05) | 🔵 colmat 3.62× faster than `faer` | 🔴 colmat 1.39× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00161 ± 3.60555e-05 (W 0.000652633) | 0.00309 ± 0.000106927 (W 0.000764342) | 0.00288 ± 1.09697e-05 (W 2.51038e-05) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00295 ± 6e-05 (W 5.44977e-05) | 0.00509 ± 0.000124688 (W 0.000183211) | 0.00952 ± 2.64575e-05 (W 2.79339e-05) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00453 ± 8.32666e-05 (W 0.000547357) | 0.045528 ± 0.00073996 (W 0.00922252) | 0.007909 ± 0.000136932 (W 0.000360903) | 🔵 colmat 10.05× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01146 ± 1.95021e-05 (W 4.31312e-05) | 0.160065 ± 0.00259502 (W 0.0393934) | 0.01808 ± 0.000417273 (W 0.000458233) | 🔵 colmat 13.97× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.02516 ± 7.78267e-05 (W 3.81733e-05) | 0.093907 ± 0.003342 (W 0.0688659) | 0.033659 ± 0.000146401 (W 0.00083885) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.079558 ± 0.000283878 (W 8.17086e-05) | 0.274291 ± 0.0259887 (W 0.0560807) | 0.095667 ± 8.73689e-05 (W 0.000438121) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.197033 ± 0.00107527 (W 0.00103455) | 0.390098 ± 0.0108214 (W 0.0565181) | 0.230022 ± 0.000668872 (W 0.00148318) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 0.687848 ± 0.000710845 (W 0.00240653) | 0.805984 ± 0.00191738 (W 0.00367429) | 0.679428 ± 0.00529005 (W 0.00320945) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036219 ± 0.00022053 (W 0.000247686) | 0.179564 ± 0.000185203 (W 0.00132066) | 0.059018 ± 0.00129276 (W 0.00135887) | 🔵 colmat 4.96× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.02652 ± 0.000123977 (W 0.00011638) | 0.060969 ± 0.00157791 (W 0.00268561) | 0.048029 ± 0.000433128 (W 0.00030797) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.024229 ± 2.64575e-05 (W 5.21651e-05) | 0.048149 ± 0.000917104 (W 0.00200257) | 0.036649 ± 0.000365011 (W 0.000614817) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.026949 ± 6.1403e-05 (W 6.82144e-05) | 0.038289 ± 0.000662596 (W 0.000484724) | 0.056269 ± 0.000433048 (W 0.000430267) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 4.50555e-05) | 0.00213 ± 0.000179258 (W 0.000208327) | 0.00045 ± 5.7735e-06 (W 1.87083e-05) | 🔵 colmat 3.49× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00139 ± 2.64575e-05 (W 1.87083e-05) | 0.00316 ± 8.3865e-05 (W 0.000515967) | 0.0029 ± 1.1547e-05 (W 2.41081e-05) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00229 ± 2.08167e-05 (W 4.69042e-05) | 0.00491 ± 6.55769e-05 (W 0.000178015) | 0.009619 ± 5.85947e-05 (W 3.56413e-05) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 4.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.004049 ± 5.11892e-05 (W 0.000388524) | 0.045409 ± 0.000343381 (W 0.00443614) | 0.00837 ± 0.000115902 (W 0.000273995) | 🔵 colmat 11.21× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011459 ± 4.58258e-05 (W 3.5879e-05) | 0.156916 ± 0.0010211 (W 0.0473012) | 0.01847 ± 0.000125301 (W 0.000220892) | 🔵 colmat 13.69× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026659 ± 0.000209643 (W 7.84219e-05) | 0.093017 ± 0.000160104 (W 0.0620961) | 0.034639 ± 0.000289367 (W 0.000840993) | 🔵 colmat 3.49× faster than `faer` (marginal: spread 0.94 of the difference) | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.081407 ± 0.000295258 (W 0.000131447) | 0.288141 ± 0.0057585 (W 0.0557194) | 0.097867 ± 0.001577 (W 0.000761615) | 🔵 colmat 3.54× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.193964 ± 0.000655912 (W 0.000976485) | 0.286211 ± 0.0631908 (W 0.0648679) | 0.233883 ± 0.000531636 (W 0.00244776) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.685748 ± 0.00179581 (W 0.00357896) | 0.806175 ± 0.00436935 (W 0.00651516) | 0.681009 ± 0.00300476 (W 0.00234852) | 🔵 colmat 1.18× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045539 ± 6.97639e-05 (W 5.45646e-05) | 0.388017 ± 0.00829647 (W 0.00663871) | 0.056378 ± 9.53939e-05 (W 0.000104194) | 🔵 colmat 8.52× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.028519 ± 0.000263881 (W 0.000217355) | 0.047379 ± 0.000286497 (W 0.000507696) | 0.083887 ± 0.0014992 (W 0.00183085) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.027169 ± 0.000147309 (W 7.0214e-05) | 0.038589 ± 0.000100167 (W 0.000320187) | 0.058578 ± 0.00172462 (W 0.00115497) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024189 ± 9.64365e-05 (W 4.77619e-05) | 0.048048 ± 0.000465439 (W 0.0013701) | 0.036789 ± 0.000399262 (W 0.000199449) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00121 ± 4.16333e-05 (W 0.000697302) | 0.00299 ± 1e-05 (W 0.000143178) | 0.00223 ± 5.7735e-06 (W 3.50599e-05) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` (marginal: spread 0.68 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00267 ± 3.05505e-05 (W 3.56371e-05) | 0.00776 ± 2.02567e-05 (W 0.000155741) | 0.00531 ± 0.000165227 (W 0.000142763) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0058 ± 6.65833e-05 (W 3.81077e-05) | 0.01464 ± 0.00010504 (W 0.000180854) | 0.011009 ± 2.51064e-05 (W 8.59319e-05) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01256 ± 3.82143e-05 (W 5.10813e-05) | 0.076277 ± 0.00101274 (W 0.00103553) | 0.01758 ± 0.000120403 (W 0.000243892) | 🔵 colmat 6.07× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039559 ± 7.50555e-05 (W 8.62508e-05) | 0.137135 ± 0.00412184 (W 0.0105371) | 0.050968 ± 0.000350029 (W 0.00100293) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.096227 ± 0.000295691 (W 0.000205985) | 0.165365 ± 0.00970429 (W 0.0168963) | 0.113287 ± 0.000384097 (W 0.0008141) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.30784 ± 0.000735636 (W 0.00101098) | 0.377508 ± 0.00270001 (W 0.00654644) | 0.334869 ± 0.00045702 (W 0.000969215) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.763066 ± 0.00166115 (W 0.00227014) | 0.786165 ± 0.00580809 (W 0.00709693) | 0.809334 ± 0.00122868 (W 0.00237621) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.509 ± 0.00434005 (W 0.00739709) | 2.50033 ± 0.00455132 (W 0.00684296) | 2.60819 ± 0.00674735 (W 0.00803175) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101827 ± 0.000226474 (W 0.000180084) | 0.283142 ± 0.000591698 (W 0.00162473) | 0.154335 ± 0.000220568 (W 0.00151635) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.162235 ± 0.0011017 (W 0.00281943) | 0.172505 ± 0.000243476 (W 0.000908285) | 0.256022 ± 0.000941134 (W 0.00151728) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.098117 ± 0.000590169 (W 0.000101341) | 0.141315 ± 0.00278874 (W 0.00432854) | 0.120426 ± 0.000156205 (W 0.000904793) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096607 ± 6.1101e-05 (W 0.000110454) | 0.109636 ± 0.000278473 (W 0.000272043) | 0.128756 ± 0.00131526 (W 0.00157222) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00112 ± 3.25115e-05 (W 0.000716987) | 0.00305 ± 0.000140475 (W 0.000142724) | 0.00224 ± 1e-05 (W 2.40042e-05) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` (marginal: spread 0.64 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00256 ± 5.56776e-05 (W 3.11448e-05) | 0.007639 ± 0.0001138 (W 0.000162552) | 0.00518 ± 4.3589e-05 (W 0.0001055) | 🔵 colmat 2.98× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00604 ± 4.58258e-05 (W 3.82126e-05) | 0.014659 ± 7.59408e-05 (W 0.0001411) | 0.01107 ± 3e-05 (W 6.63875e-05) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01313 ± 5.22526e-05 (W 8.12231e-05) | 0.074187 ± 0.0172426 (W 0.015564) | 0.018069 ± 0.000187609 (W 0.000259325) | 🔵 colmat 5.65× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040128 ± 0.0016696 (W 0.000103277) | 0.127856 ± 0.000735119 (W 0.0104104) | 0.051938 ± 0.000251064 (W 0.00148545) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.092757 ± 0.000425793 (W 0.000130645) | 0.171744 ± 0.00952874 (W 0.0199696) | 0.115126 ± 0.000650723 (W 0.000632615) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31242 ± 0.00441756 (W 0.00094531) | 0.380048 ± 0.000441852 (W 0.00238896) | 0.338269 ± 0.000934821 (W 0.00131037) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.761656 ± 0.000854537 (W 0.00198835) | 0.787915 ± 0.000395095 (W 0.00663237) | 0.862402 ± 0.00276426 (W 0.00258763) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.50578 ± 0.00411223 (W 0.00341676) | 2.50813 ± 0.00898611 (W 0.0057786) | 2.61645 ± 0.00867988 (W 0.00716286) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109286 ± 0.000200749 (W 0.000250442) | 0.793365 ± 0.0108258 (W 0.0139853) | 0.152495 ± 0.000204042 (W 0.000996502) | 🔵 colmat 7.26× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.140626 ± 0.0116273 (W 0.00629028) | 0.168215 ± 0.00172867 (W 0.00116768) | 0.266451 ± 0.000527668 (W 0.0218207) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 1.89× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096157 ± 0.000134536 (W 9.82344e-05) | 0.109697 ± 9.92321e-05 (W 0.000212291) | 0.140465 ± 0.00147312 (W 0.00145978) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097667 ± 0.000142244 (W 0.000111937) | 0.131695 ± 0.00514472 (W 0.0059289) | 0.120326 ± 0.00058 (W 0.000788572) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `8237bb8201f196ad799a0f0598a8930057ef8da7`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `ec1416d50b41316013f26631e8a968b3168640222d4c97c61238dd23517d9e26`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-openblas-8t --job-id 10952 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T025807Z-p281.6-before-colmat-kernels-openblas-8t/`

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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2933435.804 kHz, median 2969099.5 kHz; max 52.25 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1228 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (65 sample(s) across 7 cell(s); recorded; run kept).**
</details>

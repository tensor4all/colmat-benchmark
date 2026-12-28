# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-25T18:40:40.762040Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.13%, worst 319.35% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 96 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.71%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00089 ± 4.6188e-05 (W 0.000653659) | 0.00235 ± 0.000145717 (W 0.000593219) | 0.00079 ± 0 (W 3.08221e-05) | 🔵 colmat 2.64× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00176 ± 4.16333e-05 (W 3.76829e-05) | 0.00467 ± 0.000102144 (W 0.00018323) | 0.00581 ± 6.65833e-05 (W 2.90895e-05) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00354 ± 5.19615e-05 (W 2.94958e-05) | 0.009399 ± 4.7085e-05 (W 8.02951e-05) | 0.019459 ± 0.000134536 (W 5.30773e-05) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 5.50× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00721 ± 2.46374e-05 (W 3.74473e-05) | 0.067998 ± 0.017466 (W 0.0164747) | 0.014159 ± 0.000270075 (W 0.000385265) | 🔵 colmat 9.43× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021099 ± 4.39356e-05 (W 8.01573e-05) | 0.120226 ± 0.00077464 (W 0.0214229) | 0.035429 ± 6.02246e-05 (W 0.000689816) | 🔵 colmat 5.70× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052388 ± 0.000576897 (W 0.000127076) | 0.150505 ± 0.00507653 (W 0.0276551) | 0.073178 ± 0.000304357 (W 0.000962834) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.160585 ± 0.000436616 (W 0.000184313) | 0.244752 ± 0.0020694 (W 0.00550377) | 0.210584 ± 0.00126476 (W 0.000901371) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.417037 ± 0.000639505 (W 0.00355002) | 0.472005 ± 0.00140353 (W 0.00893044) | 0.496654 ± 0.0011524 (W 0.00138889) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.33787 ± 0.00403685 (W 0.00700311) | 1.3474 ± 0.00669612 (W 0.00409906) | 1.58488 ± 0.00273384 (W 0.0193899) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068048 ± 0.000288848 (W 0.000416288) | 0.189043 ± 0.000757124 (W 0.00165043) | 0.129386 ± 0.00118158 (W 0.000885937) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.138626 ± 0.0115028 (W 0.00191277) | 0.141186 ± 0.000344515 (W 0.00131506) | 0.146046 ± 0.00300101 (W 0.00256588) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.050749 ± 0.000645547 (W 0.000172381) | 0.096417 ± 0.00257145 (W 0.00129203) | 0.080057 ± 0.000463069 (W 0.000231692) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052389 ± 0.000244848 (W 6.44926e-05) | 0.075597 ± 0.000159594 (W 0.000419629) | 0.086598 ± 0.00163272 (W 0.000925413) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00091 ± 5.68624e-05 (W 2.68365e-05) | 0.00242 ± 6.80686e-05 (W 0.000675848) | 0.00079 ± 0 (W 2.88097e-05) | 🔵 colmat 2.66× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-openblas` (marginal: spread 0.92 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00183 ± 3.21455e-05 (W 0.000690176) | 0.004749 ± 3.25115e-05 (W 0.000147639) | 0.005769 ± 2.51064e-05 (W 2.70777e-05) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00344 ± 2.08167e-05 (W 3.15626e-05) | 0.00955 ± 0.000104213 (W 0.000616105) | 0.019529 ± 1.57162e-05 (W 3.29272e-05) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 5.68× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007949 ± 7.10422e-05 (W 4.82721e-05) | 0.067458 ± 0.0163423 (W 0.015565) | 0.014079 ± 0.000309705 (W 0.000356135) | 🔵 colmat 8.49× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022509 ± 6.0803e-05 (W 3.90679e-05) | 0.077778 ± 0.0281154 (W 0.0226462) | 0.035559 ± 6.05833e-05 (W 0.000376129) | 🔵 colmat 3.46× faster than `faer` (marginal: spread 0.91 of the difference) | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051348 ± 0.000120554 (W 0.000119379) | 0.145366 ± 0.0272644 (W 0.0323509) | 0.072848 ± 0.000534254 (W 0.000925851) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.167785 ± 0.000340906 (W 0.000765306) | 0.243992 ± 0.00248644 (W 0.00434997) | 0.208773 ± 0.00141607 (W 0.000921303) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.417107 ± 0.00321077 (W 0.00445118) | 0.469216 ± 0.0109864 (W 0.0102401) | 0.496374 ± 0.000831685 (W 0.000887384) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.33756 ± 0.00906659 (W 0.00728134) | 1.34293 ± 0.0024721 (W 0.00558572) | 1.59097 ± 0.0033636 (W 0.022923) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052238 ± 0.000380307 (W 0.000313355) | 0.748733 ± 0.00176972 (W 0.0147175) | 0.101626 ± 0.000210215 (W 0.000897366) | 🔵 colmat 14.33× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.128695 ± 0.00572217 (W 0.00474427) | 0.163965 ± 0.00213333 (W 0.00113363) | 0.218482 ± 0.00105651 (W 0.00233098) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052468 ± 0.00029365 (W 0.000139661) | 0.075547 ± 0.00033721 (W 0.000406714) | 0.086997 ± 0.00056765 (W 0.00128769) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050458 ± 0.00073736 (W 0.000153199) | 0.096177 ± 0.000805419 (W 0.00471468) | 0.079878 ± 0.000308832 (W 0.000245201) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 5.7735e-06 (W 3.64692e-05) | 0.00324 ± 1.52753e-05 (W 2.62336e-05) | 0.00452 ± 5.7735e-06 (W 3.09871e-05) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00399 ± 8.0829e-05 (W 3.955e-05) | 0.01053 ± 5e-05 (W 0.000165076) | 0.010929 ± 0.0001138 (W 0.000159566) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010999 ± 4.52806e-05 (W 5.05599e-05) | 0.01497 ± 0.000109409 (W 0.00012388) | 0.022649 ± 0.00012079 (W 0.000157814) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025029 ± 0.000173205 (W 3.04959e-05) | 0.062418 ± 0.00355086 (W 0.00849758) | 0.037559 ± 5.03322e-05 (W 0.000278299) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077827 ± 0.000292005 (W 0.000116625) | 0.114996 ± 0.00105571 (W 0.00357476) | 0.113746 ± 0.000237978 (W 0.0010645) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.186746 ± 9.59236e-05 (W 0.000724106) | 0.219135 ± 0.00233835 (W 0.0027899) | 0.260262 ± 0.000475396 (W 0.000785665) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.627386 ± 0.00176012 (W 0.00258462) | 0.633116 ± 0.00211842 (W 0.00321226) | 0.808983 ± 0.00165519 (W 0.00160148) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49735 ± 0.000984246 (W 0.00382782) | 1.49523 ± 0.00138055 (W 0.00573969) | 1.8981 ± 0.0026477 (W 0.00327573) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.0213 ± 0.00703418 (W 0.00588031) | 5.02376 ± 0.00775451 (W 0.00889186) | 6.40547 ± 0.00806558 (W 0.00909302) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.217462 ± 0.00452805 (W 0.00132808) | 0.28785 ± 0.00139058 (W 0.00129102) | 0.373348 ± 0.00234506 (W 0.000922718) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.313709 ± 0.000254959 (W 0.02154) | 0.319218 ± 0.0173379 (W 0.00490058) | 0.551071 ± 0.00121324 (W 0.0121734) | · | 🔵 colmat 1.76× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.188834 ± 0.000590043 (W 0.000297875) | 0.240233 ± 0.00925785 (W 0.0135512) | 0.260331 ± 0.00150769 (W 0.000675633) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195953 ± 0.00112802 (W 0.000952586) | 0.202343 ± 0.00109441 (W 0.000901526) | 0.2991 ± 0.00201911 (W 0.0018275) | · | 🔵 colmat 1.53× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00135 ± 2.64575e-05 (W 4.84768e-05) | 0.00325 ± 5.7735e-06 (W 3.03315e-05) | 0.00452 ± 1.1547e-05 (W 3.48741e-05) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 3.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00412 ± 4.3589e-05 (W 1.84445e-05) | 0.01054 ± 8.79223e-05 (W 0.000126824) | 0.01108 ± 0.000100167 (W 0.00013004) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011149 ± 7.72679e-05 (W 6.25164e-05) | 0.0151 ± 0.000151767 (W 0.000177497) | 0.022619 ± 7.50555e-05 (W 0.000118229) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024409 ± 3.60555e-05 (W 6.11089e-05) | 0.066127 ± 9.66454e-05 (W 0.00392971) | 0.037368 ± 0.000187804 (W 0.000157858) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.079649 ± 0.000222893 (W 0.000148826) | 0.114907 ± 0.00121921 (W 0.00270171) | 0.114068 ± 0.000171001 (W 0.000971302) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.197466 ± 0.00100834 (W 0.00104243) | 0.218863 ± 0.00253131 (W 0.0036628) | 0.261064 ± 0.00147101 (W 0.00139015) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.63281 ± 0.00284309 (W 0.00381044) | 0.63002 ± 0.0019553 (W 0.00274871) | 0.807694 ± 0.000242389 (W 0.00135027) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49482 ± 0.00337709 (W 0.00385097) | 1.49783 ± 0.00287177 (W 0.00408281) | 1.89881 ± 0.00265407 (W 0.00578436) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.01926 ± 0.00671995 (W 0.00742378) | 5.02101 ± 0.00545299 (W 0.00909234) | 6.40301 ± 0.00947424 (W 0.0118209) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188304 ± 0.000489234 (W 0.00111124) | 1.58504 ± 0.0062396 (W 0.0270761) | 0.31929 ± 0.000332591 (W 0.00122274) | 🔵 colmat 8.42× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.317609 ± 0.0234816 (W 0.0019358) | 0.32343 ± 0.000992237 (W 0.0109637) | 0.56353 ± 0.000940081 (W 0.0227278) | · | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.194964 ± 0.00589458 (W 0.00106871) | 0.201244 ± 0.000645575 (W 0.00111756) | 0.298861 ± 0.00192245 (W 0.00133155) | · | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.189384 ± 0.000848548 (W 0.00119653) | 0.217942 ± 0.0167104 (W 0.0162374) | 0.259931 ± 0.000567486 (W 0.000969772) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 2.08167e-05 (W 3.70135e-05) | 0.00222 ± 8.90524e-05 (W 0.000260212) | 0.00043 ± 1.1547e-05 (W 2.23607e-05) | 🔵 colmat 3.52× faster than `faer` | 🔴 colmat 1.47× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00157 ± 4.3589e-05 (W 3.04959e-05) | 0.00304 ± 4.07063e-05 (W 0.00011929) | 0.00287 ± 1e-05 (W 2.65932e-05) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00293 ± 0 (W 0.00110104) | 0.005009 ± 0.000140144 (W 0.000106814) | 0.009569 ± 3.23574e-05 (W 3.14213e-05) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00445 ± 5.19615e-05 (W 5.3742e-05) | 0.045898 ± 0.000771544 (W 0.00433809) | 0.008699 ± 0.000407038 (W 0.0002862) | 🔵 colmat 10.31× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01132 ± 2.46374e-05 (W 5.65181e-05) | 0.157306 ± 0.00249115 (W 0.0399769) | 0.01783 ± 0.00020652 (W 0.000322332) | 🔵 colmat 13.90× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025169 ± 5.7735e-06 (W 3.66497e-05) | 0.094517 ± 0.00538226 (W 0.0601001) | 0.034739 ± 0.000177858 (W 0.000856434) | 🔵 colmat 3.76× faster than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.079587 ± 0.000280678 (W 8.87091e-05) | 0.273592 ± 0.00399742 (W 0.0580606) | 0.099297 ± 0.00110761 (W 0.00047266) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.197174 ± 0.00028746 (W 0.000757073) | 0.391098 ± 0.00641007 (W 0.020847) | 0.236992 ± 0.00167467 (W 0.00214291) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 0.684789 ± 0.000234884 (W 0.00316513) | 0.801374 ± 0.00231015 (W 0.00681079) | 0.677189 ± 0.00335064 (W 0.00402828) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036609 ± 0.000140475 (W 0.000134878) | 0.178965 ± 0.000765485 (W 0.000491397) | 0.064578 ± 0.000520032 (W 0.00069261) | 🔵 colmat 4.89× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.026689 ± 0.000575065 (W 0.000146312) | 0.059998 ± 0.000777515 (W 0.00234203) | 0.048249 ± 0.0005084 (W 0.00019941) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.024239 ± 0.00055595 (W 8.11616e-05) | 0.049188 ± 0.0008743 (W 0.00113683) | 0.037179 ± 0.000405907 (W 0.000740551) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02708 ± 0.000296879 (W 8.77736e-05) | 0.038918 ± 0.000424099 (W 0.000323543) | 0.051338 ± 0.000630159 (W 0.000534575) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 3.50714e-05) | 0.00223 ± 9.53939e-05 (W 0.000195259) | 0.00044 ± 1e-05 (W 1.67332e-05) | 🔵 colmat 3.66× faster than `faer` | 🔴 colmat 1.39× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00142 ± 3.51188e-05 (W 0.000232013) | 0.0031 ± 6.02771e-05 (W 0.000159593) | 0.00286 ± 1.1547e-05 (W 3.56371e-05) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00224 ± 1.1547e-05 (W 0.000429628) | 0.00498 ± 5.68624e-05 (W 0.000110455) | 0.009579 ± 3.59212e-05 (W 2.41495e-05) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 4.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00402 ± 1.47309e-05 (W 3.70135e-05) | 0.043509 ± 0.00455507 (W 0.00440144) | 0.00824 ± 0.000104083 (W 0.000355754) | 🔵 colmat 10.82× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01141 ± 1.73205e-05 (W 6.74996e-05) | 0.158365 ± 0.000885569 (W 0.0409201) | 0.017909 ± 0.000147604 (W 0.000266879) | 🔵 colmat 13.88× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026699 ± 0.00015102 (W 0.000181025) | 0.186074 ± 0.0624179 (W 0.0701754) | 0.035169 ± 0.00020108 (W 0.000812976) | 🔵 colmat 6.97× faster than `faer` (marginal: spread 0.78 of the difference) | 🔵 colmat 1.32× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.081658 ± 8.83195e-05 (W 0.000169704) | 0.270841 ± 0.00701514 (W 0.0419407) | 0.097147 ± 0.000440038 (W 0.000747309) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.193184 ± 0.00022745 (W 0.00106785) | 0.391118 ± 0.0583043 (W 0.060925) | 0.233373 ± 0.00248191 (W 0.00240134) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.684228 ± 0.000228124 (W 0.00513366) | 0.803544 ± 0.00152219 (W 0.00417271) | 0.677768 ± 0.00310705 (W 0.00293706) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045329 ± 0.000436986 (W 7.64873e-05) | 0.383208 ± 0.00574807 (W 0.00617293) | 0.055518 ± 0.000145717 (W 0.000158383) | 🔵 colmat 8.45× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.02816 ± 0.000121327 (W 0.000263748) | 0.047298 ± 0.000302259 (W 0.000581834) | 0.061288 ± 0.000535381 (W 0.00104076) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.027789 ± 0.000235018 (W 0.000143003) | 0.038979 ± 0.000572742 (W 0.000443844) | 0.053848 ± 0.00225953 (W 0.000870546) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.025159 ± 0.000511586 (W 5.08753e-05) | 0.048798 ± 0.000783448 (W 0.00126235) | 0.036459 ± 0.000398719 (W 8.84489e-05) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00124 ± 4e-05 (W 0.000647179) | 0.00293 ± 4.50925e-05 (W 0.00011167) | 0.00225 ± 5.7735e-06 (W 2.68328e-05) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` (marginal: spread 0.64 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002679 ± 3.04467e-05 (W 0.000552404) | 0.00768 ± 5.25389e-05 (W 0.00011106) | 0.00524 ± 4.50925e-05 (W 0.000137885) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00586 ± 2.64575e-05 (W 3.6636e-05) | 0.01475 ± 0.000115902 (W 9.36499e-05) | 0.011119 ± 5.97523e-05 (W 0.000107649) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.012529 ± 6.03352e-05 (W 3.25315e-05) | 0.071967 ± 0.015689 (W 0.0147398) | 0.01815 ± 0.000221133 (W 0.000243056) | 🔵 colmat 5.74× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039529 ± 0.000121244 (W 4.50367e-05) | 0.141376 ± 0.00129466 (W 0.00574862) | 0.051918 ± 0.000479826 (W 0.000693736) | 🔵 colmat 3.58× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.096017 ± 0.000220303 (W 0.000197661) | 0.171814 ± 0.00588113 (W 0.0176702) | 0.115916 ± 0.000418848 (W 0.000786092) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.3079 ± 0.00042241 (W 0.000766042) | 0.378568 ± 0.00027074 (W 0.00411069) | 0.33773 ± 0.00103957 (W 0.00170484) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.762655 ± 0.00101006 (W 0.00201223) | 0.787355 ± 0.00341212 (W 0.00604037) | 0.848003 ± 0.00831963 (W 0.00496196) | · | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.50474 ± 0.00259918 (W 0.00435671) | 2.51441 ± 0.00896398 (W 0.00513875) | 2.62582 ± 0.0100921 (W 0.0134483) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101746 ± 0.00108006 (W 0.000186722) | 0.284252 ± 0.000525583 (W 0.00129281) | 0.161395 ± 0.00175586 (W 0.00210259) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.162554 ± 0.000478912 (W 0.00138952) | 0.172085 ± 0.000665507 (W 0.00101655) | 0.253352 ± 0.000191398 (W 0.00129917) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.098037 ± 0.000425793 (W 9.02563e-05) | 0.142735 ± 0.000651255 (W 0.00137821) | 0.120147 ± 0.000520112 (W 0.000965712) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096367 ± 0.000555368 (W 0.000137949) | 0.109627 ± 0.000101425 (W 0.000269342) | 0.139685 ± 0.000151659 (W 0.00129579) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 1e-05 (W 2.28035e-05) | 0.00299 ± 5.19615e-05 (W 0.000190791) | 0.00223 ± 1.73205e-05 (W 2.60768e-05) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00251 ± 1.95021e-05 (W 0.000257041) | 0.007619 ± 2.51064e-05 (W 0.000130251) | 0.00519 ± 0.000196554 (W 0.000208747) | 🔵 colmat 3.04× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00603 ± 1.67432e-05 (W 4.0978e-05) | 0.01461 ± 2.02567e-05 (W 0.000113698) | 0.01109 ± 5.05008e-05 (W 0.000109801) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013179 ± 2.88675e-05 (W 5.80793e-05) | 0.074368 ± 0.00684464 (W 0.0161274) | 0.017979 ± 0.000179723 (W 0.00019772) | 🔵 colmat 5.64× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039879 ± 0.000124231 (W 4.54973e-05) | 0.128536 ± 0.00675063 (W 0.00696673) | 0.051529 ± 0.000203929 (W 0.0011218) | 🔵 colmat 3.22× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093787 ± 0.001385 (W 8.92749e-05) | 0.164214 ± 0.00215766 (W 0.0151198) | 0.115306 ± 0.000631926 (W 0.000762614) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.31176 ± 0.00116068 (W 0.00112956) | 0.377638 ± 0.000365559 (W 0.00391414) | 0.33828 ± 0.000472398 (W 0.00157217) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.762687 ± 0.001919 (W 0.00223184) | 0.786316 ± 0.00243624 (W 0.00435317) | 0.813343 ± 0.00181879 (W 0.00227952) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.5045 ± 0.00446559 (W 0.00669308) | 2.50331 ± 0.000549328 (W 0.0103258) | 2.61078 ± 0.0041759 (W 0.00600912) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109297 ± 0.000372693 (W 0.000348247) | 0.796335 ± 0.00494371 (W 0.0179104) | 0.149935 ± 0.000138564 (W 0.000998376) | 🔵 colmat 7.29× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.140446 ± 0.00417972 (W 0.00223251) | 0.168995 ± 0.00234303 (W 0.00217204) | 0.257972 ± 0.0014618 (W 0.0215511) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096287 ± 0.000488399 (W 7.76093e-05) | 0.109466 ± 7.55667e-05 (W 0.000225992) | 0.132896 ± 0.0010784 (W 0.000904989) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098657 ± 0.000800271 (W 0.00011371) | 0.140195 ± 0.00501079 (W 0.00609719) | 0.120216 ± 0.000472582 (W 0.000751745) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.004429 ± 0.000179519 (W 3.77518e-05) | 0.0052 ± 2.3094e-05 (W 3.42958e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00585 ± 4.95008e-05 (W 7.03648e-05) | 0.00509 ± 0.000125831 (W 0.00013516) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.019809 ± 0.000141892 (W 0.000303235) | 0.024079 ± 0.000330454 (W 0.000167195) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.02038 ± 7.19745e-05 (W 0.000127206) | 0.02025 ± 0.00028053 (W 0.000141319) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.041858 ± 0.000717273 (W 0.000551345) | 0.058498 ± 0.000580086 (W 0.000410877) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.049298 ± 0.000991489 (W 0.00140949) | 0.049688 ± 0.000100201 (W 0.00160997) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.079948 ± 0.001236 (W 0.00113086) | 0.178494 ± 0.000908873 (W 0.00212466) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070117 ± 0.000151527 (W 0.000321035) | 0.092457 ± 0.0006245 (W 0.000779955) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.195534 ± 0.00219984 (W 0.00108784) | 1.50606 ± 0.017579 (W 0.0280681) | - | 🔵 colmat 7.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.423337 ± 0.00401241 (W 0.00316188) | 0.513903 ± 0.0123448 (W 0.0162896) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.684218 ± 0.00139485 (W 0.00874724) | 8.55888 ± 0.0503956 (W 0.0576208) | - | 🔵 colmat 12.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.74025 ± 0.0205281 (W 0.00476731) | 3.92171 ± 0.0191009 (W 0.0352363) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.158835 ± 0.00149369 (W 0.00157127) | 0.6326 ± 0.00587087 (W 0.00549192) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.192464 ± 0.0020756 (W 0.00134663) | 0.28464 ± 0.00486009 (W 0.00232921) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.86643 ± 0.0172931 (W 0.00642976) | 21.9964 ± 0.115717 (W 0.0576926) | - | 🔵 colmat 11.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.00093 ± 0.0215334 (W 0.0222652) | 7.73203 ± 0.0261665 (W 0.036241) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02746 ± 0.0168684 (W 0.00545259) | 20.0415 ± 2.60921 (W 0.0749128) | - | 🔵 colmat 19.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.26015 ± 0.0357604 (W 0.0394252) | 7.47889 ± 0.456476 (W 0.0780462) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.063118 ± 0.000427122 (W 0.000924408) | 0.63262 ± 0.00572301 (W 0.010355) | - | 🔵 colmat 10.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.123386 ± 0.00115812 (W 0.000802564) | 0.244922 ± 0.0122129 (W 0.0054187) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00255 ± 0.000155349 (W 2.13588e-05) | 0.002629 ± 1.12694e-05 (W 1.30384e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00214 ± 2.88675e-05 (W 3.15785e-05) | 0.00227 ± 2.51661e-05 (W 3.65814e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008529 ± 0.000256691 (W 4.37413e-05) | 0.01909 ± 4.95681e-05 (W 4.58181e-05) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00766 ± 0.000238132 (W 6.22993e-05) | 0.01104 ± 6.78994e-05 (W 4.44545e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.019219 ± 7.59408e-05 (W 0.000114295) | 0.032349 ± 0.00020502 (W 0.000369364) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01809 ± 6.22923e-05 (W 0.000106589) | 0.024839 ± 0.000205029 (W 0.000193309) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029699 ± 0.000458465 (W 0.000142232) | 0.063618 ± 0.000478783 (W 0.00100533) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034309 ± 0.000806608 (W 0.000388497) | 0.046209 ± 0.000400658 (W 0.000778401) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.104537 ± 0.000677599 (W 0.00077466) | 0.354699 ± 0.0246898 (W 0.0319534) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.131146 ± 0.000710634 (W 0.000464722) | 0.225063 ± 0.000731186 (W 0.016488) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.520133 ± 0.00358462 (W 0.00242862) | 1.24935 ± 0.0319066 (W 0.0343445) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.478584 ± 0.000748764 (W 0.00216004) | 1.41546 ± 0.049038 (W 0.0214485) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00471 ± 3.05505e-05 (W 4.08656e-05) | 0.00564 ± 5.13842e-05 (W 3.67723e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00687 ± 6.35085e-05 (W 5.67908e-05) | 0.00591 ± 0.000109697 (W 7.09225e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.017699 ± 9.02053e-05 (W 0.000358411) | 0.024839 ± 0.0002474 (W 0.000145201) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02174 ± 5.95007e-05 (W 9.88802e-05) | 0.019949 ± 0.000242715 (W 0.000137417) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034479 ± 0.000216957 (W 0.00063965) | 0.055318 ± 0.000393027 (W 0.000286648) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.050138 ± 0.00115394 (W 0.00157193) | 0.046979 ± 0.000192873 (W 0.00151879) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.052398 ± 0.000311395 (W 0.000406015) | 0.135995 ± 0.00117112 (W 0.00138337) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071048 ± 0.000259288 (W 0.000336458) | 0.090467 ± 0.000476446 (W 0.000972101) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.191494 ± 0.0014564 (W 0.00173637) | 1.13359 ± 0.0216651 (W 0.0227813) | - | 🔵 colmat 5.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.255972 ± 0.00423531 (W 0.0010837) | 0.467545 ± 0.0227524 (W 0.0154866) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.701917 ± 0.0010241 (W 0.00263396) | 6.72018 ± 0.203293 (W 0.075999) | - | 🔵 colmat 9.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.02128 ± 0.0281144 (W 0.00313187) | 3.61743 ± 0.0247242 (W 0.0332256) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00351 ± 4.08697e-05 (W 4.12577e-05) | 0.00394 ± 1.1547e-05 (W 2.72433e-05) | 0.0048 ± 2.08167e-05 (W 8.34458e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00454 ± 1.52753e-05 (W 7.98123e-05) | 0.00486 ± 1.1547e-05 (W 0.000121541) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013709 ± 5.83981e-05 (W 0.000188688) | 0.01635 ± 7.82326e-05 (W 0.000112389) | 0.018379 ± 0.000125819 (W 9.93494e-05) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.015999 ± 9e-05 (W 0.000167437) | 0.01942 ± 0.000250753 (W 0.000171074) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.025179 ± 0.000107858 (W 0.000252052) | 0.036978 ± 0.000135044 (W 0.000189727) | 0.040749 ± 0.0001805 (W 0.000149587) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037519 ± 0.000210317 (W 0.00162368) | 0.048098 ± 0.000118731 (W 0.000489989) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.046659 ± 0.000238761 (W 0.000389338) | 0.070847 ± 0.00013642 (W 0.00178815) | 0.078637 ± 0.00718511 (W 0.000151892) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.054088 ± 0.000829538 (W 0.000386174) | 0.078397 ± 0.000345977 (W 0.000739894) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.164755 ± 0.000289155 (W 0.00138821) | 0.384908 ± 0.017264 (W 0.0156784) | 0.215244 ± 0.000676432 (W 0.00143949) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.359348 ± 0.00239518 (W 0.0016474) | 0.399798 ± 0.0176729 (W 0.018254) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.637998 ± 0.00344425 (W 0.00254742) | 1.81054 ± 0.0228005 (W 0.0379408) | 0.837584 ± 0.00596318 (W 0.00479658) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.43011 ± 0.014432 (W 0.00343913) | 1.83426 ± 0.00536404 (W 0.0211059) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.107157 ± 0.000542445 (W 0.000796913) | 0.212763 ± 0.00107531 (W 0.00112654) | 0.103877 ± 0.000378392 (W 0.0014051) | 🔵 colmat 1.99× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.127156 ± 0.000323161 (W 0.00056971) | 0.233463 ± 0.00171249 (W 0.00214183) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.49859 ± 0.0185588 (W 0.00220816) | 3.3542 ± 0.0212524 (W 0.00797268) | 1.88978 ± 0.0030909 (W 0.0021543) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.75724 ± 0.0173959 (W 0.00377039) | 3.65679 ± 0.0108707 (W 0.00799218) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.862462 ± 0.00206231 (W 0.00800466) | 1.74371 ± 0.0467593 (W 0.115941) | 4.65524 ± 0.00749883 (W 0.00601577) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 5.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.13608 ± 0.00508403 (W 0.00729504) | 1.82815 ± 0.0129476 (W 0.0436366) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.038279 ± 0.000426275 (W 0.000370843) | 0.070798 ± 0.000775908 (W 0.00477323) | 0.255292 ± 0.000738196 (W 0.00145031) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 6.67× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.055239 ± 7.508e-05 (W 0.00021998) | 0.089837 ± 0.00138962 (W 0.00732856) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00164 ± 0.000141774 (W 1.64317e-05) | 0.00182 ± 1.1547e-05 (W 4.47214e-06) | 0.00189 ± 1.52753e-05 (W 4.3359e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00211 ± 5.50757e-05 (W 2.50998e-05) | 0.00223 ± 4e-05 (W 3.39116e-05) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006229 ± 6.12127e-05 (W 2.59654e-05) | 0.00987 ± 5.7735e-05 (W 3.99662e-05) | 0.007719 ± 1.58219e-05 (W 5.96682e-05) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00764 ± 2.47049e-05 (W 6.40016e-05) | 0.010899 ± 6.32218e-05 (W 4.83042e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.014919 ± 0.000322103 (W 9.38099e-05) | 0.0209 ± 0.00130256 (W 9.69603e-05) | 0.017379 ± 9.86577e-05 (W 0.000149263) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017639 ± 9.60052e-05 (W 8.89961e-05) | 0.023859 ± 0.00131234 (W 0.000323492) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025559 ± 8.62168e-05 (W 0.000117983) | 0.036879 ± 0.000109697 (W 0.000231277) | 0.035578 ± 0.000279679 (W 0.000305418) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030259 ± 9.16515e-05 (W 0.00016453) | 0.041629 ± 0.000175594 (W 0.000209619) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.081358 ± 0.000309317 (W 0.00102193) | 0.161725 ± 0.00736389 (W 0.0151895) | 0.126566 ± 0.00107373 (W 0.00109646) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.101906 ± 0.00102293 (W 0.000242706) | 0.181474 ± 0.0171956 (W 0.0150883) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.304971 ± 0.0025995 (W 0.00216441) | 0.554893 ± 0.00934547 (W 0.0279821) | 0.58345 ± 0.00674588 (W 0.00241678) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.366428 ± 0.00505084 (W 0.00123814) | 0.61751 ± 0.0258802 (W 0.0258043) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00416 ± 5.2915e-05 (W 5.3406e-05) | 0.00427 ± 1.1547e-05 (W 4.42289e-05) | 0.00491 ± 5.50757e-05 (W 5.79241e-05) | · | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005509 ± 6.22923e-05 (W 2.87611e-05) | 0.00541 ± 1.52753e-05 (W 7.12039e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.014739 ± 9.12707e-05 (W 0.00012982) | 0.01665 ± 0.000164743 (W 0.000165766) | 0.01778 ± 3.00056e-05 (W 7.15493e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01693 ± 5.82266e-05 (W 9.4442e-05) | 0.01907 ± 0.000110666 (W 0.000504043) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.027189 ± 0.000155671 (W 0.000192536) | 0.034919 ± 0.000152753 (W 0.000111947) | 0.040448 ± 0.00017673 (W 5.24147e-05) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.042159 ± 0.00109868 (W 0.000245325) | 0.045959 ± 0.000128557 (W 0.00172276) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.044749 ± 0.000215948 (W 0.000325469) | 0.064548 ± 0.000156312 (W 0.000421966) | 0.087677 ± 0.00120061 (W 0.000902771) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.054628 ± 0.000311379 (W 0.000286749) | 0.074677 ± 0.000275349 (W 0.000490601) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.161275 ± 0.000869042 (W 0.000687853) | 0.33954 ± 0.0100805 (W 0.0155851) | 0.226133 ± 0.00105571 (W 0.00299645) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.189834 ± 0.000244521 (W 0.000634341) | 0.344729 ± 0.015359 (W 0.0138889) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.597061 ± 0.00590402 (W 0.00389224) | 1.51301 ± 0.0198431 (W 0.0624568) | 0.805305 ± 0.00861565 (W 0.00396541) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 0.728727 ± 0.00317852 (W 0.00336415) | 1.59237 ± 0.0031087 (W 0.0292142) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008589 ± 1.51767e-05 (W 3.18009e-05) | 0.0069 ± 0.000116762 (W 4.9982e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010239 ± 0.000191547 (W 9.15926e-05) | 0.00745 ± 4.93288e-05 (W 6.76993e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.032578 ± 0.000318041 (W 0.000222178) | 0.031239 ± 0.0001 (W 0.000132288) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.036599 ± 0.00031241 (W 0.000228749) | 0.030739 ± 3.78594e-05 (W 0.000128374) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.082148 ± 0.00129884 (W 0.000984529) | 0.079737 ± 0.000296126 (W 0.000795375) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.113537 ± 0.000486436 (W 0.000995532) | 0.078447 ± 0.000205986 (W 0.000778053) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.130246 ± 0.00138568 (W 0.000912226) | 0.360578 ± 0.00154696 (W 0.00313368) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.206944 ± 0.00272002 (W 0.00145603) | 0.171335 ± 0.0031417 (W 0.00185615) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.406206 ± 0.0014446 (W 0.00214212) | 2.72302 ± 0.0184718 (W 0.0327043) | - | 🔵 colmat 6.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.829714 ± 0.000909615 (W 0.00168349) | 1.04418 ± 0.103519 (W 0.0100988) | - | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.45659 ± 0.00741937 (W 0.00464657) | 9.21203 ± 0.0162606 (W 0.122568) | - | 🔵 colmat 6.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.28827 ± 0.0220129 (W 0.0092719) | 4.46295 ± 0.030943 (W 0.0207467) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32039 ± 0.000375011 (W 0.00196142) | 0.872392 ± 0.00414019 (W 0.0113666) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.363419 ± 0.00344158 (W 0.00130216) | 0.453606 ± 0.00351636 (W 0.00269662) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.78765 ± 0.0281775 (W 0.0139166) | 40.4295 ± 0.0916655 (W 0.114322) | - | 🔵 colmat 6.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.99192 ± 0.0331516 (W 0.126725) | 15.9433 ± 0.175607 (W 0.0267158) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.66054 ± 0.0228263 (W 0.00548866) | 22.0664 ± 0.136732 (W 0.145907) | - | 🔵 colmat 8.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.7362 ± 0.0658132 (W 0.0273912) | 9.42954 ± 3.2915 (W 0.206539) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.115507 ± 0.00251772 (W 0.00082641) | 0.697807 ± 0.0250413 (W 0.103123) | - | 🔵 colmat 6.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.185384 ± 0.00410549 (W 0.000947449) | 0.272541 ± 0.394177 (W 0.0133685) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.004259 ± 0.000612599 (W 2.08135e-05) | 0.00854 ± 3.45977e-05 (W 1.12783e-05) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003709 ± 1.12694e-05 (W 3.55696e-05) | 0.00351 ± 5.7735e-06 (W 4.27785e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018359 ± 6.05007e-05 (W 0.000101908) | 0.067288 ± 0.000332315 (W 9.00455e-05) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018629 ± 0.000136163 (W 0.000132493) | 0.02024 ± 9.43416e-05 (W 3.6487e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.043489 ± 0.000491155 (W 0.00025752) | 0.103406 ± 7.9689e-05 (W 0.00106303) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044668 ± 0.000119304 (W 0.000116019) | 0.050849 ± 3.04467e-05 (W 0.000306218) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.073327 ± 0.00296881 (W 0.000191675) | 0.202504 ± 0.0833538 (W 0.0811875) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.084817 ± 0.00031717 (W 0.000241432) | 0.098246 ± 0.000419758 (W 0.00058305) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.234412 ± 0.000474658 (W 0.0010279) | 0.770276 ± 0.0838342 (W 0.0844901) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.278921 ± 0.00477185 (W 0.00115038) | 0.494824 ± 0.00467603 (W 0.0117657) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.760896 ± 0.00774799 (W 0.00271329) | 2.2048 ± 0.102469 (W 0.14819) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.18693 ± 0.00562276 (W 0.0509461) | 1.86927 ± 0.0014524 (W 0.030254) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00866 ± 1.52753e-05 (W 4.93386e-05) | 0.007529 ± 2.52389e-05 (W 5.24423e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011059 ± 4.95681e-05 (W 4.83249e-05) | 0.00834 ± 6.5041e-05 (W 5.86788e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.028889 ± 0.000190351 (W 0.000202855) | 0.032129 ± 0.000116762 (W 0.00011305) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.037709 ± 0.000208087 (W 0.00017425) | 0.032339 ± 8.66025e-05 (W 8.76995e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061918 ± 0.000255016 (W 0.000332791) | 0.079698 ± 0.000491664 (W 0.000712278) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.074157 ± 0.000251019 (W 0.000264438) | 0.080847 ± 0.000573527 (W 0.000628246) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.105867 ± 0.000754951 (W 0.000509001) | 0.246263 ± 0.00149263 (W 0.00115988) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.124796 ± 0.000570117 (W 0.000414946) | 0.162935 ± 0.00169786 (W 0.0010362) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.403447 ± 0.00221997 (W 0.00176687) | 2.14853 ± 0.028917 (W 0.0137851) | - | 🔵 colmat 5.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.479624 ± 0.00142746 (W 0.0020418) | 0.92594 ± 0.116095 (W 0.00940635) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.46351 ± 0.00344448 (W 0.0100671) | 7.87897 ± 0.199851 (W 0.0449741) | - | 🔵 colmat 5.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.25393 ± 0.00686385 (W 0.0215742) | 4.30348 ± 0.0458597 (W 0.0150958) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007589 ± 4.89932e-05 (W 4.74363e-05) | 0.00625 ± 3.40637e-05 (W 2.87263e-05) | 0.00689 ± 0.000138337 (W 7.07121e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00914 ± 7.50555e-05 (W 6.53085e-05) | 0.007549 ± 5.82266e-05 (W 9.4468e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028139 ± 3.05505e-05 (W 0.000264802) | 0.026139 ± 0.000124808 (W 6.75737e-05) | 0.030059 ± 0.000178979 (W 9.73139e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `lu/n64/b1 [api-inclusive]` | 0.032639 ± 0.000121655 (W 0.000133604) | 0.029589 ± 5.7735e-06 (W 8.04002e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.056409 ± 0.000160894 (W 0.00043527) | 0.069218 ± 0.000265016 (W 0.000346345) | 0.077057 ± 0.000286409 (W 0.000111675) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.102707 ± 0.002158 (W 0.00117656) | 0.076577 ± 0.000161298 (W 0.000523854) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.096026 ± 0.00036487 (W 0.000615379) | 0.138355 ± 0.000272746 (W 0.00117283) | 0.122537 ± 0.000393523 (W 0.00117653) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.186624 ± 0.00202067 (W 0.0025143) | 0.148965 ± 0.000205508 (W 0.00110224) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.363188 ± 0.00397496 (W 0.00231438) | 0.696488 ± 0.00440616 (W 0.0107229) | 0.439436 ± 0.00514345 (W 0.00239687) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.766836 ± 0.00606716 (W 0.00258547) | 0.743517 ± 0.000932977 (W 0.0058755) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.38494 ± 0.0174937 (W 0.00396074) | 2.44353 ± 0.0037647 (W 0.0182278) | 1.3762 ± 0.0084829 (W 0.0028032) | 🔵 colmat 1.76× faster than `faer` | · |  |
| `lu/n512/b1 [api-inclusive]` | 3.0066 ± 0.0308537 (W 0.0127384) | 2.62497 ± 0.0072631 (W 0.0144928) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.267522 ± 0.000958504 (W 0.00137203) | 0.348719 ± 0.00244103 (W 0.00252099) | 0.255212 ± 0.00100869 (W 0.000810226) | 🔵 colmat 1.30× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.30733 ± 0.00179754 (W 0.00179443) | 0.386588 ± 0.00135399 (W 0.00425916) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.58051 ± 0.526118 (W 0.00604906) | 6.41414 ± 0.0312872 (W 0.00921916) | 5.99528 ± 0.0968004 (W 0.0115733) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` (marginal: spread 0.67 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.1285 ± 0.0209619 (W 0.00842444) | 7.03966 ± 0.255773 (W 0.0180626) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.45373 ± 0.0281545 (W 0.0176988) | 4.30143 ± 0.121699 (W 0.207585) | 10.6926 ± 0.0157749 (W 0.0132018) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 4.36× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.09876 ± 0.00426796 (W 0.00596674) | 4.81939 ± 0.0984104 (W 0.132184) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.083658 ± 0.000166224 (W 0.000200063) | 0.125155 ± 0.000429395 (W 0.0088688) | 0.335249 ± 0.000663581 (W 0.00177476) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 4.01× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.118296 ± 0.000978587 (W 0.000228053) | 0.158465 ± 0.000625806 (W 0.00939793) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00297 ± 2.08167e-05 (W 2.32852e-05) | 0.00298 ± 2.51661e-05 (W 2.40042e-05) | 0.00322 ± 1.12694e-05 (W 4.07946e-05) | · | 🔵 colmat 1.08× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00373 ± 2.52389e-05 (W 2.77489e-05) | 0.00348 ± 2.64575e-05 (W 5.31977e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015749 ± 7.49689e-05 (W 0.000155664) | 0.018369 ± 9.12707e-05 (W 2.51257e-05) | 0.017609 ± 0.000337017 (W 0.000226162) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018419 ± 0.000182008 (W 7.45808e-05) | 0.01993 ± 6.16468e-05 (W 5.29462e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038918 ± 0.000411801 (W 0.000231133) | 0.045539 ± 0.000104069 (W 0.00098866) | 0.045489 ± 0.00094596 (W 0.000873277) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044529 ± 0.000215778 (W 9.74644e-05) | 0.050069 ± 0.000179528 (W 0.000996662) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067118 ± 0.000108167 (W 0.00023484) | 0.082908 ± 0.000191103 (W 0.000440366) | 0.068417 ± 0.000639852 (W 0.000528797) | 🔵 colmat 1.24× faster than `faer` | · |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.077168 ± 0.000558883 (W 0.000255709) | 0.090567 ± 0.000411311 (W 0.000564385) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.216364 ± 0.00143735 (W 0.00127421) | 0.370518 ± 0.00597583 (W 0.00806316) | 0.234633 ± 0.000796009 (W 0.00141986) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.248442 ± 0.00092847 (W 0.00110656) | 0.400357 ± 0.00407868 (W 0.015332) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.729517 ± 0.00235934 (W 0.00268733) | 1.05553 ± 0.0180059 (W 0.0339406) | 0.930951 ± 0.0199723 (W 0.00356745) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.998658 ± 0.00199652 (W 0.00581895) | 1.16868 ± 0.0062642 (W 0.0118006) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.008269 ± 4.0501e-05 (W 4.22291e-05) | 0.00702 ± 6.4291e-05 (W 5.33592e-05) | 0.007639 ± 5.5109e-05 (W 5.96431e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.08× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00967 ± 5.1316e-05 (W 4.39352e-05) | 0.00822 ± 0.000120968 (W 7.16394e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.028219 ± 0.000292973 (W 0.000150765) | 0.027319 ± 0.000200799 (W 3.89641e-05) | 0.032199 ± 4.3589e-05 (W 8.52643e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `solve/n64/b1 [api-inclusive]` | 0.033319 ± 5.18684e-05 (W 0.000180472) | 0.031289 ± 0.000195977 (W 7.72658e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053668 ± 0.000280429 (W 0.000292147) | 0.069747 ± 0.000686615 (W 0.000662298) | 0.082177 ± 5.50757e-05 (W 0.000254382) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.063998 ± 0.000241109 (W 0.000290517) | 0.078988 ± 8.66622e-05 (W 0.0011675) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.095177 ± 3.78594e-05 (W 0.000463012) | 0.130806 ± 0.000424617 (W 0.00101972) | 0.120926 ± 0.000261024 (W 0.00140004) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.185624 ± 0.00283691 (W 0.00207059) | 0.142836 ± 0.000617179 (W 0.000687985) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.349229 ± 0.00117798 (W 0.00247334) | 0.606331 ± 0.00149136 (W 0.00974741) | 0.422926 ± 0.000155027 (W 0.00155754) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.417407 ± 0.00144001 (W 0.00177648) | 0.649239 ± 0.00336868 (W 0.00692775) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.33139 ± 0.00402821 (W 0.00177588) | 2.26159 ± 0.0204416 (W 0.0252135) | 1.35172 ± 0.0126875 (W 0.00270714) | 🔵 colmat 1.70× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.84214 ± 0.0102358 (W 0.0229405) | 2.47013 ± 0.0121426 (W 0.00583453) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00422 ± 9.50438e-06 (W 3.99149e-05) | 0.00507 ± 3.00056e-05 (W 3.24037e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00541 ± 4.58258e-05 (W 6.72101e-05) | 0.00461 ± 3.21455e-05 (W 6.05079e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01324 ± 5.56776e-05 (W 6.22117e-05) | 0.023489 ± 5.68624e-05 (W 0.000167162) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01739 ± 3.00056e-05 (W 9.78739e-05) | 0.017619 ± 3.4641e-05 (W 0.000158042) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042868 ± 0.000320282 (W 0.00168592) | 0.059218 ± 0.000642547 (W 0.00036176) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036639 ± 4.72582e-05 (W 0.00030282) | 0.040848 ± 0.000278981 (W 0.000363563) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.062688 ± 0.000220303 (W 0.00157525) | 0.113647 ± 0.000451896 (W 0.00137192) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059348 ± 0.000529182 (W 0.000500708) | 0.074788 ± 0.000927955 (W 0.000722242) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.145755 ± 0.000672483 (W 0.00133404) | 0.966089 ± 0.00910844 (W 0.00970563) | - | 🔵 colmat 6.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.279852 ± 0.00201036 (W 0.00144494) | 0.383558 ± 0.00612742 (W 0.00780072) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.531293 ± 0.00507441 (W 0.00270565) | 4.82174 ± 0.140169 (W 0.0942419) | - | 🔵 colmat 9.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.11194 ± 0.0058625 (W 0.0033851) | 1.9728 ± 0.11331 (W 0.0599543) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.124086 ± 0.00104131 (W 0.000338644) | 0.546043 ± 0.00246244 (W 0.00469215) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.159345 ± 0.00118745 (W 0.000559963) | 0.200234 ± 0.00350227 (W 0.00341238) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.45804 ± 0.00567443 (W 0.00504684) | 15.8639 ± 0.156599 (W 0.0247101) | - | 🔵 colmat 10.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.55049 ± 0.0271004 (W 0.0338019) | 4.74126 ± 0.0147092 (W 0.0363028) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.675818 ± 0.00549161 (W 0.00297025) | 12.928 ± 2.69185 (W 2.03225) | - | 🔵 colmat 19.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.94505 ± 0.0509757 (W 0.0537039) | 6.92334 ± 0.207646 (W 0.0574647) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.043438 ± 0.000419794 (W 0.000632001) | 0.62204 ± 0.00523219 (W 0.103046) | - | 🔵 colmat 14.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.108897 ± 0.000649415 (W 0.000231835) | 0.208513 ± 0.0004395 (W 0.00236643) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00233 ± 1.73205e-05 (W 2.16795e-05) | 0.0026 ± 3.05505e-05 (W 1.48324e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00189 ± 1.1547e-05 (W 2.94958e-05) | 0.00172 ± 1.1547e-05 (W 3.1132e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01007 ± 3.05014e-05 (W 2.30043e-05) | 0.018939 ± 0.00010116 (W 2.16864e-05) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00766 ± 2.5697e-05 (W 5.05994e-05) | 0.00671 ± 2.08167e-05 (W 3.50599e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017879 ± 3.50761e-05 (W 5.01528e-05) | 0.030339 ± 0.000125033 (W 0.00375443) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.0145 ± 8.07279e-05 (W 7.44198e-05) | 0.017319 ± 9.66454e-05 (W 0.000316582) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.030749 ± 0.00187944 (W 0.000102811) | 0.058528 ± 0.00106588 (W 0.035319) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.026689 ± 0.000122517 (W 0.000170271) | 0.030829 ± 0.00116723 (W 0.000444275) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.093837 ± 0.000819898 (W 0.000859854) | 0.269672 ± 0.00701097 (W 0.0363586) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.109706 ± 0.00258872 (W 0.00141615) | 0.183085 ± 0.00427056 (W 0.00204629) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.351479 ± 0.00548726 (W 0.00277766) | 0.876312 ± 0.0215394 (W 0.0345113) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.366798 ± 0.00153179 (W 0.00194778) | 0.786984 ± 0.0610287 (W 0.0351694) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00478 ± 7e-05 (W 2.61381e-05) | 0.00554 ± 1.52753e-05 (W 2.76442e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006459 ± 4.59384e-05 (W 3.97643e-05) | 0.00531 ± 8.66025e-05 (W 4.26638e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.013049 ± 7.55667e-05 (W 5.31347e-05) | 0.024399 ± 0.000112694 (W 0.000134549) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018949 ± 0.000101573 (W 8.92093e-05) | 0.01828 ± 0.000277093 (W 0.000290839) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.032879 ± 0.000121244 (W 0.00128383) | 0.057358 ± 0.00122808 (W 0.000383921) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038099 ± 0.000195192 (W 0.000230899) | 0.039518 ± 0.000472801 (W 0.000415405) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047828 ± 0.00036074 (W 0.000756209) | 0.109067 ± 0.00135486 (W 0.00114154) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.061648 ± 7.76745e-05 (W 0.000568357) | 0.073268 ± 0.00209291 (W 0.00048612) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.143206 ± 0.000560357 (W 0.000915445) | 0.687958 ± 0.00973413 (W 0.00879155) | - | 🔵 colmat 4.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.203564 ± 0.0011545 (W 0.00151072) | 0.365298 ± 0.0031105 (W 0.00555841) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.505174 ± 0.000866768 (W 0.00251796) | 4.00572 ± 0.056519 (W 0.0829581) | - | 🔵 colmat 7.93× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.752086 ± 0.00353817 (W 0.00864942) | 1.95731 ± 0.0495521 (W 0.0891302) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00325 ± 1.52753e-05 (W 1.79499e-05) | 0.00367 ± 3.78594e-05 (W 1.92354e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00414 ± 2.02567e-05 (W 5.37513e-05) | 0.004449 ± 1.70392e-05 (W 4.25582e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0115 ± 6.65833e-05 (W 8.71051e-05) | 0.014529 ± 0.000210239 (W 0.000223373) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01326 ± 4.64794e-05 (W 0.000142963) | 0.01665 ± 0.000233425 (W 0.000224005) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023699 ± 0.000211266 (W 0.000239494) | 0.035169 ± 0.000240069 (W 0.000375383) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.027119 ± 0.00026 (W 0.000190348) | 0.038938 ± 0.000347779 (W 0.000407645) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.037518 ± 0.00050036 (W 0.000295539) | 0.062918 ± 0.000767876 (W 0.000511224) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043169 ± 0.00028688 (W 0.000368752) | 0.070228 ± 0.000453163 (W 0.000899054) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.118346 ± 0.0022688 (W 0.00105477) | 0.291591 ± 0.00369102 (W 0.00871817) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.211854 ± 0.00183485 (W 0.00156727) | 0.3164 ± 0.0018679 (W 0.00312273) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.432547 ± 0.000978269 (W 0.00278333) | 1.197 ± 0.0205767 (W 0.0657635) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.824893 ± 0.00502271 (W 0.00283945) | 1.29928 ± 0.068811 (W 0.0725883) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086727 ± 0.000683747 (W 0.00086124) | 0.157715 ± 0.00044238 (W 0.00172401) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094567 ± 0.000846424 (W 0.000766433) | 0.167025 ± 0.000519616 (W 0.000981251) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.1148 ± 0.00344221 (W 0.00275277) | 2.37563 ± 0.0101341 (W 0.00807572) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.26827 ± 0.00296954 (W 0.00299144) | 2.53349 ± 0.00867852 (W 0.00722294) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.572772 ± 0.00117635 (W 0.00140846) | 1.09415 ± 0.010444 (W 0.0466527) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.680948 ± 0.00790322 (W 0.00465795) | 1.24972 ± 0.0191011 (W 0.0310089) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.033039 ± 0.000147309 (W 0.000175556) | 0.063778 ± 0.000543722 (W 0.00151474) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.041609 ± 0.000211346 (W 0.000294726) | 0.071878 ± 0.000834428 (W 0.000916705) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00143 ± 0.000128582 (W 1.67332e-05) | 0.00127 ± 1.52753e-05 (W 1.64317e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.001899 ± 2.28108e-05 (W 3.89769e-05) | 0.00164 ± 5.7735e-06 (W 4.50555e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00656 ± 5.85947e-05 (W 2.8464e-05) | 0.0056 ± 1.67432e-05 (W 1.92354e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00759 ± 2.51661e-05 (W 4.0978e-05) | 0.00653 ± 4e-05 (W 3.81222e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.012179 ± 1.47309e-05 (W 1.81191e-05) | 0.01474 ± 0.000261598 (W 0.000254435) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.0142 ± 2.28108e-05 (W 6.23322e-05) | 0.017079 ± 0.000211803 (W 0.000263997) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.0218 ± 0.000114762 (W 0.000105263) | 0.025489 ± 0.000157513 (W 0.000203875) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.02637 ± 0.000104644 (W 0.000199628) | 0.029799 ± 0.000355293 (W 0.000445246) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.072267 ± 0.00106678 (W 0.000744268) | 0.141356 ± 0.00147174 (W 0.00235374) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.086157 ± 0.00058321 (W 0.000577116) | 0.158035 ± 0.00177907 (W 0.00354619) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.207273 ± 0.0013535 (W 0.00246632) | 0.435125 ± 0.0195092 (W 0.0364704) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.263861 ± 0.000455577 (W 0.000786099) | 0.501744 ± 0.0263035 (W 0.0296466) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00406 ± 1e-05 (W 2.86356e-05) | 0.004 ± 1.52753e-05 (W 2.54951e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00516 ± 5.1316e-05 (W 4.41837e-05) | 0.004939 ± 4.03361e-05 (W 3.76457e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01209 ± 9.9985e-05 (W 9.53483e-05) | 0.014759 ± 5.68624e-05 (W 0.000141737) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01431 ± 2.0502e-05 (W 8.55938e-05) | 0.017139 ± 1.21244e-05 (W 0.000117146) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025089 ± 0.000341955 (W 0.000177286) | 0.034209 ± 0.000396594 (W 0.000345572) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027889 ± 0.000352751 (W 0.000369628) | 0.037369 ± 0.000106927 (W 0.00036145) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040109 ± 0.000231172 (W 0.000673585) | 0.061158 ± 0.000815046 (W 0.000448854) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.043958 ± 0.000270593 (W 0.000375728) | 0.067268 ± 0.000181475 (W 0.0004282) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.112786 ± 0.000642983 (W 0.00053223) | 0.270911 ± 0.00409803 (W 0.00458894) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.135896 ± 0.000346021 (W 0.000341266) | 0.294751 ± 0.00329896 (W 0.00467885) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.411666 ± 0.00127966 (W 0.00422621) | 1.14543 ± 0.0124035 (W 0.0545063) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.476396 ± 0.00184735 (W 0.00179567) | 1.24032 ± 0.00363742 (W 0.041863) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006799 ± 4.30155e-05 (W 6.01515e-05) | 0.00654 ± 4.04145e-05 (W 3.56399e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00821 ± 0.000103923 (W 8.089e-05) | 0.006419 ± 4.14769e-05 (W 5.94071e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.026479 ± 0.000235245 (W 0.000345789) | 0.029769 ± 0.00018735 (W 0.000159465) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.027009 ± 0.000176918 (W 0.0002) | 0.025479 ± 0.000155779 (W 0.000256477) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061918 ± 0.000557704 (W 0.0008089) | 0.072048 ± 0.000101195 (W 0.000813981) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.063598 ± 0.000231805 (W 0.00162443) | 0.062048 ± 6.50641e-05 (W 0.00040445) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104377 ± 0.000605145 (W 0.00132077) | 0.192744 ± 0.00184497 (W 0.00111393) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.090377 ± 0.00017673 (W 0.000245117) | 0.116196 ± 0.000626285 (W 0.000732963) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.281961 ± 0.000922442 (W 0.00225873) | 1.53829 ± 0.00314329 (W 0.0192856) | - | 🔵 colmat 5.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.508504 ± 0.00128255 (W 0.00199918) | 0.541333 ± 0.00199936 (W 0.0174791) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.09933 ± 0.00429018 (W 0.0039821) | 8.52243 ± 0.0172626 (W 0.0555362) | - | 🔵 colmat 7.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.09196 ± 0.00279492 (W 0.00607079) | 3.87915 ± 0.0238659 (W 0.0328067) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.265392 ± 0.00201396 (W 0.00173408) | 0.618671 ± 0.00469906 (W 0.00399279) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.301671 ± 0.00182333 (W 0.00115425) | 0.3145 ± 0.00123597 (W 0.00139661) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.92254 ± 0.00452722 (W 0.00552051) | 21.3128 ± 0.0159942 (W 0.0507369) | - | 🔵 colmat 5.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.42931 ± 0.0209838 (W 0.0378778) | 8.42534 ± 0.0558546 (W 0.0124919) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.61411 ± 0.0090995 (W 0.00503392) | 20.0089 ± 1.26657 (W 3.74119) | - | 🔵 colmat 12.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.37924 ± 0.0320008 (W 0.0282603) | 7.9868 ± 7.79926 (W 0.413121) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.091517 ± 0.000760022 (W 0.00111091) | 0.694228 ± 0.00253509 (W 0.111117) | - | 🔵 colmat 7.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.146826 ± 0.00234603 (W 0.000337324) | 0.255452 ± 0.00427492 (W 0.00470459) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00846 ± 1.47309e-05 (W 3.96131e-05) | 0.00744 ± 2.51661e-05 (W 1.80056e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008109 ± 1.00167e-05 (W 4.98116e-05) | 0.008079 ± 1.51767e-05 (W 6.72852e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046928 ± 5.68624e-05 (W 0.000142854) | 0.058768 ± 0.108354 (W 0.000778537) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n64/b1 [api-inclusive]` | 0.044548 ± 5.55608e-05 (W 9.50647e-05) | 0.044588 ± 8.27063e-05 (W 0.000118035) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070687 ± 4.95681e-05 (W 0.000111347) | 0.086687 ± 0.0132887 (W 0.0821034) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.067258 ± 8.5049e-05 (W 0.000137325) | 0.072508 ± 0.000339755 (W 0.000278866) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.121166 ± 0.000325628 (W 0.0003051) | 0.156376 ± 0.00178499 (W 0.0833334) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120316 ± 0.000400725 (W 0.000386885) | 0.127886 ± 0.000580201 (W 0.000578666) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.342969 ± 0.000793494 (W 0.00129644) | 0.63656 ± 0.0179595 (W 0.0175778) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.337869 ± 0.000845388 (W 0.0009998) | 0.430616 ± 0.0153035 (W 0.0160208) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.976048 ± 0.003145 (W 0.00321154) | 1.84667 ± 0.0113273 (W 0.025663) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.972839 ± 0.000787443 (W 0.00249246) | 1.8902 ± 0.0234443 (W 0.0361097) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007269 ± 1.53948e-05 (W 2.0693e-05) | 0.00725 ± 2.08167e-05 (W 3.6513e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0092 ± 5.50757e-05 (W 6.85653e-05) | 0.00758 ± 4.12351e-05 (W 6.8039e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.024399 ± 2.08167e-05 (W 0.000166386) | 0.030959 ± 1.73205e-05 (W 0.000115195) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.028269 ± 5.1316e-05 (W 0.000145843) | 0.02613 ± 4.0129e-05 (W 0.000176548) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.052739 ± 0.00075389 (W 0.000821908) | 0.070367 ± 0.000366102 (W 0.00015918) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.064698 ± 0.000305014 (W 0.00179927) | 0.061548 ± 0.000525389 (W 0.00162665) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.073407 ± 0.000382357 (W 0.000300162) | 0.155055 ± 0.000740023 (W 0.000989808) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.091657 ± 0.000542248 (W 0.000195666) | 0.115556 ± 0.000610437 (W 0.00133285) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.271301 ± 0.000579888 (W 0.00189792) | 1.174 ± 0.0111141 (W 0.0178992) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.334379 ± 0.000289885 (W 0.00065835) | 0.540802 ± 0.00463899 (W 0.0152412) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.01996 ± 0.00288802 (W 0.00192543) | 6.63839 ± 0.188293 (W 0.0700832) | - | 🔵 colmat 6.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.3503 ± 0.000832499 (W 0.00407829) | 3.69024 ± 0.0186745 (W 0.0541113) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.005819 ± 7.22519e-05 (W 0.000120545) | 0.00519 ± 3.60555e-05 (W 3.54147e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0069 ± 4.72582e-05 (W 7.14857e-05) | 0.00614 ± 3.51188e-05 (W 6.10999e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01953 ± 7.95634e-05 (W 0.000213247) | 0.02138 ± 7.07602e-05 (W 0.000174032) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.022119 ± 7.93725e-05 (W 0.000120226) | 0.024549 ± 3.64737e-05 (W 0.00067471) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.040979 ± 0.00039145 (W 0.000371255) | 0.049268 ± 0.000259648 (W 0.000306645) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.053239 ± 0.000927038 (W 0.00177684) | 0.060698 ± 0.000109697 (W 0.000351041) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.066008 ± 0.000984427 (W 0.00031657) | 0.092128 ± 0.000280215 (W 0.000636355) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099237 ± 0.0146908 (W 0.000403495) | 0.101947 ± 0.000537773 (W 0.000558198) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.245222 ± 0.000774698 (W 0.0014857) | 0.418707 ± 0.0151973 (W 0.0171811) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.436656 ± 0.00265767 (W 0.00190863) | 0.456365 ± 0.0138468 (W 0.0143521) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.980179 ± 0.00264136 (W 0.00312211) | 1.7862 ± 0.036535 (W 0.0349791) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.77488 ± 0.00967819 (W 0.00425628) | 1.84922 ± 0.014687 (W 0.030071) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.217263 ± 0.00136552 (W 0.000771213) | 0.238623 ± 0.00171885 (W 0.00145913) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.233853 ± 0.000564039 (W 0.00123204) | 0.259752 ± 0.00219599 (W 0.00146694) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.44942 ± 0.0186865 (W 0.00627545) | 4.05149 ± 0.0117689 (W 0.00592471) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.72612 ± 0.00432755 (W 0.0057683) | 4.31947 ± 0.00852905 (W 0.00558115) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.47033 ± 0.00307945 (W 0.00568093) | 1.97415 ± 0.0257594 (W 0.0697883) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.76618 ± 0.00134097 (W 0.0108363) | 2.27066 ± 0.0372568 (W 0.0650642) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.059699 ± 0.00064068 (W 0.000253929) | 0.096567 ± 0.000416213 (W 0.00172555) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.077187 ± 0.000126176 (W 0.000307119) | 0.114287 ± 0.000962705 (W 0.00812674) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 1.1547e-05 (W 3.01032e-05) | 0.00758 ± 2e-05 (W 3.14038e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00808 ± 1.95021e-05 (W 0.000111626) | 0.00798 ± 3.05505e-05 (W 3.71524e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043308 ± 4.09512e-05 (W 0.000118538) | 0.043369 ± 9.55353e-05 (W 0.000139933) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044508 ± 0.000160376 (W 6.83762e-05) | 0.044408 ± 7.26659e-05 (W 0.000137438) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064348 ± 0.000350286 (W 0.000131985) | 0.068578 ± 0.000400521 (W 0.000203667) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066968 ± 7e-05 (W 0.00014375) | 0.072058 ± 0.000147886 (W 0.000313056) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111936 ± 0.000287229 (W 0.000213378) | 0.119106 ± 0.000420726 (W 0.000326221) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116746 ± 0.000525411 (W 0.000240903) | 0.124086 ± 0.000170392 (W 0.000382099) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.286831 ± 0.000359695 (W 0.00103509) | 0.358578 ± 0.0137084 (W 0.015149) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.30575 ± 0.000880076 (W 0.00129974) | 0.379658 ± 0.000225389 (W 0.0130338) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.781306 ± 0.00386569 (W 0.00149715) | 0.97007 ± 0.0199293 (W 0.0177691) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.843934 ± 0.000990172 (W 0.00328898) | 1.05739 ± 0.0109282 (W 0.0259036) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00638 ± 6.65833e-05 (W 2.45194e-05) | 0.00587 ± 2.51661e-05 (W 3.65267e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00787 ± 6.69104e-05 (W 3.30938e-05) | 0.00701 ± 1.52753e-05 (W 3.24684e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02124 ± 6.03352e-05 (W 8.93767e-05) | 0.022469 ± 5.56776e-05 (W 0.000152149) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.023379 ± 5.68624e-05 (W 9.01288e-05) | 0.025179 ± 0.000156312 (W 0.000684806) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.041089 ± 0.000374032 (W 0.000153682) | 0.048999 ± 6.02771e-05 (W 0.000186186) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.054908 ± 0.000432782 (W 0.000324204) | 0.060189 ± 0.000486231 (W 0.00151282) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.064287 ± 0.000639836 (W 0.000293973) | 0.089427 ± 0.000162973 (W 0.000641849) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.074237 ± 0.00102963 (W 0.000278207) | 0.099627 ± 0.000518106 (W 0.00071276) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.234722 ± 0.000574201 (W 0.00109129) | 0.382609 ± 0.00070233 (W 0.00245132) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.265051 ± 0.00118251 (W 0.000855133) | 0.414707 ± 0.0150119 (W 0.0144055) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.905192 ± 0.00147443 (W 0.00199449) | 1.5813 ± 0.0262531 (W 0.0308698) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.05105 ± 0.00565636 (W 0.0020023) | 1.67087 ± 0.0136312 (W 0.0437579) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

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
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `63b8564dde98e45821255bca529342826e61660f1893123723c555246d15fe4b`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-small-openblas-t8-all`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261225T182133Z-p276.2-small-openblas-t8-all/`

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
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2861362.744 kHz, median 2967786.5 kHz; max 51.625 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4162 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (590 sample(s) across 18 cell(s); recorded; run kept).**
</details>

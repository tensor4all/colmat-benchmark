# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-29T18:55:42.260772Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.99%, worst 242.59% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 78 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.67%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00125 ± 2.08167e-05 (W 3.42053e-05) | 0.00244 ± 6.4291e-05 (W 0.000110196) | 0.00077 ± 1.1547e-05 (W 3.04959e-05) | 🔵 colmat 1.95× faster than `faer` | 🔴 colmat 1.62× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0027 ± 2e-05 (W 4.74573e-05) | 0.00458 ± 0.000151327 (W 0.000164858) | 0.00578 ± 2.46374e-05 (W 2.1822e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003879 ± 4.12351e-05 (W 3.20656e-05) | 0.00945 ± 6.245e-05 (W 0.000127256) | 0.019429 ± 6.1403e-05 (W 6.28912e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 5.01× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00775 ± 2.82902e-05 (W 4.18844e-05) | 0.045449 ± 0.0147719 (W 0.0149522) | 0.013689 ± 0.000261152 (W 0.000224776) | 🔵 colmat 5.86× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02158 ± 5.55608e-05 (W 3.57533e-05) | 0.122056 ± 0.000612127 (W 0.00443869) | 0.035429 ± 0.000272213 (W 0.000381091) | 🔵 colmat 5.66× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052448 ± 0.00040464 (W 0.000125041) | 0.135915 ± 0.0255936 (W 0.0307223) | 0.072828 ± 0.000568135 (W 0.00109424) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.162165 ± 0.000518845 (W 0.000131605) | 0.237173 ± 0.00247746 (W 0.0048431) | 0.210273 ± 0.000516172 (W 0.00103142) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.416927 ± 0.00315029 (W 0.00276226) | 0.475555 ± 0.00359664 (W 0.0112282) | 0.494225 ± 0.00238516 (W 0.000899092) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.34839 ± 0.0030126 (W 0.00583599) | 1.34366 ± 0.00294082 (W 0.00226012) | 1.59207 ± 0.00648066 (W 0.0253066) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.069008 ± 0.000329242 (W 0.00030578) | 0.188354 ± 0.000337901 (W 0.00119991) | 0.129626 ± 0.00247437 (W 0.0014157) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.158635 ± 0.0119195 (W 0.00101601) | 0.147655 ± 0.0117398 (W 0.00116811) | 0.141346 ± 0.00293618 (W 0.00107588) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.051459 ± 0.0001138 (W 0.000264938) | 0.096357 ± 0.00241247 (W 0.00380846) | 0.080278 ± 0.000650528 (W 0.000346324) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053528 ± 0.000530031 (W 0.000116736) | 0.075288 ± 8.18535e-05 (W 0.000500045) | 0.086937 ± 0.000321455 (W 0.000794677) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00129 ± 1.0504e-05 (W 1.87083e-05) | 0.00235 ± 6.65833e-05 (W 0.000189919) | 0.00079 ± 1.1547e-05 (W 2.38747e-05) | 🔵 colmat 1.82× faster than `faer` | 🔴 colmat 1.63× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00289 ± 1.73205e-05 (W 9.78775e-05) | 0.00476 ± 8.84892e-05 (W 0.000124833) | 0.0058 ± 1.48436e-05 (W 2.76622e-05) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003799 ± 4.51331e-05 (W 3.44267e-05) | 0.009569 ± 0.000172541 (W 0.000284099) | 0.019329 ± 0.000155232 (W 5.84748e-05) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 5.09× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00843 ± 3.05505e-05 (W 7.65781e-05) | 0.069468 ± 0.000885513 (W 0.0156382) | 0.01374 ± 5.23482e-05 (W 0.000343587) | 🔵 colmat 8.24× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022909 ± 9.07377e-05 (W 0.000112121) | 0.121107 ± 0.027029 (W 0.0222178) | 0.036019 ± 0.000281484 (W 0.000451852) | 🔵 colmat 5.29× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051659 ± 0.000168662 (W 9.08146e-05) | 0.137135 ± 0.0253016 (W 0.0287216) | 0.073828 ± 0.000994973 (W 0.00127413) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.167425 ± 0.00041065 (W 0.000921714) | 0.242102 ± 0.00174745 (W 0.00183342) | 0.210594 ± 0.00045101 (W 0.00143556) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.416397 ± 0.00342536 (W 0.00327585) | 0.468285 ± 0.00778019 (W 0.0129856) | 0.495334 ± 0.00175175 (W 0.0022954) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.34462 ± 0.000701593 (W 0.00340366) | 1.34367 ± 0.00423463 (W 0.00507081) | 1.58084 ± 0.00154002 (W 0.0124347) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052788 ± 0.000240069 (W 0.000308173) | 0.749317 ± 0.00531844 (W 0.0126422) | 0.101657 ± 0.000194251 (W 0.000109837) | 🔵 colmat 14.19× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.140436 ± 0.0126389 (W 0.00114055) | 0.165335 ± 0.00161521 (W 0.00136019) | 0.217993 ± 0.00421177 (W 0.00097188) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.92 of the difference) | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053368 ± 0.000346541 (W 0.000124765) | 0.075417 ± 0.00219177 (W 0.000817204) | 0.086478 ± 0.000683308 (W 0.00056302) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051258 ± 0.00026674 (W 0.000247518) | 0.090627 ± 0.00311043 (W 0.00496851) | 0.080408 ± 0.000415773 (W 0.000264953) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00187 ± 2.64575e-05 (W 3.91152e-05) | 0.00325 ± 5.19615e-06 (W 2.8376e-05) | 0.00453 ± 1.52753e-05 (W 1.68285e-05) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004259 ± 3.61985e-05 (W 3.37224e-05) | 0.01043 ± 3.76431e-05 (W 8.90461e-05) | 0.01099 ± 4.64794e-05 (W 0.000108449) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011509 ± 1.12694e-05 (W 4.97323e-05) | 0.015039 ± 2.52389e-05 (W 0.00012857) | 0.022739 ± 4.96689e-05 (W 0.000143681) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025859 ± 7.50555e-05 (W 3.89872e-05) | 0.068058 ± 0.00570924 (W 0.0060738) | 0.037318 ± 0.000162287 (W 0.000185068) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078978 ± 0.000107751 (W 0.000167127) | 0.115996 ± 0.00221251 (W 0.00275232) | 0.113816 ± 0.00011415 (W 0.00124566) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.188194 ± 0.00045299 (W 0.00109586) | 0.221823 ± 0.000541101 (W 0.00474496) | 0.260612 ± 0.0010289 (W 0.00108999) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.63008 ± 0.00191377 (W 0.00173869) | 0.63147 ± 0.00183424 (W 0.0026895) | 0.810105 ± 0.00199326 (W 0.00224815) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49778 ± 0.00263255 (W 0.00516486) | 1.49988 ± 0.00193505 (W 0.00447283) | 1.89435 ± 0.00468061 (W 0.00227474) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.03118 ± 0.0110961 (W 0.00925084) | 5.02172 ± 0.00412625 (W 0.00936707) | 6.41146 ± 0.00636365 (W 0.0165539) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.218373 ± 0.00269324 (W 0.000905081) | 0.289031 ± 0.000890958 (W 0.00166913) | 0.370879 ± 0.00242002 (W 0.00198454) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.31393 ± 0.000400725 (W 0.00188528) | 0.31994 ± 0.0192003 (W 0.00153775) | 0.551143 ± 0.000915697 (W 0.00250298) | · | 🔵 colmat 1.76× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.191224 ± 0.000901628 (W 0.00133454) | 0.229893 ± 0.0134068 (W 0.0137716) | 0.260281 ± 0.00130613 (W 0.00115924) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196383 ± 0.00098077 (W 0.000838648) | 0.203553 ± 0.00154005 (W 0.0011476) | 0.298451 ± 0.00154782 (W 0.000836475) | · | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00179 ± 3.21455e-05 (W 0.000631654) | 0.00326 ± 0 (W 3.86937e-05) | 0.00453 ± 5.7735e-06 (W 2.50998e-05) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00453 ± 2.08167e-05 (W 3.50714e-05) | 0.01053 ± 6.65833e-05 (W 0.00015807) | 0.01103 ± 5.7735e-06 (W 0.000267188) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011509 ± 6.40859e-05 (W 3.84226e-05) | 0.01506 ± 2.3388e-05 (W 8.86809e-05) | 0.022679 ± 9.20887e-05 (W 0.000158516) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024939 ± 9.16515e-05 (W 6.73224e-05) | 0.065938 ± 0.00522509 (W 0.0079645) | 0.037349 ± 8.56174e-05 (W 0.000348164) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.080167 ± 0.00053099 (W 0.000126777) | 0.116356 ± 0.00194928 (W 0.00103308) | 0.113786 ± 0.000563631 (W 0.0011326) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.198514 ± 0.000198578 (W 0.00128042) | 0.214213 ± 0.00365111 (W 0.0034071) | 0.260582 ± 0.000442651 (W 0.00125119) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.63005 ± 0.00172162 (W 0.00271591) | 0.63017 ± 0.00265712 (W 0.003985) | 0.809425 ± 0.000650031 (W 0.00208728) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49934 ± 0.00211704 (W 0.00358282) | 1.49846 ± 0.0013622 (W 0.00361905) | 1.89572 ± 0.00542689 (W 0.00326328) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.03018 ± 0.00448929 (W 0.014083) | 5.02089 ± 0.0112585 (W 0.0060138) | 6.40838 ± 0.019499 (W 0.0117747) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.189194 ± 0.000708896 (W 0.00130873) | 1.59076 ± 0.0239241 (W 0.0292963) | 0.32182 ± 0.00197181 (W 0.00102372) | 🔵 colmat 8.41× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.278001 ± 0.0228976 (W 0.0105358) | 0.32479 ± 0.000548361 (W 0.00155527) | 0.563473 ± 0.00281457 (W 0.0197924) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 2.03× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.194774 ± 0.00104231 (W 0.00105938) | 0.201473 ± 0.00177558 (W 0.000931671) | 0.299771 ± 0.00098862 (W 0.00147767) | · | 🔵 colmat 1.54× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.190595 ± 0.000461411 (W 0.000848286) | 0.227333 ± 0.0120888 (W 0.0160943) | 0.260822 ± 0.00125012 (W 0.00101433) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1e-05 (W 2.48998e-05) | 0.00247 ± 8.88819e-05 (W 0.000453704) | 0.00045 ± 1.1547e-05 (W 1.78885e-05) | 🔵 colmat 3.86× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00195 ± 2.08167e-05 (W 2.28035e-05) | 0.00308 ± 0.0001595 (W 0.000208038) | 0.00288 ± 1.52753e-05 (W 2.34521e-05) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00415 ± 7.75263e-05 (W 5.72294e-05) | 0.004999 ± 7.508e-05 (W 0.000199362) | 0.00959 ± 1.73205e-05 (W 3.10677e-05) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00477 ± 8.544e-05 (W 5.01318e-05) | 0.045709 ± 5e-05 (W 0.00194059) | 0.00814 ± 0.00019975 (W 0.000297567) | 🔵 colmat 9.58× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01176 ± 2.3388e-05 (W 5.01129e-05) | 0.158235 ± 0.00339435 (W 0.0387065) | 0.0179 ± 4.6188e-05 (W 0.000259866) | 🔵 colmat 13.46× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026179 ± 0.000123005 (W 5.91608e-05) | 0.093167 ± 0.0237682 (W 0.0540027) | 0.034909 ± 0.000111355 (W 0.000819683) | 🔵 colmat 3.56× faster than `faer` (marginal: spread 0.81 of the difference) | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080318 ± 0.000128376 (W 0.00010503) | 0.272951 ± 0.0111733 (W 0.065941) | 0.097086 ± 0.000273332 (W 0.000365418) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.198154 ± 0.000749847 (W 0.00109048) | 0.377828 ± 0.0615811 (W 0.0553088) | 0.235543 ± 0.00158067 (W 0.00174618) | 🔵 colmat 1.91× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 1.19× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.687009 ± 0.000692411 (W 0.00502941) | 0.800654 ± 0.00381466 (W 0.00643113) | 0.675949 ± 0.000439659 (W 0.00245706) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036949 ± 0.000232594 (W 0.000253689) | 0.179694 ± 0.00115776 (W 0.00162114) | 0.064008 ± 0.000270617 (W 0.000735031) | 🔵 colmat 4.86× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.0264 ± 0.000144431 (W 8.8713e-05) | 0.057729 ± 0.00112702 (W 0.00160545) | 0.047668 ± 7.6922e-05 (W 0.000353866) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.02527 ± 0.000115326 (W 7.69038e-05) | 0.048858 ± 0.00203182 (W 0.00272373) | 0.036529 ± 0.000340955 (W 0.000132216) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.028299 ± 0.000369793 (W 0.000134611) | 0.038099 ± 0.00145084 (W 0.000266177) | 0.050998 ± 0.000449845 (W 0.000548408) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 0 (W 2.86356e-05) | 0.00227 ± 0.000179536 (W 0.000259365) | 0.00046 ± 5.7735e-06 (W 1.87083e-05) | 🔵 colmat 3.55× faster than `faer` | 🔴 colmat 1.39× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00197 ± 3.51188e-05 (W 3.42053e-05) | 0.00313 ± 5.97523e-05 (W 9.66809e-05) | 0.002889 ± 1.12694e-05 (W 2.23607e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00295 ± 4.93288e-05 (W 0.000448408) | 0.0051 ± 7.37111e-05 (W 0.000104356) | 0.0096 ± 5.7735e-06 (W 3.25776e-05) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00443 ± 1.1547e-05 (W 4.84479e-05) | 0.038499 ± 0.00405149 (W 0.00872708) | 0.00826 ± 0.000242693 (W 0.000247259) | 🔵 colmat 8.69× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01188 ± 5.17397e-05 (W 3.82662e-05) | 0.159125 ± 0.00121245 (W 0.00319133) | 0.017649 ± 0.000200176 (W 0.000504257) | 🔵 colmat 13.39× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027189 ± 0.000134288 (W 8.13714e-05) | 0.117106 ± 0.0440009 (W 0.0607714) | 0.035189 ± 0.000466623 (W 0.000410541) | 🔵 colmat 4.31× faster than `faer` (marginal: spread 0.97 of the difference) | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.081877 ± 5.97523e-05 (W 0.000129882) | 0.273561 ± 0.00589084 (W 0.0452122) | 0.097936 ± 0.00114159 (W 0.000267451) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.195014 ± 0.00082276 (W 0.000903587) | 0.398578 ± 0.015181 (W 0.0552867) | 0.233793 ± 0.000938291 (W 0.00146273) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.685929 ± 0.0030557 (W 0.00441106) | 0.802904 ± 0.00359902 (W 0.00440359) | 0.677279 ± 0.0036359 (W 0.0023001) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045898 ± 3.5171e-05 (W 6.71215e-05) | 0.389298 ± 0.00236821 (W 0.00515137) | 0.055818 ± 0.000302875 (W 0.000170189) | 🔵 colmat 8.48× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.030589 ± 0.000470354 (W 0.000221878) | 0.048079 ± 0.000779814 (W 0.000721846) | 0.060008 ± 0.000344645 (W 0.00150364) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.028439 ± 0.000594054 (W 0.000111898) | 0.038539 ± 0.000861646 (W 0.000310113) | 0.051619 ± 0.000782175 (W 0.000575051) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02528 ± 0.000165258 (W 7.544e-05) | 0.049628 ± 0.000605508 (W 0.00116101) | 0.037279 ± 0.000646034 (W 0.000739048) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00186 ± 4.3589e-05 (W 2.19089e-05) | 0.00311 ± 7.81025e-05 (W 0.000125945) | 0.00227 ± 0 (W 1.34164e-05) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004449 ± 3.06649e-05 (W 3.77518e-05) | 0.00767 ± 0.000112385 (W 0.00012341) | 0.00526 ± 8.62168e-05 (W 0.000174213) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00609 ± 3e-05 (W 3.08253e-05) | 0.014649 ± 9.05373e-05 (W 0.000146469) | 0.01102 ± 8.13654e-05 (W 0.000156244) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013099 ± 4.51331e-05 (W 5.07967e-05) | 0.076018 ± 0.00171001 (W 0.0147814) | 0.01811 ± 0.000314696 (W 0.000391625) | 🔵 colmat 5.80× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040149 ± 7.75263e-05 (W 3.14213e-05) | 0.139625 ± 0.00972245 (W 0.0094808) | 0.051449 ± 0.000220001 (W 0.00106387) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.096767 ± 0.00015885 (W 0.000110318) | 0.159085 ± 0.0210889 (W 0.0251773) | 0.116496 ± 0.000198578 (W 0.000585357) | 🔵 colmat 1.64× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.308891 ± 0.000460876 (W 0.00109185) | 0.378388 ± 0.00104762 (W 0.00410268) | 0.337889 ± 0.000907208 (W 0.00112104) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.762137 ± 0.00140821 (W 0.00335086) | 0.783486 ± 0.000554374 (W 0.00600147) | 0.851274 ± 0.00933554 (W 0.0018185) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.51154 ± 0.00606672 (W 0.00754915) | 2.5018 ± 0.00533817 (W 0.00599225) | 2.61605 ± 0.0120524 (W 0.00948598) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102147 ± 5.83981e-05 (W 8.83697e-05) | 0.284951 ± 0.000514814 (W 0.00138654) | 0.159585 ± 0.00180685 (W 0.00121254) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.162575 ± 0.000954219 (W 0.00287306) | 0.172245 ± 0.000431424 (W 0.000839337) | 0.253242 ± 0.000207846 (W 0.0347841) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.099757 ± 0.00101297 (W 0.000127083) | 0.143176 ± 0.00158595 (W 0.00213863) | 0.120766 ± 0.000406325 (W 0.000194559) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.095977 ± 0.000339755 (W 0.000117558) | 0.109557 ± 0.000160365 (W 0.000139682) | 0.141365 ± 0.000410208 (W 0.00120843) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00155 ± 2.88675e-05 (W 3.20936e-05) | 0.00308 ± 7.37111e-05 (W 9.81326e-05) | 0.00227 ± 9.50438e-06 (W 1.6947e-05) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00336 ± 6.65833e-05 (W 3.03315e-05) | 0.00779 ± 8.10987e-05 (W 0.000184735) | 0.00528 ± 0.00010583 (W 0.000114181) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00635 ± 3e-05 (W 2.80036e-05) | 0.01467 ± 5.61278e-05 (W 0.000161775) | 0.01107 ± 0.00011547 (W 8.61063e-05) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013729 ± 2.0502e-05 (W 5.57162e-05) | 0.075168 ± 0.015924 (W 0.0154924) | 0.01828 ± 0.000245398 (W 0.000280554) | 🔵 colmat 5.48× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040319 ± 8.45399e-05 (W 6.33419e-05) | 0.141116 ± 0.0042282 (W 0.0210596) | 0.051728 ± 0.000267644 (W 0.00111591) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093727 ± 0.000296704 (W 0.000185014) | 0.172934 ± 0.0113657 (W 0.0177897) | 0.115707 ± 0.000797572 (W 0.000708196) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31178 ± 0.000845596 (W 0.00136818) | 0.381188 ± 0.00135636 (W 0.00385077) | 0.338029 ± 0.000438444 (W 0.00112648) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.761677 ± 0.0013594 (W 0.00253648) | 0.790995 ± 0.00158808 (W 0.00513832) | 0.814244 ± 0.00330672 (W 0.00255411) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.50791 ± 0.00308275 (W 0.0102145) | 2.5051 ± 0.00307548 (W 0.00413038) | 2.62032 ± 0.0063106 (W 0.00297669) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109177 ± 0.0001505 (W 0.00019633) | 0.795435 ± 0.00271006 (W 0.0101123) | 0.149986 ± 0.000668967 (W 0.000274724) | 🔵 colmat 7.29× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.141466 ± 0.000735058 (W 0.00216214) | 0.168015 ± 0.000582443 (W 0.001394) | 0.258532 ± 0.00023516 (W 0.0223304) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.096766 ± 0.000220001 (W 9.80816e-05) | 0.109646 ± 0.000301993 (W 0.000338526) | 0.132896 ± 0.000560446 (W 0.00132673) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099567 ± 0.000339755 (W 0.000155499) | 0.140745 ± 0.00474669 (W 0.00424853) | 0.120387 ± 0.000154079 (W 0.000800981) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00459 ± 3.05505e-05 (W 3.45427e-05) | 0.00522 ± 3.23574e-05 (W 2.97859e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.006079 ± 5.97523e-05 (W 5.79672e-05) | 0.00491 ± 1.52753e-05 (W 5.96087e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.016949 ± 0.000146243 (W 0.000115872) | 0.024069 ± 0.000384279 (W 0.000412989) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020949 ± 9.45163e-05 (W 0.000150769) | 0.020019 ± 5.54106e-05 (W 0.000205206) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.038649 ± 0.000315753 (W 0.000585447) | 0.058608 ± 0.000215174 (W 0.00028464) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.042228 ± 3.27159e-05 (W 0.000222994) | 0.049569 ± 0.000361677 (W 0.000507412) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077688 ± 0.000918183 (W 0.000990664) | 0.178555 ± 0.00240886 (W 0.00118645) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.073367 ± 0.000269055 (W 0.000395384) | 0.092627 ± 0.00123721 (W 0.00141259) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.193293 ± 0.000774074 (W 0.00165355) | 1.50289 ± 0.0202268 (W 0.0159659) | - | 🔵 colmat 7.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.437136 ± 0.00142592 (W 0.00127159) | 0.501694 ± 0.00802941 (W 0.0104999) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.745487 ± 0.00186715 (W 0.00277624) | 8.53595 ± 0.097844 (W 0.0542474) | - | 🔵 colmat 11.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.72868 ± 0.0237987 (W 0.00645088) | 3.92732 ± 0.0453075 (W 0.0331525) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.162125 ± 0.00129723 (W 0.000822498) | 0.6311 ± 0.00264734 (W 0.0085095) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.194544 ± 0.00277102 (W 0.00142751) | 0.280071 ± 0.00145287 (W 0.00251159) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.89519 ± 0.00423547 (W 0.00491696) | 21.9482 ± 0.161724 (W 0.0661757) | - | 🔵 colmat 11.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.10481 ± 0.0146137 (W 0.0206413) | 7.70327 ± 0.0441024 (W 0.0116808) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.01171 ± 0.00212095 (W 0.00402175) | 20.4091 ± 0.112891 (W 0.0782832) | - | 🔵 colmat 20.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.24328 ± 0.0217775 (W 0.0615545) | 7.52273 ± 0.246466 (W 0.431423) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.061928 ± 0.000788184 (W 0.00102713) | 0.63905 ± 0.00357067 (W 0.103316) | - | 🔵 colmat 10.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.128456 ± 0.00117547 (W 0.0013766) | 0.243812 ± 0.0102576 (W 0.00425898) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00256 ± 3.05505e-05 (W 1.51658e-05) | 0.00262 ± 2.88675e-05 (W 2e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00221 ± 1.52753e-05 (W 3.07604e-05) | 0.00228 ± 1.52753e-05 (W 3.91944e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00851 ± 5.50757e-05 (W 6.07231e-05) | 0.01922 ± 0.000171989 (W 3.19578e-05) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00763 ± 2e-05 (W 5.98932e-05) | 0.01108 ± 5.17397e-05 (W 3.43846e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018889 ± 0.000404475 (W 0.000153148) | 0.032339 ± 0.000245832 (W 0.000279428) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01805 ± 7.71168e-05 (W 0.000121545) | 0.02514 ± 0.000357827 (W 0.000339805) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029879 ± 7.57188e-05 (W 0.000148896) | 0.063908 ± 0.000382143 (W 0.00137736) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034749 ± 0.000201098 (W 0.000174981) | 0.046359 ± 0.00028 (W 0.000289914) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.097387 ± 0.000480416 (W 0.000510441) | 0.354469 ± 0.0191925 (W 0.0154594) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.132546 ± 0.000514036 (W 0.000681793) | 0.221003 ± 0.00225714 (W 0.0176513) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.32587 ± 0.00201162 (W 0.00229755) | 1.26552 ± 0.0190892 (W 0.0320157) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.488634 ± 0.0188854 (W 0.00190086) | 1.41361 ± 0.012757 (W 0.0276235) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004829 ± 1.00167e-05 (W 1.50732e-05) | 0.00563 ± 2.88675e-05 (W 2.99533e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.007109 ± 1.00167e-05 (W 3.87195e-05) | 0.005669 ± 2.09841e-05 (W 8.15672e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0167 ± 0.00012995 (W 0.000163772) | 0.02505 ± 0.000366106 (W 0.000203266) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.022119 ± 0.00012446 (W 9.91221e-05) | 0.019849 ± 5.19615e-05 (W 0.000188977) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.032469 ± 3.60555e-05 (W 0.000220454) | 0.055759 ± 0.000281017 (W 0.00037848) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.043778 ± 0.000119304 (W 0.000193923) | 0.046889 ± 2.64575e-05 (W 0.000459128) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.058268 ± 0.000520318 (W 0.00049682) | 0.139606 ± 0.0002395 (W 0.000728216) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.074757 ± 0.000406764 (W 0.000338562) | 0.090467 ± 0.000786193 (W 0.000857362) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.201884 ± 0.000424512 (W 0.00127686) | 1.10652 ± 0.011103 (W 0.0166394) | - | 🔵 colmat 5.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.263332 ± 0.00033721 (W 0.00173793) | 0.443256 ± 0.00900215 (W 0.0163731) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.708437 ± 0.00124748 (W 0.00250732) | 7.1975 ± 0.0416573 (W 0.113086) | - | 🔵 colmat 10.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.982419 ± 0.00326345 (W 0.00364691) | 3.63643 ± 0.0288262 (W 0.0303403) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00366 ± 2.51661e-05 (W 4.97996e-05) | 0.00392 ± 2.08167e-05 (W 4.80125e-05) | 0.004759 ± 4.17971e-05 (W 7.39067e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00467 ± 2e-05 (W 4.62623e-05) | 0.00481 ± 1.52753e-05 (W 5.54076e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014359 ± 0.000112947 (W 0.000102564) | 0.016309 ± 5.11892e-05 (W 0.000196146) | 0.01833 ± 9.70069e-05 (W 6.48483e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016609 ± 7.23418e-05 (W 0.000136903) | 0.019389 ± 0.000185203 (W 0.000192422) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027089 ± 0.000299054 (W 0.000107908) | 0.037019 ± 0.000130512 (W 0.000317841) | 0.040829 ± 8.7178e-05 (W 0.000119713) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032409 ± 0.000195192 (W 0.0003055) | 0.048008 ± 0.000414645 (W 0.00148379) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049968 ± 0.000342856 (W 0.000243354) | 0.070038 ± 0.000345886 (W 0.000658764) | 0.078308 ± 0.000265575 (W 0.000789211) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057328 ± 0.000263881 (W 0.000333743) | 0.078638 ± 0.00030867 (W 0.000616128) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.175795 ± 0.000576834 (W 0.00132988) | 0.395168 ± 0.0130707 (W 0.0145231) | 0.215723 ± 0.00022942 (W 0.00161645) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.373928 ± 0.00362626 (W 0.00243647) | 0.420707 ± 0.00936028 (W 0.0163504) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.64255 ± 0.00150297 (W 0.00188091) | 1.77828 ± 0.0191978 (W 0.052619) | 0.834184 ± 0.00249082 (W 0.0080687) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.43966 ± 0.00908188 (W 0.00367013) | 1.87101 ± 0.0110984 (W 0.0428906) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111416 ± 0.00137001 (W 0.000556754) | 0.214143 ± 0.00159674 (W 0.000948594) | 0.104347 ± 0.000643972 (W 0.00106711) | 🔵 colmat 1.92× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128595 ± 0.000258529 (W 0.000613893) | 0.231023 ± 0.00104262 (W 0.00183438) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.49703 ± 0.0108538 (W 0.00410899) | 3.36896 ± 0.0142657 (W 0.0112546) | 1.8956 ± 0.00527424 (W 0.00295893) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.79426 ± 0.00281458 (W 0.00302456) | 3.66626 ± 0.00670353 (W 0.0118967) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.864363 ± 0.00117972 (W 0.001815) | 1.74616 ± 0.0538011 (W 0.116181) | 4.64186 ± 0.00292074 (W 0.00483161) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 5.37× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.14066 ± 0.00223533 (W 0.00437154) | 1.85727 ± 0.0529584 (W 0.0687471) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.039129 ± 0.000230651 (W 0.000149279) | 0.070618 ± 0.00113871 (W 0.000940289) | 0.256482 ± 4.04145e-05 (W 0.00184097) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 6.55× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.055868 ± 0.000216049 (W 0.000358143) | 0.089658 ± 0.00122503 (W 0.00264671) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00168 ± 1.1547e-05 (W 1.30384e-05) | 0.00182 ± 5.7735e-06 (W 1.78885e-05) | 0.00189 ± 2.64575e-05 (W 2.8217e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00216 ± 3.25115e-05 (W 5.03706e-05) | 0.00222 ± 1.52753e-05 (W 2.78604e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00615 ± 3.51188e-05 (W 2.74809e-05) | 0.00986 ± 5.50757e-05 (W 2.32228e-05) | 0.00773 ± 1.18462e-05 (W 7.85315e-05) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00749 ± 3.51188e-05 (W 8.41202e-05) | 0.01086 ± 3.51188e-05 (W 3.9753e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.014999 ± 0.000353228 (W 0.000105177) | 0.02082 ± 0.0002255 (W 0.000325689) | 0.01744 ± 4.32474e-05 (W 4.94399e-05) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01782 ± 3.46458e-05 (W 9.11828e-05) | 0.02445 ± 0.000240604 (W 0.000243689) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025379 ± 0.000115036 (W 0.00017254) | 0.037319 ± 5.50757e-05 (W 0.000200168) | 0.035328 ± 0.000405237 (W 0.000461866) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030629 ± 0.000120968 (W 0.000154919) | 0.041878 ± 0.000174586 (W 0.000362468) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.082357 ± 0.000271717 (W 0.000586854) | 0.162805 ± 0.0053774 (W 0.0141976) | 0.127746 ± 0.000445459 (W 0.00232883) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.104136 ± 0.000205029 (W 0.000399618) | 0.180244 ± 0.0135689 (W 0.0160794) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.30321 ± 0.00137971 (W 0.00242542) | 0.569502 ± 0.0146183 (W 0.013265) | 0.579992 ± 0.000647802 (W 0.00336949) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.368098 ± 0.000711782 (W 0.00145184) | 0.62026 ± 0.0154978 (W 0.0177668) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00431 ± 2.88675e-05 (W 3.03513e-05) | 0.0042 ± 2.12211e-05 (W 4.8551e-05) | 0.00491 ± 5.50757e-05 (W 3.1305e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005669 ± 3.00056e-05 (W 4.36257e-05) | 0.00545 ± 7.57188e-05 (W 0.000106392) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01523 ± 2.58908e-05 (W 6.80977e-05) | 0.01657 ± 9.06661e-05 (W 0.000204253) | 0.018289 ± 0.000217716 (W 9.91025e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01729 ± 1.58219e-05 (W 6.41272e-05) | 0.01914 ± 0.000152207 (W 0.000166212) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028849 ± 8.88819e-05 (W 0.000177848) | 0.035038 ± 8.50314e-05 (W 0.000233234) | 0.040369 ± 0.00019186 (W 4.78989e-05) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033539 ± 0.000146732 (W 0.000234122) | 0.045699 ± 0.000170735 (W 0.000316532) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047959 ± 0.000215948 (W 0.000284106) | 0.064298 ± 0.000155349 (W 0.000466294) | 0.087837 ± 0.000345987 (W 0.00086669) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057818 ± 0.000305631 (W 0.000345769) | 0.074588 ± 0.000512081 (W 0.000609598) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.170025 ± 0.000817333 (W 0.000924439) | 0.337 ± 0.00367245 (W 0.0159304) | 0.227532 ± 0.000417026 (W 0.0023853) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.370979 ± 0.00253236 (W 0.00226456) | 0.367968 ± 0.00624186 (W 0.0205591) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.605131 ± 0.0014659 (W 0.0038169) | 1.52897 ± 0.00823386 (W 0.0300316) | 0.799775 ± 0.0097289 (W 0.00438427) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.41857 ± 0.00729094 (W 0.00533459) | 1.63316 ± 0.0314023 (W 0.0486789) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.009429 ± 3.4641e-05 (W 4.92473e-05) | 0.00688 ± 2.66521e-05 (W 5.87895e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01094 ± 0.000115659 (W 7.95248e-05) | 0.00763 ± 6.07481e-05 (W 6.57739e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.034589 ± 0.000243222 (W 0.000327384) | 0.031359 ± 0.000200083 (W 0.000187136) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038729 ± 0.000306649 (W 0.000343538) | 0.030909 ± 6.65833e-05 (W 8.97235e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.081197 ± 0.000382797 (W 0.000716552) | 0.078907 ± 0.00118731 (W 0.000916641) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.121877 ± 0.00181363 (W 0.00122759) | 0.078757 ± 0.000109637 (W 0.000341714) | - | 🔴 colmat 1.55× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.129616 ± 0.000454899 (W 0.000523116) | 0.358479 ± 0.000620672 (W 0.00254553) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.211574 ± 0.00168736 (W 0.00141946) | 0.169535 ± 0.00117234 (W 0.00115055) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.424897 ± 0.00232446 (W 0.00172265) | 2.73248 ± 0.00415953 (W 0.0201773) | - | 🔵 colmat 6.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.854653 ± 0.00165506 (W 0.00476971) | 0.991948 ± 0.171653 (W 0.00942666) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.54543 ± 0.0012697 (W 0.0028204) | 9.15096 ± 0.0474944 (W 0.0374301) | - | 🔵 colmat 5.92× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.23665 ± 0.0346975 (W 0.00548271) | 4.48189 ± 0.0124394 (W 0.0187431) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.31915 ± 0.00100012 (W 0.0011919) | 0.854463 ± 0.00289579 (W 0.00924537) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.359308 ± 0.000973165 (W 0.00157224) | 0.449026 ± 0.000918822 (W 0.0023158) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.73307 ± 0.0559328 (W 0.0135716) | 40.3481 ± 0.0459553 (W 0.135663) | - | 🔵 colmat 7.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.82659 ± 0.029839 (W 0.126473) | 15.8279 ± 0.0114842 (W 0.0313266) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.68932 ± 0.0628896 (W 0.00547192) | 22.0207 ± 0.0292459 (W 0.105522) | - | 🔵 colmat 8.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.86057 ± 0.049058 (W 0.0223724) | 9.22831 ± 1.1611 (W 0.191136) | - | 🔵 colmat 1.57× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.114986 ± 0.000829992 (W 0.000905158) | 0.682329 ± 0.0125324 (W 0.00797124) | - | 🔵 colmat 5.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.186194 ± 0.00355308 (W 0.00124558) | 0.270671 ± 0.00534886 (W 0.00454011) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00386 ± 1.58219e-05 (W 3.54852e-05) | 0.00601 ± 0 (W 1.47716e-05) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00342 ± 4.50925e-05 (W 3.76829e-05) | 0.00349 ± 1.1547e-05 (W 2.04255e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018639 ± 0.000126361 (W 0.000121619) | 0.046319 ± 8.63153e-05 (W 0.00012335) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017899 ± 0.000138023 (W 6.01772e-05) | 0.020299 ± 7.49689e-05 (W 6.31688e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044298 ± 8.7409e-05 (W 0.00021007) | 0.079037 ± 0.00018695 (W 0.00100952) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044728 ± 0.000135525 (W 0.000296071) | 0.050938 ± 0.000329151 (W 0.000658261) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077538 ± 9.0185e-05 (W 0.000336189) | 0.32386 ± 0.000161967 (W 0.137201) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.084497 ± 0.000157386 (W 0.000220623) | 0.098547 ± 0.000421584 (W 0.000473986) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.242073 ± 0.000676107 (W 0.00136641) | 0.871402 ± 0.00353861 (W 0.064991) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.279541 ± 0.00324675 (W 0.00146938) | 0.497955 ± 0.00490203 (W 0.0129975) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.755166 ± 0.0040447 (W 0.00267532) | 2.2766 ± 0.0975971 (W 0.191904) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.19611 ± 0.00853481 (W 0.039918) | 1.87128 ± 0.021868 (W 0.0148007) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00957 ± 6.37207e-05 (W 3.55978e-05) | 0.007609 ± 2.00083e-05 (W 2.8413e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01213 ± 6.05007e-05 (W 3.76205e-05) | 0.00841 ± 4.04145e-05 (W 5.48379e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031549 ± 7.81025e-05 (W 0.000181108) | 0.032279 ± 0.000198578 (W 0.000219363) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040489 ± 0.000400675 (W 0.00051132) | 0.032599 ± 6.35085e-05 (W 8.70057e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.065008 ± 0.0001861 (W 0.000377198) | 0.079788 ± 0.000200866 (W 0.000400561) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079618 ± 2.00083e-05 (W 0.00020578) | 0.080658 ± 0.000321299 (W 0.000256024) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108437 ± 0.000744726 (W 0.000395712) | 0.245542 ± 0.000557165 (W 0.00196752) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.133156 ± 0.000926321 (W 0.000517536) | 0.164254 ± 0.000921188 (W 0.00174003) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.404017 ± 0.00347253 (W 0.00157398) | 2.10965 ± 0.0177584 (W 0.0130549) | - | 🔵 colmat 5.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.496814 ± 0.00604383 (W 0.00248433) | 1.09376 ± 0.124464 (W 0.00912423) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.47183 ± 0.000952213 (W 0.00231388) | 7.89776 ± 0.195492 (W 0.0386612) | - | 🔵 colmat 5.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.28768 ± 0.0127867 (W 0.0334702) | 4.31349 ± 0.00104694 (W 0.00846214) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00838 ± 4.16333e-05 (W 4.0015e-05) | 0.00641 ± 3.10966e-05 (W 3.12442e-05) | 0.006859 ± 3.19427e-05 (W 6.20347e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00976 ± 3.60555e-05 (W 5.99183e-05) | 0.00774 ± 2.08167e-05 (W 7.34044e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030029 ± 7.02377e-05 (W 0.000258902) | 0.026099 ± 7.57188e-05 (W 6.41872e-05) | 0.030139 ± 0.00018735 (W 6.26897e-05) | 🔴 colmat 1.15× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034799 ± 7.2111e-05 (W 0.00015928) | 0.029749 ± 0.000124231 (W 5.02991e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060168 ± 0.000283191 (W 0.000323234) | 0.068878 ± 0.000723464 (W 0.00016863) | 0.077187 ± 0.000238426 (W 0.000171494) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108337 ± 0.00047223 (W 0.000718103) | 0.076778 ± 0.000539089 (W 0.000296091) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104247 ± 0.000381881 (W 0.000625754) | 0.137755 ± 0.00161939 (W 0.00113945) | 0.123207 ± 0.000680765 (W 0.00113449) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.197793 ± 0.00146459 (W 0.00192111) | 0.149755 ± 0.00032571 (W 0.00178392) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.378318 ± 0.00126014 (W 0.00126418) | 0.691498 ± 0.00383031 (W 0.007963) | 0.437746 ± 0.000634797 (W 0.00218597) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.786286 ± 0.00485668 (W 0.00316763) | 0.741157 ± 0.00126974 (W 0.00846526) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.42275 ± 0.0118468 (W 0.00327417) | 2.46016 ± 0.019121 (W 0.0128791) | 1.37222 ± 0.00521175 (W 0.00608499) | 🔵 colmat 1.73× faster than `faer` | · |  |
| `lu/n512/b1 [api-inclusive]` | 2.96342 ± 0.00160076 (W 0.0069764) | 2.65776 ± 0.0134394 (W 0.0130293) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.266221 ± 0.000942417 (W 0.00108685) | 0.348049 ± 0.00140823 (W 0.00152213) | 0.252452 ± 0.00336737 (W 0.00172174) | 🔵 colmat 1.31× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.304341 ± 0.000367193 (W 0.00140874) | 0.385717 ± 0.00177621 (W 0.00221889) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.44861 ± 0.225633 (W 0.00956632) | 6.39149 ± 0.00506303 (W 0.0080882) | 6.00367 ± 0.0240277 (W 0.0270524) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.08837 ± 0.0130683 (W 0.0205484) | 7.03869 ± 0.0418694 (W 0.0163783) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.47506 ± 0.00520259 (W 0.00492132) | 4.38781 ± 0.0793761 (W 0.107205) | 10.6346 ± 0.0196341 (W 0.0100777) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 4.30× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 3.02021 ± 0.0029094 (W 0.00375629) | 4.75739 ± 0.0519034 (W 0.26434) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.086877 ± 2.51661e-05 (W 0.000417149) | 0.122996 ± 0.00235901 (W 0.00954467) | 0.336639 ± 0.000512152 (W 0.00146141) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.87× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.120437 ± 0.000324361 (W 0.000519611) | 0.159265 ± 0.000639156 (W 0.010766) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00278 ± 4e-05 (W 1.67332e-05) | 0.00302 ± 1e-05 (W 2.01296e-05) | 0.00321 ± 2.64575e-05 (W 2.30217e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003409 ± 2.66521e-05 (W 5.68331e-05) | 0.00348 ± 3.78594e-05 (W 2.77489e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01519 ± 2.52389e-05 (W 0.000129241) | 0.01847 ± 5.08953e-05 (W 4.05006e-05) | 0.017939 ± 0.000277549 (W 0.000371967) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0178 ± 6.97878e-05 (W 8.38827e-05) | 0.02016 ± 4.04145e-05 (W 5.08655e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038319 ± 0.000251834 (W 0.000206894) | 0.045968 ± 0.000138132 (W 0.000701241) | 0.045259 ± 0.000156781 (W 0.000714788) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044379 ± 6.65833e-05 (W 0.000209295) | 0.050158 ± 0.00018735 (W 0.000284723) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.066858 ± 0.000302655 (W 0.000322723) | 0.083617 ± 0.000482183 (W 0.000438674) | 0.068038 ± 0.000348712 (W 0.00044064) | 🔵 colmat 1.25× faster than `faer` | · |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.076628 ± 0.000357258 (W 0.000263263) | 0.090777 ± 0.000419035 (W 0.000372465) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.218363 ± 0.00132806 (W 0.00126009) | 0.368618 ± 0.00132106 (W 0.00532511) | 0.235052 ± 0.00233342 (W 0.00231704) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.250582 ± 0.0018411 (W 0.00104195) | 0.395398 ± 0.0104983 (W 0.01687) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.731817 ± 0.00423841 (W 0.00180663) | 1.05683 ± 0.00222143 (W 0.0326792) | 0.95431 ± 0.0139455 (W 0.0029684) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.999509 ± 0.00760685 (W 0.00316266) | 1.17563 ± 0.0160812 (W 0.0224051) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00923 ± 0.00012741 (W 4.17157e-05) | 0.00701 ± 1.78979e-05 (W 4.65102e-05) | 0.007649 ± 2.28108e-05 (W 6.89072e-05) | 🔴 colmat 1.32× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01066 ± 4.72582e-05 (W 6.5767e-05) | 0.008369 ± 1.73205e-05 (W 5.50118e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031309 ± 7e-05 (W 0.000145842) | 0.027179 ± 7.63763e-05 (W 6.39859e-05) | 0.032309 ± 0.000208087 (W 8.15475e-05) | 🔴 colmat 1.15× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035959 ± 0.000198578 (W 0.000228079) | 0.031109 ± 0.000168028 (W 7.29397e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.059169 ± 0.00011739 (W 0.000251157) | 0.069957 ± 0.000131226 (W 0.00118865) | 0.082087 ± 0.000269389 (W 0.00010253) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.069358 ± 0.000175024 (W 0.000241102) | 0.078968 ± 0.000791069 (W 0.00064447) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.102667 ± 0.000298161 (W 0.000531536) | 0.131556 ± 0.000692122 (W 0.000803318) | 0.120096 ± 0.000321077 (W 0.000991056) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.195913 ± 0.00120741 (W 0.00179024) | 0.142026 ± 0.000269629 (W 0.00115472) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.364649 ± 0.00144503 (W 0.00180837) | 0.604261 ± 0.00441589 (W 0.00634751) | 0.421927 ± 0.00573001 (W 0.00122316) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.769536 ± 0.00526158 (W 0.00483755) | 0.64949 ± 0.00247228 (W 0.00925971) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.38231 ± 0.00380934 (W 0.00302849) | 2.2791 ± 0.00200649 (W 0.0232501) | 1.33961 ± 0.00735784 (W 0.00240211) | 🔵 colmat 1.65× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.86303 ± 0.0270887 (W 0.00638771) | 2.47407 ± 0.0120917 (W 0.0103665) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00425 ± 7.50555e-05 (W 2.07171e-05) | 0.00508 ± 6.08276e-06 (W 4.50355e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005599 ± 5.02693e-05 (W 5.80103e-05) | 0.00485 ± 8.5049e-05 (W 8.01873e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01305 ± 7.88057e-05 (W 5.78386e-05) | 0.023679 ± 0.000192873 (W 0.000190064) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017349 ± 0.000116047 (W 0.000108937) | 0.01787 ± 0.000136163 (W 0.000167142) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.029579 ± 0.000205508 (W 0.000190316) | 0.059288 ± 0.000220303 (W 0.000405253) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036509 ± 5.9808e-05 (W 0.00019181) | 0.041199 ± 0.000330606 (W 0.000570199) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.047369 ± 0.000506307 (W 0.000924308) | 0.113996 ± 0.000736302 (W 0.000828765) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.064858 ± 0.00119202 (W 0.000448921) | 0.076767 ± 0.00223989 (W 0.000788385) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.153835 ± 0.000968573 (W 0.00089873) | 0.976189 ± 0.00722233 (W 0.0126706) | - | 🔵 colmat 6.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289271 ± 0.00202543 (W 0.00174702) | 0.372689 ± 0.00105497 (W 0.00676411) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.528894 ± 0.000723531 (W 0.00359328) | 4.87776 ± 0.0504517 (W 0.102323) | - | 🔵 colmat 9.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13977 ± 0.00864679 (W 0.00289762) | 2.02191 ± 0.237544 (W 0.0742606) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.129446 ± 0.000969072 (W 0.000761533) | 0.549703 ± 0.00390714 (W 0.00324134) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161265 ± 0.00138933 (W 0.000419521) | 0.196443 ± 0.000983992 (W 0.00677692) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.4776 ± 0.0212876 (W 0.00653015) | 15.8727 ± 0.0995547 (W 0.0366107) | - | 🔵 colmat 10.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.52216 ± 0.057018 (W 0.0551494) | 4.74279 ± 0.0492574 (W 0.0158173) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.64987 ± 0.0486186 (W 0.00485933) | 13.8079 ± 0.60351 (W 2.06586) | - | 🔵 colmat 21.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.99174 ± 0.0470908 (W 0.0432001) | 32.9577 ± 40.7166 (W 1.45252) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.044229 ± 0.00047411 (W 0.000415889) | 0.63215 ± 0.00264751 (W 0.106614) | - | 🔵 colmat 14.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110466 ± 0.000485788 (W 0.000416207) | 0.210684 ± 0.00110439 (W 0.00177185) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00217 ± 0.00011547 (W 2e-05) | 0.00261 ± 5.7735e-06 (W 1.51658e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00179 ± 1e-05 (W 2.38747e-05) | 0.001699 ± 5.50757e-06 (W 4.23462e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00922 ± 3.99625e-05 (W 1.9601e-05) | 0.01894 ± 5.83124e-05 (W 1.50433e-05) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00675 ± 1e-05 (W 3.16228e-05) | 0.00668 ± 1.18462e-05 (W 3.52023e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01684 ± 1.47309e-05 (W 3.62119e-05) | 0.03064 ± 0.000255344 (W 0.000174488) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013449 ± 6.22923e-05 (W 6.36498e-05) | 0.017639 ± 0.000235903 (W 0.000310561) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029279 ± 0.00012741 (W 0.000178421) | 0.058358 ± 0.0377214 (W 0.00210652) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024699 ± 0.000117189 (W 0.000187318) | 0.030419 ± 0.000436157 (W 0.000291084) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.089847 ± 0.00283504 (W 0.000515467) | 0.278131 ± 0.00498619 (W 0.042732) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.104286 ± 0.00144639 (W 0.00185969) | 0.177095 ± 0.00448414 (W 0.00629589) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.32145 ± 0.0045584 (W 0.00154476) | 0.900751 ± 0.0083299 (W 0.0536952) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.358738 ± 0.000836798 (W 0.00211172) | 0.729427 ± 0.0135805 (W 0.0363748) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00486 ± 3.56417e-05 (W 3.44848e-05) | 0.00554 ± 5.19615e-06 (W 3.57659e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00664 ± 3.21455e-05 (W 5.56165e-05) | 0.00544 ± 5.64535e-05 (W 0.000110852) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012949 ± 9.75722e-05 (W 4.42753e-05) | 0.024009 ± 3.82143e-05 (W 0.000194142) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01908 ± 7.93725e-05 (W 7.07623e-05) | 0.01884 ± 0.000286764 (W 0.000101923) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.030089 ± 0.000310698 (W 0.00043322) | 0.056328 ± 8.00021e-05 (W 0.00039974) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037659 ± 8.7178e-05 (W 0.000121232) | 0.040188 ± 6.09945e-05 (W 0.000364392) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045979 ± 0.000384656 (W 0.000371214) | 0.105487 ± 0.00130467 (W 0.000970166) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062028 ± 0.000165025 (W 0.000223338) | 0.074998 ± 0.00239569 (W 0.000860035) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.152935 ± 0.000636632 (W 0.000566101) | 0.681338 ± 0.00478473 (W 0.0061252) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.211453 ± 0.000422532 (W 0.00121211) | 0.368799 ± 0.00326117 (W 0.00487158) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.530823 ± 0.00154098 (W 0.00267622) | 3.98628 ± 0.0622514 (W 0.0778324) | - | 🔵 colmat 7.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.781175 ± 0.045473 (W 0.00891056) | 1.84714 ± 0.0301063 (W 0.044654) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00338 ± 3.60555e-05 (W 1.92354e-05) | 0.00364 ± 2e-05 (W 3.98773e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00433 ± 2.51661e-05 (W 4.81664e-05) | 0.00453 ± 3.05505e-05 (W 7.81038e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01165 ± 0.00016078 (W 0.000113465) | 0.01436 ± 0.000251913 (W 0.000202522) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01315 ± 3.27159e-05 (W 9.72229e-05) | 0.016789 ± 0.000130679 (W 0.000177945) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.0238 ± 0.00016547 (W 0.000213306) | 0.035429 ± 0.000340783 (W 0.00044384) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026659 ± 0.00010583 (W 0.00017138) | 0.039809 ± 2.64575e-05 (W 0.000341376) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039039 ± 0.000600999 (W 0.000282403) | 0.063608 ± 0.00049 (W 0.000875289) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.049459 ± 0.00126122 (W 0.000510196) | 0.072178 ± 0.000567785 (W 0.000543491) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.127186 ± 0.000282194 (W 0.000653391) | 0.293261 ± 0.00409368 (W 0.00892166) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.223463 ± 0.000285715 (W 0.00131298) | 0.31399 ± 0.00519952 (W 0.00655831) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.457026 ± 0.00133865 (W 0.00189128) | 1.2403 ± 0.0330897 (W 0.06559) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.849893 ± 0.0054271 (W 0.00510407) | 1.34154 ± 0.0316451 (W 0.0726907) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086187 ± 0.000135574 (W 0.000431161) | 0.157165 ± 0.00151651 (W 0.00198895) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094927 ± 0.000849235 (W 0.000481944) | 0.167335 ± 0.00182214 (W 0.001702) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.13091 ± 0.00475137 (W 0.00379467) | 2.37112 ± 0.00436916 (W 0.00827938) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28818 ± 0.0016858 (W 0.00266754) | 2.54791 ± 0.00513404 (W 0.0109935) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.589671 ± 0.000944082 (W 0.00287165) | 1.09244 ± 0.00598397 (W 0.0422178) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.692118 ± 0.00297512 (W 0.0018938) | 1.26736 ± 0.0560074 (W 0.0278187) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.034759 ± 0.000205183 (W 0.00024552) | 0.062708 ± 0.000819433 (W 0.00265948) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043469 ± 0.000150766 (W 0.000383982) | 0.071718 ± 0.00229494 (W 0.00296549) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 1.1547e-05 (W 1.78885e-05) | 0.00126 ± 1.73205e-05 (W 1.73205e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00174 ± 1.1547e-05 (W 2.40832e-05) | 0.00167 ± 3.21455e-05 (W 2.19089e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00567 ± 5.7735e-06 (W 2.09093e-05) | 0.00558 ± 8.0829e-05 (W 1.97028e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00667 ± 9.50438e-06 (W 4.34994e-05) | 0.0068 ± 2.08167e-05 (W 2.21856e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.011049 ± 3.09892e-05 (W 3.19108e-05) | 0.01445 ± 0.000180093 (W 0.000192459) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01311 ± 4.89932e-05 (W 6.8958e-05) | 0.01787 ± 3.72872e-05 (W 0.000232517) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019949 ± 2.12211e-05 (W 0.000122818) | 0.025389 ± 0.000318429 (W 0.000282801) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.024219 ± 8.32666e-05 (W 0.00018097) | 0.031119 ± 0.000576108 (W 0.0002728) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.068208 ± 0.000555803 (W 0.000404505) | 0.141695 ± 0.0020395 (W 0.00337699) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.082188 ± 0.000316596 (W 0.000337383) | 0.157805 ± 0.001531 (W 0.00510295) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.204874 ± 0.000862508 (W 0.00165793) | 0.422296 ± 0.0342905 (W 0.0384762) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.258912 ± 0.00135471 (W 0.000932363) | 0.529704 ± 0.0337132 (W 0.0339998) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00416 ± 2.70247e-05 (W 1.92666e-05) | 0.004 ± 9.58662e-05 (W 2.15685e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00528 ± 6.65833e-05 (W 6.1149e-05) | 0.00509 ± 4.64794e-05 (W 6.83374e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012479 ± 8.07486e-05 (W 9.08471e-05) | 0.01483 ± 2.0502e-05 (W 0.000115958) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.014559 ± 0.000173926 (W 6.79801e-05) | 0.017479 ± 0.000121533 (W 0.000405823) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025179 ± 8.5049e-05 (W 0.000145008) | 0.033919 ± 0.000442757 (W 0.000263424) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027789 ± 0.00028746 (W 0.000172928) | 0.038179 ± 0.000530503 (W 0.00029061) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041388 ± 0.000527763 (W 0.000332031) | 0.061379 ± 0.000425759 (W 0.000270222) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044839 ± 0.000469031 (W 0.000237589) | 0.070038 ± 0.00192638 (W 0.00053036) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.121636 ± 0.000967747 (W 0.000650256) | 0.267832 ± 0.00299248 (W 0.00427548) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.223172 ± 0.00224759 (W 0.00211457) | 0.299001 ± 0.00366247 (W 0.0090228) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.435196 ± 0.000126623 (W 0.00214905) | 1.13678 ± 0.0738096 (W 0.0409047) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.849673 ± 0.01012 (W 0.00353372) | 1.3222 ± 0.0608029 (W 0.0507026) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007 ± 4.50925e-05 (W 4.56202e-05) | 0.00659 ± 5.7735e-06 (W 5.06379e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00827 ± 5.7735e-06 (W 7.86842e-05) | 0.006349 ± 2.28108e-05 (W 5.80448e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02873 ± 0.000208127 (W 0.000442091) | 0.030199 ± 0.000317962 (W 0.000102202) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028499 ± 0.0001 (W 0.000151876) | 0.025619 ± 0.000106068 (W 0.00012413) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060688 ± 0.000265141 (W 0.000609811) | 0.072798 ± 0.000630106 (W 0.00129894) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.058739 ± 0.000174872 (W 0.000199508) | 0.062648 ± 0.000140571 (W 0.0014708) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100497 ± 0.000368646 (W 0.000640205) | 0.198183 ± 0.00092031 (W 0.00138013) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097577 ± 0.000373229 (W 0.000407554) | 0.116486 ± 0.000515008 (W 0.000952104) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.302211 ± 0.000779671 (W 0.00149343) | 1.53882 ± 0.0101468 (W 0.0111397) | - | 🔵 colmat 5.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.528853 ± 0.00137648 (W 0.00257674) | 0.573842 ± 0.00427606 (W 0.0138242) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.13171 ± 0.00352176 (W 0.00217362) | 8.44565 ± 0.05359 (W 0.0898828) | - | 🔵 colmat 7.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.14426 ± 0.00657948 (W 0.010883) | 3.87216 ± 0.0262153 (W 0.0350879) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.265182 ± 0.000417971 (W 0.00175169) | 0.62179 ± 0.00382871 (W 0.00358798) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.30003 ± 0.00139057 (W 0.00110401) | 0.315121 ± 0.00216092 (W 0.00129223) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.91933 ± 0.00377891 (W 0.00824003) | 21.3501 ± 0.0270754 (W 0.0447964) | - | 🔵 colmat 5.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.44317 ± 0.0428362 (W 0.0674309) | 8.38928 ± 0.00934146 (W 0.0346229) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.56174 ± 0.0067795 (W 0.00361433) | 20.2013 ± 1.14953 (W 0.153458) | - | 🔵 colmat 12.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.37075 ± 0.00704097 (W 0.0261857) | 7.98166 ± 0.0565025 (W 0.391254) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.086468 ± 0.000372138 (W 0.000812299) | 0.693218 ± 0.00587703 (W 0.00629659) | - | 🔵 colmat 8.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.148585 ± 0.000733778 (W 0.000414409) | 0.263842 ± 0.00780002 (W 0.00210118) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00856 ± 1.1547e-05 (W 4.76151e-05) | 0.00598 ± 1e-05 (W 1.48324e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00812 ± 2.51661e-05 (W 4.43757e-05) | 0.00808 ± 4.09919e-05 (W 3.24992e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047169 ± 7.55667e-05 (W 0.000657712) | 0.046029 ± 3.60555e-05 (W 3.35455e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044589 ± 5.23482e-05 (W 0.000159475) | 0.044528 ± 0.000145935 (W 0.00011963) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070668 ± 1.00167e-05 (W 0.000553019) | 0.072157 ± 0.0141565 (W 0.000495853) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.068158 ± 0.000135537 (W 0.00018042) | 0.072368 ± 0.000204042 (W 0.000383009) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122376 ± 0.000574572 (W 0.000990621) | 0.131126 ± 0.001071 (W 0.000957053) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121486 ± 0.00025452 (W 0.000241413) | 0.127926 ± 0.000300056 (W 0.000577408) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.355739 ± 0.000409268 (W 0.00236454) | 0.63295 ± 0.0960863 (W 0.088107) | - | 🔵 colmat 1.78× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.340259 ± 0.00157424 (W 0.00142997) | 0.421686 ± 0.00388111 (W 0.0133876) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.972379 ± 0.0023077 (W 0.000887834) | 1.80489 ± 0.0860305 (W 0.110787) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.974779 ± 0.00204038 (W 0.00201076) | 2.39226 ± 0.325988 (W 0.0212613) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007699 ± 4.0129e-05 (W 2.62145e-05) | 0.00731 ± 3.10966e-05 (W 2.71882e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00962 ± 1.52753e-05 (W 2.36495e-05) | 0.00739 ± 1e-05 (W 3.00865e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.027229 ± 0.000102144 (W 0.000379302) | 0.031079 ± 0.000252389 (W 0.00023952) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.029829 ± 0.000167482 (W 6.92763e-05) | 0.02615 ± 0.000147751 (W 0.000116074) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053798 ± 0.000487562 (W 0.000425688) | 0.071218 ± 0.000600955 (W 0.000318867) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068587 ± 0.000159124 (W 0.000406581) | 0.061878 ± 0.00024173 (W 0.00175734) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.077898 ± 0.000231215 (W 0.000437973) | 0.155045 ± 0.000603987 (W 0.000877229) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.098157 ± 0.000413562 (W 0.000357415) | 0.116226 ± 0.000161948 (W 0.00107809) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.291221 ± 0.00168631 (W 0.00122564) | 1.17882 ± 0.0121111 (W 0.0130188) | - | 🔵 colmat 4.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.349039 ± 0.000606619 (W 0.00148649) | 0.512503 ± 0.00279434 (W 0.0130257) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.03985 ± 0.00164363 (W 0.00185717) | 6.71729 ± 0.270996 (W 0.0887797) | - | 🔵 colmat 6.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.37281 ± 0.0097147 (W 0.00424564) | 3.73792 ± 0.0356937 (W 0.0366676) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00594 ± 3.51188e-05 (W 4.35798e-05) | 0.0052 ± 2.3094e-05 (W 3.55556e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.007049 ± 1.00167e-05 (W 7.01869e-05) | 0.00621 ± 6.35085e-05 (W 5.71682e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021079 ± 0.000126242 (W 0.000148419) | 0.02163 ± 0.000145317 (W 0.000174305) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02363 ± 0.000119876 (W 0.000184096) | 0.025059 ± 0.00013593 (W 8.44825e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.043158 ± 0.000146482 (W 0.000176052) | 0.049618 ± 0.000316128 (W 0.000234864) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048328 ± 5.16753e-05 (W 0.000192645) | 0.061128 ± 0.00032997 (W 0.00145315) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.072837 ± 0.000502096 (W 0.000646678) | 0.091718 ± 0.000335018 (W 0.000501468) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.080428 ± 0.000593759 (W 0.000462444) | 0.103147 ± 0.000650644 (W 0.00114471) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.261992 ± 0.000758433 (W 0.00127001) | 0.417357 ± 0.0173089 (W 0.0145482) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.457915 ± 0.00239729 (W 0.00267192) | 0.479665 ± 0.0143726 (W 0.0156224) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.00812 ± 0.00492789 (W 0.00184684) | 1.78193 ± 0.0133473 (W 0.0398759) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.82084 ± 0.00651167 (W 0.00581355) | 1.86418 ± 0.0205886 (W 0.0293637) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.214723 ± 0.000207967 (W 0.00197157) | 0.239883 ± 0.000196359 (W 0.00141018) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.233683 ± 0.000854832 (W 0.00155531) | 0.259562 ± 0.000527162 (W 0.00120676) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.41777 ± 0.00541534 (W 0.00928255) | 4.05507 ± 0.114454 (W 0.0108712) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.71096 ± 0.00496102 (W 0.00609238) | 4.3268 ± 0.0043479 (W 0.00739112) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.45519 ± 0.00467448 (W 0.00482711) | 2.00072 ± 0.0248861 (W 0.0411993) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.72134 ± 0.00476085 (W 0.00557475) | 2.28059 ± 0.0448235 (W 0.0675927) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.060768 ± 0.000307463 (W 0.000283812) | 0.097017 ± 0.000489524 (W 0.00772185) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.077757 ± 8.32666e-05 (W 0.000346243) | 0.114636 ± 0.000360703 (W 0.00227595) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 5.7735e-06 (W 3.80289e-05) | 0.007639 ± 1.51767e-05 (W 3.75926e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 3e-05 (W 4.41271e-05) | 0.008069 ± 3.10966e-05 (W 2.75372e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043358 ± 0.000135709 (W 0.000807857) | 0.043379 ± 0.000122882 (W 0.000170324) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044449 ± 4.10731e-05 (W 0.000122651) | 0.044769 ± 4.6188e-05 (W 0.000133841) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064638 ± 0.000211266 (W 0.000238286) | 0.068598 ± 5.2915e-05 (W 0.000272212) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067658 ± 0.000125033 (W 0.000271198) | 0.072958 ± 0.000105357 (W 0.000326218) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112446 ± 0.00051341 (W 0.00010287) | 0.118637 ± 0.0003295 (W 0.00040208) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117187 ± 0.000445859 (W 0.000153161) | 0.124996 ± 0.000175728 (W 0.000461866) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.288431 ± 0.00081265 (W 0.000845846) | 0.357269 ± 0.0037242 (W 0.0159285) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31034 ± 0.00120093 (W 0.00113863) | 0.382767 ± 0.00636989 (W 0.00460246) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.787155 ± 0.00369899 (W 0.00132386) | 0.972709 ± 0.0204938 (W 0.0309) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.851003 ± 0.000930287 (W 0.00216124) | 1.08288 ± 0.0115895 (W 0.0303601) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00673 ± 2.64575e-05 (W 2.30695e-05) | 0.00587 ± 2.64575e-05 (W 4.15957e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00818 ± 5.22526e-05 (W 4.28392e-05) | 0.00712 ± 5.03322e-05 (W 2.74263e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022649 ± 7.95005e-05 (W 7.32748e-05) | 0.02237 ± 5.00033e-05 (W 0.000109577) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.02471 ± 0.000317286 (W 0.000122822) | 0.025249 ± 0.000142945 (W 0.000190029) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.043848 ± 0.000187804 (W 0.000140233) | 0.049078 ± 0.00017131 (W 0.000247849) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057858 ± 0.000884368 (W 0.000439275) | 0.060298 ± 0.000423596 (W 0.000325893) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.071578 ± 0.000544181 (W 0.00023913) | 0.089877 ± 0.000528867 (W 0.000751286) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.080668 ± 0.000648313 (W 0.000415582) | 0.101446 ± 0.000470369 (W 0.000413982) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.253262 ± 0.000801644 (W 0.00130815) | 0.383168 ± 0.00392004 (W 0.0159408) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.454456 ± 0.00289784 (W 0.00277926) | 0.438717 ± 0.0133302 (W 0.0161448) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.927042 ± 0.00302187 (W 0.00212579) | 1.58964 ± 0.00262061 (W 0.0350545) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.7511 ± 0.00620567 (W 0.00494169) | 1.68665 ± 0.0191879 (W 0.0318275) | - | · | - | `*` one row has no measurement here |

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
- harness commit: `8b60775fa138e4ce063958647f83c8643933a761`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `8e5f5915ecc8659f00af8155f6ef4edde0592c29c748f5958d642fb606d58a00`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms openblas --threads 8 --label p177.6-small-openblas-t8`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261229T182926Z-p177.6-small-openblas-t8/`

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
  - 8T: min 2000000 kHz, mean 2943540.562 kHz, median 2968631.5 kHz; max 50.5 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4160 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (225 sample(s) across 20 cell(s); recorded; run kept).**
</details>

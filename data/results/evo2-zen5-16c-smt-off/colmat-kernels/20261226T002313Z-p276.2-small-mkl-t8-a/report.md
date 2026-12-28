# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T00:45:23.640999Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.06%, worst 77.64% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 126 of 1128 engine cells exceed 5% and carry `!`; median within-process relative SD 0.53%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 1.1547e-05 (W 1.48324e-05) | 0.002319 ± 2.28108e-05 (W 0.000115022) | 0.00345 ± 8.73689e-05 (W 7.09225e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00177 ± 1e-05 (W 3.63346e-05) | 0.004729 ± 9.96009e-05 (W 0.000117257) | 0.00638 ± 0.00012897 (W 0.000134418) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 3.60× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00364 ± 3.60555e-05 (W 2.91239e-05) | 0.00948 ± 0.000167721 (W 0.000196342) | 0.00954 ± 9.96845e-05 (W 0.00011641) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00725 ± 0.000148325 (W 5.66233e-05) | 0.041949 ± 0.0162567 (W 0.015812) | 0.020749 ± 0.000147986 (W 0.000165579) | 🔵 colmat 5.79× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 2.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02109 ± 0.000152306 (W 5.22322e-05) | 0.122686 ± 0.00184821 (W 0.00916521) | 0.048978 ± 0.000150699 (W 0.000873537) | 🔵 colmat 5.82× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052058 ± 0.000313369 (W 0.000126997) | 0.152026 ± 0.00504321 (W 0.0320618) | 0.121316 ± 0.000305014 (W 0.00029796) | 🔵 colmat 2.92× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.162505 ± 0.001907 (W 0.000591327) | 0.243852 ± 0.000926355 (W 0.00820012) | 0.344849 ± 0.000604759 (W 0.00144535) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.415097 ± 0.00259278 (W 0.00218921) | 0.465765 ± 0.00508223 (W 0.0101685) | 1.22129 ± 0.00704291 (W 0.00628001) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.33663 ± 0.00479619 (W 0.00393813) | 1.34307 ± 0.000537122 (W 0.00687089) | 2.66985 ± 0.00678485 (W 0.0159588) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068658 ± 0.000529434 (W 0.000243955) | 0.188814 ± 0.000365923 (W 0.00109429) | 0.154795 ± 0.000515008 (W 0.00104189) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.137826 ± 0.000543538 (W 0.0111796) | 0.141235 ± 0.000700381 (W 0.00339696) | 0.244752 ± 0.000453578 (W 0.0235021) | · | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.050218 ± 0.000570956 (W 0.000208768) | 0.096277 ± 0.000260832 (W 0.00148713) | 0.137865 ± 9.53939e-05 (W 0.00101889) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053208 ± 0.000973704 (W 0.000122614) | 0.075647 ± 0.000288185 (W 0.00108534) | 0.121107 ± 0.000792648 (W 0.00183042) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00103 ± 6.08276e-05 (W 4.82701e-05) | 0.00232 ± 3.00056e-05 (W 0.000164132) | 0.003379 ± 5.50757e-06 (W 4.45331e-05) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00182 ± 2.70247e-05 (W 2.34521e-05) | 0.00469 ± 0.00010583 (W 0.000147791) | 0.006509 ± 0.0001245 (W 0.000121133) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0035 ± 9e-05 (W 4.84995e-05) | 0.00956 ± 4.50925e-05 (W 0.000171768) | 0.00962 ± 6.96443e-05 (W 0.000703547) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00796 ± 7.45676e-05 (W 5.36582e-05) | 0.068208 ± 0.000381576 (W 0.0162396) | 0.020749 ± 6.4291e-05 (W 0.000108019) | 🔵 colmat 8.57× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022539 ± 6.02522e-05 (W 5.88914e-05) | 0.120916 ± 0.000592276 (W 0.0208488) | 0.049539 ± 0.00023918 (W 9.89561e-05) | 🔵 colmat 5.36× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051119 ± 0.00052793 (W 0.000215785) | 0.147905 ± 0.029146 (W 0.0322539) | 0.122346 ± 0.000632218 (W 0.000888971) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.167345 ± 0.00116663 (W 0.00138825) | 0.242853 ± 0.000613455 (W 0.00252067) | 0.346199 ± 0.00067471 (W 0.0012707) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.416817 ± 0.00357101 (W 0.00326853) | 0.467685 ± 0.00693643 (W 0.00497492) | 1.20381 ± 0.00764757 (W 0.00413071) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34088 ± 0.00243932 (W 0.00522251) | 1.33837 ± 0.00266731 (W 0.00666995) | 2.66914 ± 0.00436089 (W 0.0133133) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052278 ± 0.000243414 (W 0.000169294) | 0.749996 ± 0.0106297 (W 0.00693109) | 0.223343 ± 0.00203241 (W 0.000949711) | 🔵 colmat 14.35× faster than `faer` | 🔵 colmat 4.27× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.137255 ± 0.00568723 (W 0.00523259) | 0.163044 ± 0.010643 (W 0.0122827) | 0.248673 ± 0.000166224 (W 0.0036839) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 1.81× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.052418 ± 0.000257042 (W 9.03836e-05) | 0.075988 ± 0.000115036 (W 0.00061254) | 0.120647 ± 0.00053587 (W 0.00102524) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.049728 ± 0.00100036 (W 0.000219518) | 0.095476 ± 0.00510656 (W 0.00665124) | 0.137725 ± 0.00026689 (W 0.00109564) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00146 ± 1.1547e-05 (W 2.73861e-05) | 0.003269 ± 2.51064e-05 (W 3.02523e-05) | 0.00997 ± 0.000140962 (W 0.00060088) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 6.83× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00408 ± 5e-05 (W 4.29209e-05) | 0.0105 ± 4.93288e-05 (W 0.00014321) | 0.01062 ± 5.70117e-05 (W 0.000110582) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01102 ± 3.00056e-05 (W 4.9932e-05) | 0.01497 ± 3.55949e-05 (W 8.8968e-05) | 0.028449 ± 0.000120554 (W 0.000237129) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025859 ± 8.05419e-05 (W 0.000331925) | 0.063488 ± 0.00405158 (W 0.00497805) | 0.063778 ± 0.000265393 (W 0.000772509) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078417 ± 0.000259257 (W 0.000115975) | 0.114776 ± 0.00125085 (W 0.00383392) | 0.200943 ± 0.000426951 (W 0.0016464) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.187534 ± 0.000560231 (W 0.000761558) | 0.219013 ± 0.00182846 (W 0.00484078) | 0.471924 ± 0.000707967 (W 0.00155735) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.630639 ± 0.00291578 (W 0.00219014) | 0.630615 ± 0.00148883 (W 0.00384573) | 1.49899 ± 0.00477121 (W 0.00698396) | · | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49993 ± 0.00284012 (W 0.00287463) | 1.50132 ± 0.00259534 (W 0.00402472) | 3.47954 ± 0.00510329 (W 0.00831769) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.0234 ± 0.006124 (W 0.00391179) | 5.02312 ± 0.00631023 (W 0.0101705) | 11.836 ± 0.013672 (W 0.018432) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.216273 ± 0.000631057 (W 0.00125007) | 0.28905 ± 0.000866528 (W 0.00161879) | 0.536223 ± 0.00674591 (W 0.00205737) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.317279 ± 0.00171429 (W 0.0330995) | 0.28952 ± 0.017254 (W 0.0153074) | 0.706287 ± 0.000457111 (W 0.00134743) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.23× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.189234 ± 0.000602686 (W 0.000836271) | 0.247092 ± 0.00640252 (W 0.0176635) | 0.481054 ± 0.000657283 (W 0.00114192) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196874 ± 0.00145214 (W 0.00116611) | 0.200903 ± 0.00164121 (W 0.00104965) | 0.551793 ± 0.00574033 (W 0.012575) | · | 🔵 colmat 2.80× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00134 ± 3.51188e-05 (W 5.79931e-05) | 0.00327 ± 1.73205e-05 (W 1.89789e-05) | 0.00896 ± 0.00110636 (W 0.000480519) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 6.69× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00418 ± 5.7735e-06 (W 4.17636e-05) | 0.01046 ± 4.7648e-05 (W 0.000111181) | 0.01046 ± 0.000117347 (W 0.000113412) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01112 ± 7.00024e-05 (W 7.53804e-05) | 0.014959 ± 0.000101425 (W 0.00015809) | 0.028378 ± 0.000247124 (W 0.000269467) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02469 ± 0.00020576 (W 8.95612e-05) | 0.060458 ± 0.00841681 (W 0.00798743) | 0.063638 ± 0.000494611 (W 0.000572861) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.080367 ± 0.000556381 (W 0.000266815) | 0.117096 ± 0.00174055 (W 0.00250237) | 0.198969 ± 0.00245202 (W 0.00213635) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.197174 ± 0.00385146 (W 0.00153801) | 0.218353 ± 0.00172629 (W 0.00481664) | 0.483704 ± 0.000494557 (W 0.00171579) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.633115 ± 0.00161103 (W 0.00291953) | 0.63267 ± 0.00162438 (W 0.00273824) | 1.49677 ± 0.00482176 (W 0.00715084) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49767 ± 0.000854223 (W 0.0032252) | 1.49735 ± 0.00269621 (W 0.00302076) | 3.55414 ± 0.0501534 (W 0.00936347) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03312 ± 0.0246435 (W 0.00540782) | 5.02127 ± 0.00573951 (W 0.00596803) | 11.8336 ± 0.0198331 (W 0.0294631) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.189154 ± 0.000391957 (W 0.000872836) | 1.58062 ± 0.00942719 (W 0.0174743) | 2.73412 ± 0.45341 (W 0.0140156) | 🔵 colmat 8.36× faster than `faer` | 🔵 colmat 14.45× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.280831 ± 0.00371786 (W 0.0222419) | 0.32415 ± 0.0018476 (W 0.00646599) | 0.701517 ± 0.000308627 (W 0.00469497) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.196284 ± 0.000441173 (W 0.00095526) | 0.201333 ± 0.000601443 (W 0.00102462) | 0.549112 ± 0.00689793 (W 0.00510019) | · | 🔵 colmat 2.80× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.188524 ± 0.00108728 (W 0.00115953) | 0.233163 ± 0.0117909 (W 0.0129777) | 0.478825 ± 0.000827124 (W 0.00133299) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1e-05 (W 3.29575e-05) | 0.00217 ± 4.93288e-05 (W 0.000207485) | 0.00256 ± 0.000110151 (W 0.000115629) | 🔵 colmat 3.39× faster than `faer` | 🔵 colmat 4.00× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00172 ± 4.3589e-05 (W 3.75127e-05) | 0.00305 ± 4.58258e-05 (W 0.00012657) | 0.00364 ± 7.63763e-05 (W 0.000100704) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0029 ± 5.1316e-05 (W 5.19615e-05) | 0.00511 ± 0.000185023 (W 0.000169204) | 0.00694 ± 3.00056e-05 (W 7.41842e-05) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00452 ± 3.21455e-05 (W 6.90739e-05) | 0.045509 ± 0.00548088 (W 0.0057536) | 0.0105 ± 9.16515e-05 (W 0.000109359) | 🔵 colmat 10.07× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01142 ± 2.64575e-05 (W 5.02921e-05) | 0.158705 ± 0.042104 (W 0.0336206) | 0.028559 ± 9.48701e-05 (W 0.000246171) | 🔵 colmat 13.90× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025119 ± 0.000138684 (W 4.72229e-05) | 0.174234 ± 0.0205663 (W 0.0683423) | 0.062138 ± 0.000119304 (W 0.00066736) | 🔵 colmat 6.94× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079537 ± 0.000258722 (W 3.76736e-05) | 0.278142 ± 0.0158878 (W 0.0578091) | 0.196283 ± 0.000337017 (W 0.00137537) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.197704 ± 0.000113931 (W 0.00101678) | 0.380878 ± 0.0627474 (W 0.0669446) | 0.462135 ± 0.00144685 (W 0.00160261) | 🔵 colmat 1.93× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 2.34× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.684928 ± 0.0011755 (W 0.00351738) | 0.803764 ± 0.00171027 (W 0.0053912) | 1.48748 ± 0.0019679 (W 0.00727707) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036598 ± 0.000426951 (W 0.000217711) | 0.179664 ± 0.00121922 (W 0.00115305) | 0.086767 ± 0.000686906 (W 0.00030222) | 🔵 colmat 4.91× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.026149 ± 0.000249867 (W 0.000182016) | 0.059788 ± 0.00195761 (W 0.00384443) | 0.075778 ± 0.000520279 (W 0.000336287) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.02438 ± 0.0002005 (W 0.000116611) | 0.048238 ± 0.00110201 (W 0.00101422) | 0.079227 ± 0.00104835 (W 0.000469947) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027339 ± 0.000564535 (W 0.000126804) | 0.038199 ± 0.000503971 (W 0.000192752) | 0.089397 ± 0.000237557 (W 0.0011121) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.52753e-05 (W 2.56359e-05) | 0.00219 ± 5.19615e-05 (W 0.000150897) | 0.00255 ± 0.00010116 (W 8.79102e-05) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 3.98× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0014 ± 2.51661e-05 (W 4.35683e-05) | 0.00313 ± 7.37111e-05 (W 6.26897e-05) | 0.00365 ± 8.7178e-05 (W 9.24662e-05) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00238 ± 3.4641e-05 (W 3.57519e-05) | 0.00493 ± 7.2111e-05 (W 0.000135075) | 0.00689 ± 0.000191398 (W 0.000117619) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00411 ± 8.88819e-05 (W 6.89202e-05) | 0.045648 ± 0.00190891 (W 0.00133391) | 0.010479 ± 9.60052e-05 (W 0.000138449) | 🔵 colmat 11.11× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01145 ± 4.53909e-05 (W 6.76624e-05) | 0.154405 ± 0.0393057 (W 0.0395258) | 0.028559 ± 0.000332916 (W 0.000399024) | 🔵 colmat 13.49× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026779 ± 0.000155532 (W 8.0971e-05) | 0.156315 ± 0.0606797 (W 0.0655092) | 0.062968 ± 0.000345302 (W 0.000582641) | 🔵 colmat 5.84× faster than `faer` (marginal: spread 0.94 of the difference) | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.081957 ± 0.000293343 (W 0.000112331) | 0.280571 ± 0.00824562 (W 0.0512136) | 0.196844 ± 0.00121686 (W 0.00170972) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.195534 ± 0.000795205 (W 0.000776544) | 0.391998 ± 0.0638174 (W 0.0651992) | 0.464395 ± 0.00018735 (W 0.0013313) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.685049 ± 0.0016705 (W 0.00444664) | 0.810094 ± 0.00349396 (W 0.00838827) | 1.48909 ± 0.000379153 (W 0.00381421) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045509 ± 0.000265581 (W 6.38459e-05) | 0.385707 ± 0.00336199 (W 0.00632995) | 0.258381 ± 0.00431668 (W 0.00134413) | 🔵 colmat 8.48× faster than `faer` | 🔵 colmat 5.68× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.02907 ± 0.00100699 (W 0.000403014) | 0.047649 ± 0.000295737 (W 0.00114682) | 0.153015 ± 0.00148136 (W 0.00310902) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 5.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.027499 ± 0.000196927 (W 5.78723e-05) | 0.038489 ± 0.000705479 (W 0.000235644) | 0.090607 ± 0.0013699 (W 0.000965515) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024319 ± 0.000423025 (W 8.05189e-05) | 0.049509 ± 0.000800094 (W 0.00142784) | 0.080447 ± 0.0013063 (W 0.000725238) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00129 ± 3.21455e-05 (W 2.16795e-05) | 0.00302 ± 9.45163e-05 (W 0.000227969) | 0.00307 ± 5.68624e-05 (W 0.00010939) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002759 ± 1.53948e-05 (W 2.60038e-05) | 0.00767 ± 8.02081e-05 (W 0.000162939) | 0.0063 ± 8.0829e-05 (W 0.000119139) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00589 ± 7.2111e-05 (W 4.47348e-05) | 0.01473 ± 8.14269e-05 (W 0.000103166) | 0.01527 ± 0.000152218 (W 0.000179511) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01263 ± 4.16333e-05 (W 4.0635e-05) | 0.072328 ± 0.0155383 (W 0.0142925) | 0.032379 ± 0.000161658 (W 0.000405438) | 🔵 colmat 5.73× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039569 ± 4.72582e-05 (W 4.61768e-05) | 0.130076 ± 0.0078858 (W 0.0118706) | 0.100237 ± 0.000358097 (W 0.00152387) | 🔵 colmat 3.29× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.097257 ± 0.000294618 (W 0.000153526) | 0.182134 ± 0.00782573 (W 0.0224787) | 0.228852 ± 0.0016971 (W 0.00119507) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.30796 ± 0.000997146 (W 0.00119453) | 0.380768 ± 0.0022084 (W 0.00361504) | 0.748067 ± 0.00309891 (W 0.004448) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.763026 ± 0.00132616 (W 0.00187956) | 0.780985 ± 0.00612675 (W 0.00754103) | 1.75396 ± 0.0037146 (W 0.00731302) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.5042 ± 0.0033323 (W 0.00435201) | 2.50249 ± 0.00476502 (W 0.00637507) | 5.83641 ± 0.00746532 (W 0.00925187) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102167 ± 0.000197315 (W 0.000199063) | 0.28585 ± 0.000941287 (W 0.00157303) | 0.277961 ± 0.000847604 (W 0.00137054) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.161875 ± 0.00068252 (W 0.00205822) | 0.172184 ± 0.00091301 (W 0.00165824) | 0.348548 ± 0.0108982 (W 0.0116821) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.098757 ± 0.000561635 (W 0.000124378) | 0.138376 ± 0.00301642 (W 0.00598355) | 0.253091 ± 0.000770214 (W 0.00171144) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096207 ± 0.000266759 (W 9.50263e-05) | 0.109556 ± 0.000275379 (W 0.000240234) | 0.30067 ± 0.0132111 (W 0.00195796) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001139 ± 2.0664e-05 (W 2.04939e-05) | 0.002999 ± 0.000140429 (W 0.000126622) | 0.00301 ± 7.63763e-05 (W 9.47101e-05) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00249 ± 3.21455e-05 (W 3.72048e-05) | 0.007519 ± 0.000164044 (W 0.000140589) | 0.00632 ± 4.16333e-05 (W 0.000107528) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00613 ± 2.08167e-05 (W 4.55544e-05) | 0.01483 ± 9.50438e-06 (W 0.000173713) | 0.01527 ± 0.000145523 (W 0.000192014) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01318 ± 3.9879e-05 (W 3.51326e-05) | 0.075218 ± 0.0157703 (W 0.0135642) | 0.032379 ± 0.000316439 (W 0.000513488) | 🔵 colmat 5.71× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039879 ± 0.000111447 (W 4.87473e-05) | 0.139506 ± 0.00137535 (W 0.00708853) | 0.099627 ± 0.00126651 (W 0.00123417) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.092587 ± 0.000753591 (W 0.00098103) | 0.164325 ± 0.00476728 (W 0.0172619) | 0.228713 ± 0.00138795 (W 0.00170692) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31225 ± 0.00159105 (W 0.00113942) | 0.380268 ± 0.00316167 (W 0.00307143) | 0.746986 ± 0.00496178 (W 0.00541265) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.763596 ± 0.00171094 (W 0.00172096) | 0.791105 ± 0.00376969 (W 0.00734957) | 1.78466 ± 0.00635106 (W 0.00399013) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.49951 ± 0.00454686 (W 0.00509195) | 2.5026 ± 0.00239684 (W 0.00445599) | 5.82404 ± 0.0129101 (W 0.00728662) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.108806 ± 9.53939e-05 (W 0.000209793) | 0.796495 ± 0.0104019 (W 0.014761) | 0.504513 ± 0.00320591 (W 0.000794059) | 🔵 colmat 7.32× faster than `faer` | 🔵 colmat 4.64× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.140885 ± 0.00589761 (W 0.00591845) | 0.168055 ± 0.00114136 (W 0.00832219) | 0.335919 ± 0.0178239 (W 0.0182154) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096867 ± 0.000189834 (W 0.000138824) | 0.109406 ± 0.000179352 (W 0.0002044) | 0.30416 ± 0.0141954 (W 0.00111883) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098086 ± 0.000414741 (W 0.000170382) | 0.142915 ± 0.000144684 (W 0.00340448) | 0.253222 ± 0.00080075 (W 0.00147864) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.152095 ± 0.00076742 (W 0.00145609) | 0.623159 ± 0.00428991 (W 0.00672305) | - | 🔵 colmat 4.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.181294 ± 0.00192864 (W 0.00160473) | 0.276842 ± 0.00797002 (W 0.00361103) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.86135 ± 0.0172372 (W 0.00583607) | 21.8746 ± 0.116549 (W 0.0317252) | - | 🔵 colmat 11.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.99215 ± 0.0634591 (W 0.0502784) | 7.72663 ± 0.0139006 (W 0.0337768) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02342 ± 0.0175993 (W 0.00660768) | 20.1281 ± 1.13064 (W 3.21614) | - | 🔵 colmat 19.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.16214 ± 0.0578419 (W 0.0110378) | 7.7554 ± 0.504668 (W 0.115877) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.063559 ± 0.000464877 (W 0.000608552) | 0.630891 ± 0.00527311 (W 0.100383) | - | 🔵 colmat 9.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.115747 ± 0.0028128 (W 0.00142979) | 0.225903 ± 0.0272137 (W 0.00453158) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.293191 ± 0.00285313 (W 0.00125358) | 0.784786 ± 0.00619825 (W 0.00488399) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.323439 ± 0.00557433 (W 0.00695575) | 0.546603 ± 0.000616228 (W 0.00733578) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.59872 ± 0.00379946 (W 0.0154339) | 27.3149 ± 0.0293492 (W 0.0186494) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.48296 ± 0.0168496 (W 0.122334) | 10.8077 ± 0.0179761 (W 0.025724) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.74626 ± 0.0149724 (W 0.0045324) | 7.08885 ± 0.0217843 (W 0.0144551) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.95559 ± 0.057569 (W 0.0139294) | 24.8591 ± 1.09055 (W 0.0509579) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.215454 ± 0.00150934 (W 0.00165919) | 0.507634 ± 0.00124198 (W 0.00177957) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.299121 ± 0.00155122 (W 0.00161685) | 0.842985 ± 0.00503315 (W 0.00122947) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.335179 ± 0.000475009 (W 0.0017958) | 2.06532 ± 0.0303803 (W 0.0926528) | - | 🔵 colmat 6.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.8491 ± 0.043069 (W 0.0471931) | 47.3986 ± 0.04747 (W 0.228086) | - | 🔵 colmat 9.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.43951 ± 0.335956 (W 0.0174919) | 5.209 ± 0.0373028 (W 0.0833979) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.362308 ± 0.00114141 (W 0.00427227) | 0.481776 ± 0.00494788 (W 0.00567594) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.429616 ± 0.000497293 (W 0.00212739) | 2.05698 ± 0.0606137 (W 0.0604598) | - | 🔵 colmat 4.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.613891 ± 0.00602922 (W 0.00340932) | 0.772935 ± 0.0210413 (W 0.0191964) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 7.2535 ± 0.00430374 (W 0.0209873) | 51.1577 ± 0.370779 (W 0.175778) | - | 🔵 colmat 7.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 12.4395 ± 0.0535045 (W 0.0529649) | 20.0122 ± 0.780508 (W 1.75306) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.58343 ± 0.324104 (W 0.028904) | 5.56827 ± 0.182516 (W 0.051792) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.4072 ± 0.0318916 (W 0.0474436) | 9.91092 ± 2.23682 (W 0.0559952) | - | 🔵 colmat 2.25× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.368308 ± 0.00394013 (W 0.00343559) | 0.498305 ± 0.00460103 (W 0.0039119) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.188244 ± 0.00197001 (W 0.00116407) | 0.379178 ± 0.00849689 (W 0.00393814) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.548893 ± 0.0031752 (W 0.00455555) | 1.04782 ± 0.00560688 (W 0.00364361) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.547042 ± 7.11899e-05 (W 0.00469257) | 1.05087 ± 0.00470261 (W 0.00400081) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.3589 ± 0.144411 (W 0.0414992) | 20.8592 ± 0.0600912 (W 0.0485243) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.332 ± 0.106073 (W 0.0449086) | 20.8616 ± 0.0564169 (W 0.0759826) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.28661 ± 0.0178956 (W 0.0143299) | 16.7348 ± 0.0495682 (W 0.0743724) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.30645 ± 0.0146539 (W 0.00932623) | 16.7087 ± 0.132581 (W 0.0704904) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.500725 ± 0.00168998 (W 0.00202949) | 1.00125 ± 0.00602042 (W 0.00453459) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.497725 ± 0.00139721 (W 0.00155895) | 1.00552 ± 0.00775897 (W 0.00298629) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.790205 ± 0.0030219 (W 0.00380912) | 1.42752 ± 0.00104486 (W 0.00654796) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.802303 ± 0.000941701 (W 0.00298387) | 1.44002 ± 0.00110649 (W 0.0051374) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 16.6551 ± 0.044025 (W 0.0498886) | 27.1208 ± 0.0706671 (W 0.0656776) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 16.762 ± 0.0237228 (W 0.0284146) | 27.3547 ± 0.108065 (W 0.736791) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 12.692 ± 0.0564957 (W 0.0243348) | 23.1959 ± 0.0653719 (W 0.0569734) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 12.7273 ± 0.0332765 (W 0.0180707) | 23.2882 ± 0.0213804 (W 0.0881788) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.739496 ± 0.000554546 (W 0.00248493) | 1.39368 ± 0.00826188 (W 0.00442182) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.749586 ± 0.00104675 (W 0.00139519) | 1.40877 ± 0.0065872 (W 0.00416205) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.064338 ± 0.000395601 (W 0.00195896) | 0.072397 ± 0.00200123 (W 0.00263838) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.063788 ± 0.000874814 (W 0.00203886) | 0.073038 ± 0.00114837 (W 0.00308261) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.17859 ± 0.0348941 (W 0.0191011) | 2.71003 ± 0.00416373 (W 0.238096) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.17467 ± 0.0361353 (W 0.0154473) | 2.70829 ± 0.288783 (W 0.274374) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.107607 ± 0.0014135 (W 0.000706021) | 0.212863 ± 0.000875898 (W 0.00187829) | 0.164325 ± 0.000654887 (W 0.00113315) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.127366 ± 0.000100167 (W 0.000413325) | 0.232252 ± 0.00077 (W 0.00164485) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.48393 ± 0.00852273 (W 0.00276426) | 3.37157 ± 0.00485955 (W 0.010192) | 1.38189 ± 0.00684787 (W 0.0027961) | 🔵 colmat 2.27× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.77678 ± 0.0131191 (W 0.00414497) | 3.66055 ± 0.00929936 (W 0.0105664) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.867603 ± 0.00212802 (W 0.00446399) | 1.79292 ± 0.03281 (W 0.110001) | 1.56626 ± 0.00326706 (W 0.00214823) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.1392 ± 0.00625328 (W 0.00565815) | 1.83558 ± 0.026868 (W 0.0666714) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.038439 ± 0.000185518 (W 0.00024366) | 0.070898 ± 0.00124086 (W 0.00178209) | 0.066528 ± 6.65833e-05 (W 0.000911362) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.055838 ± 0.0003139 (W 0.000246469) | 0.088767 ± 0.000955981 (W 0.00615713) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.246453 ± 0.00714275 (W 0.0028833) | 0.524644 ± 0.001138 (W 0.00222746) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.268401 ± 0.00279602 (W 0.00164895) | 0.488414 ± 0.00562916 (W 0.00555684) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.22068 ± 0.00332918 (W 0.00570928) | 7.00762 ± 0.0233665 (W 0.0162982) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.12439 ± 0.128833 (W 0.131989) | 6.81565 ± 0.0425154 (W 0.0144322) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.99858 ± 0.0472825 (W 0.00699076) | 18.1328 ± 0.0937509 (W 0.0211696) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.61557 ± 0.031313 (W 0.0056845) | 17.2228 ± 0.0243138 (W 0.0277669) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.243702 ± 0.00368037 (W 0.00141009) | 0.715717 ± 0.000758224 (W 0.00269968) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.243933 ± 0.00147453 (W 0.00164728) | 0.699168 ± 0.00141726 (W 0.00345008) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30298 ± 0.000939546 (W 0.0011729) | 0.590661 ± 0.00157197 (W 0.00387348) | 0.167755 ± 0.000940819 (W 0.00180345) | 🔵 colmat 1.95× faster than `faer` | 🔴 colmat 1.81× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 4.68495 ± 0.0088392 (W 0.0153114) | 9.28865 ± 0.0624221 (W 0.0255609) | 3.77313 ± 0.0169965 (W 0.027734) | 🔵 colmat 1.98× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.79529 ± 0.0065083 (W 0.00372813) | 2.65896 ± 0.0491298 (W 0.0520382) | 3.52378 ± 0.00211403 (W 0.00806704) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.103277 ± 0.000269506 (W 0.000356931) | 0.204384 ± 0.00289638 (W 0.00216672) | 0.133896 ± 0.000191808 (W 0.0010904) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.359148 ± 0.00145935 (W 0.00229373) | 0.6785 ± 0.00474707 (W 0.00523591) | 0.310581 ± 0.00134432 (W 0.00162574) | 🔵 colmat 1.89× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.554563 ± 0.00161986 (W 0.0025743) | 0.720277 ± 0.0137055 (W 0.0204064) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.02975 ± 0.0114453 (W 0.0114583) | 13.3973 ± 0.0523499 (W 0.0646051) | 9.46481 ± 0.014642 (W 0.0275011) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 10.669 ± 0.0797131 (W 0.0196995) | 14.2207 ± 0.0524626 (W 0.335783) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.91153 ± 0.00196611 (W 0.00518368) | 2.96344 ± 0.0241371 (W 0.0394586) | 3.86639 ± 0.00231725 (W 0.0115442) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.20585 ± 0.00703116 (W 0.00414603) | 3.2477 ± 0.0665359 (W 0.0602569) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.113127 ± 0.000113578 (W 0.000489408) | 0.218183 ± 0.00264417 (W 0.00307931) | 0.155175 ± 0.000368742 (W 0.00152829) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.134076 ± 0.000506195 (W 0.000836888) | 0.242812 ± 0.00265551 (W 0.00278789) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.497645 ± 0.00188924 (W 0.00146247) | 0.992868 ± 0.00881924 (W 0.00305689) | 0.466636 ± 0.000443074 (W 0.00203543) | 🔵 colmat 2.00× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.499884 ± 0.00180534 (W 0.00199412) | 0.997528 ± 0.00916041 (W 0.00491543) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.22557 ± 0.0059203 (W 0.0127794) | 16.6858 ± 0.0216608 (W 0.0358968) | 9.72017 ± 0.132861 (W 0.0198385) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.25202 ± 0.0132716 (W 0.00913389) | 16.6409 ± 0.0684855 (W 0.0619547) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.2861 ± 0.00603086 (W 0.0332438) | 20.965 ± 0.0449813 (W 0.0252595) | 54.9685 ± 0.145865 (W 0.103307) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 4.47× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.3233 ± 0.0213168 (W 0.0279182) | 20.9746 ± 0.0131125 (W 0.0303737) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.541404 ± 0.0038855 (W 0.00656608) | 1.04834 ± 0.0100852 (W 0.00347476) | 1.37685 ± 0.00343464 (W 0.00297816) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.545174 ± 0.00109639 (W 0.00435958) | 1.03853 ± 0.00256511 (W 0.00431722) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.738298 ± 0.00222532 (W 0.00299056) | 1.39835 ± 0.00304663 (W 0.00641975) | 1.03942 ± 0.00215832 (W 0.00371466) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.749037 ± 0.00201081 (W 0.00132422) | 1.4185 ± 0.0129727 (W 0.0053312) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 12.7474 ± 0.0884206 (W 0.0276283) | 23.2304 ± 0.0241983 (W 0.0683568) | 21.8806 ± 0.202816 (W 0.0389404) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 12.7922 ± 0.0211383 (W 0.0257066) | 23.2607 ± 0.0139543 (W 0.912004) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 16.6363 ± 0.0285165 (W 0.0359225) | 27.2076 ± 0.0476524 (W 0.0350243) | 67.7132 ± 0.0966745 (W 0.207986) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 4.07× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 16.6933 ± 0.0334211 (W 0.045547) | 27.2988 ± 0.0989091 (W 0.0929176) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.790955 ± 0.00552461 (W 0.0026663) | 1.43883 ± 0.00736005 (W 0.00485935) | 1.90536 ± 0.00681502 (W 0.00542401) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.797936 ± 0.00438808 (W 0.00494119) | 1.44617 ± 0.00911058 (W 0.00580567) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.074248 ± 0.00377996 (W 0.00146303) | 0.096447 ± 0.00196571 (W 0.00297763) | 0.245372 ± 0.0135233 (W 0.00558859) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.075088 ± 0.00261608 (W 0.000641381) | 0.096387 ± 0.00483188 (W 0.00165018) | 0.141795 ± 0.000271766 (W 0.000935103) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.22218 ± 0.0770406 (W 0.0994151) | 3.17518 ± 0.0206114 (W 0.205047) | 7.18663 ± 0.938618 (W 0.0145278) | 🔴 colmat 1.33× slower than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.87453 ± 0.15354 (W 0.103429) | 3.18358 ± 0.0236337 (W 0.250412) | 5.59272 ± 0.0262016 (W 0.0125293) | 🔴 colmat 1.22× slower than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32126 ± 0.00148481 (W 0.00112023) | 0.862731 ± 0.0348992 (W 0.0107243) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.372008 ± 0.000184481 (W 0.00152454) | 0.470775 ± 0.00156577 (W 0.00186824) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.82928 ± 0.00325036 (W 0.0242692) | 40.1708 ± 0.149261 (W 0.065228) | - | 🔵 colmat 6.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.8188 ± 0.173937 (W 0.0711779) | 16.2309 ± 0.014234 (W 0.0250721) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.61447 ± 0.0231223 (W 0.00953949) | 22.0572 ± 0.304753 (W 0.153187) | - | 🔵 colmat 8.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.86036 ± 0.0479176 (W 0.0675377) | 9.981 ± 1.16369 (W 0.461699) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.114746 ± 0.000788226 (W 0.000621688) | 0.684949 ± 0.00201985 (W 0.0210028) | - | 🔵 colmat 5.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.189024 ± 0.00119187 (W 0.00147979) | 0.287431 ± 0.00812194 (W 0.00417127) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.434686 ± 0.00865829 (W 0.00143338) | 1.79916 ± 0.0456112 (W 0.0170023) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.507164 ± 0.00839686 (W 0.00255176) | 1.18307 ± 0.0200915 (W 0.00198187) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 12.1304 ± 0.0342179 (W 0.032931) | 46.611 ± 0.195959 (W 0.0563762) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.1344 ± 0.0409539 (W 0.0254649) | 21.7876 ± 2.71502 (W 0.0869215) | - | 🔵 colmat 1.54× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 10.0261 ± 0.0260796 (W 0.0256418) | 12.9816 ± 0.0782726 (W 0.0284746) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.4572 ± 0.0408276 (W 0.0808834) | 42.8246 ± 3.58542 (W 1.36315) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.31953 ± 0.00627028 (W 0.00225496) | 1.07507 ± 0.00030206 (W 0.00203587) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.410648 ± 0.00259316 (W 0.00155231) | 1.64809 ± 0.0503454 (W 0.00638661) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.607541 ± 0.0029732 (W 0.00319742) | 2.44711 ± 0.0395201 (W 0.0293795) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 12.2932 ± 0.0507921 (W 0.0268563) | 80.6891 ± 0.631542 (W 0.523171) | - | 🔵 colmat 6.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.43307 ± 0.265374 (W 0.014007) | 9.50752 ± 0.062295 (W 0.257755) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.423407 ± 0.00195724 (W 0.0032092) | 0.592822 ± 0.00340177 (W 0.00803737) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.776144 ± 0.000952177 (W 0.00194373) | 2.56495 ± 0.0450105 (W 0.0326451) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.20954 ± 0.0024878 (W 0.00602674) | 1.31621 ± 0.0881973 (W 0.034933) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 21.4788 ± 0.297403 (W 0.132438) | 92.9341 ± 1.22239 (W 0.513436) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 31.2583 ± 0.317085 (W 0.122381) | 43.0747 ± 3.7926 (W 2.56157) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 8.17441 ± 0.260315 (W 0.0258449) | 9.98964 ± 0.0847693 (W 0.315476) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.28893 ± 0.0817844 (W 0.0572894) | 15.1468 ± 2.17156 (W 0.21559) | - | 🔵 colmat 1.63× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.447786 ± 0.00247676 (W 0.00234658) | 0.63461 ± 0.00414076 (W 0.00711421) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.355049 ± 0.000542801 (W 0.00152965) | 0.571732 ± 0.00351623 (W 0.00676145) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.91526 ± 0.00320302 (W 0.00206471) | 1.48717 ± 0.00560115 (W 0.00518937) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.913569 ± 0.00548894 (W 0.00168956) | 1.4871 ± 0.00874963 (W 0.00441693) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 24.6465 ± 0.139494 (W 0.103603) | 39.5665 ± 0.199663 (W 0.13576) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 24.5363 ± 2.70614 (W 0.0629706) | 39.8096 ± 2.43332 (W 0.108276) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 15.9758 ± 0.0145204 (W 0.0286044) | 30.7052 ± 0.155723 (W 0.108509) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 15.9675 ± 0.425927 (W 0.0381021) | 30.775 ± 0.112282 (W 0.155926) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.858054 ± 0.00317312 (W 0.00175087) | 1.42539 ± 0.00362158 (W 0.00303149) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.860375 ± 0.0032309 (W 0.00260748) | 1.42901 ± 0.00275306 (W 0.00431267) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.29729 ± 0.0110836 (W 0.00138456) | 2.10834 ± 0.0150544 (W 0.00660394) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.31148 ± 0.0049146 (W 0.00499842) | 2.13047 ± 0.0866501 (W 0.186868) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 36.2622 ± 0.0142631 (W 0.0933927) | 55.2568 ± 0.0629681 (W 0.362745) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 36.5915 ± 0.0312428 (W 0.101774) | 55.9363 ± 1.46702 (W 4.22768) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 28.0792 ± 0.0503937 (W 0.0214374) | 46.6766 ± 0.463321 (W 0.501731) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 28.3405 ± 0.0288458 (W 0.0791518) | 47.0572 ± 0.275457 (W 1.4184) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.26216 ± 0.00929793 (W 0.00243124) | 2.07832 ± 0.00399136 (W 0.00823319) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.27168 ± 0.00969711 (W 0.00680452) | 2.08271 ± 0.0113017 (W 0.00764991) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.155405 ± 0.000185831 (W 0.00165413) | 0.172114 ± 0.0118965 (W 0.012505) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.157565 ± 0.00307516 (W 0.00290263) | 0.191948 ± 0.00802012 (W 0.007107) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 8.75555 ± 0.082161 (W 0.117202) | 9.25615 ± 1.22832 (W 1.16442) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 8.73073 ± 0.0359438 (W 0.046468) | 9.21876 ± 0.0164169 (W 1.0025) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.267191 ± 0.000515493 (W 0.00105331) | 0.373938 ± 0.00150782 (W 0.00186666) | 0.612971 ± 0.00102395 (W 0.00360447) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.30861 ± 0.000673003 (W 0.00151543) | 0.413247 ± 0.00125213 (W 0.00121179) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.55699 ± 0.0227146 (W 0.0085988) | 6.69873 ± 0.0107771 (W 0.00991754) | 31.1586 ± 0.207205 (W 0.0402715) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 6.84× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 5.12885 ± 0.0137905 (W 0.00683767) | 7.33711 ± 0.00958362 (W 0.0148409) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.44254 ± 0.0106791 (W 0.00513247) | 4.37504 ± 0.043379 (W 0.0970539) | 6.55487 ± 0.00950729 (W 0.00894679) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 3.0801 ± 0.00779883 (W 0.0133644) | 4.76625 ± 0.0527444 (W 0.125022) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.084357 ± 0.000171561 (W 0.000309414) | 0.125606 ± 0.0029561 (W 0.00310136) | 0.211214 ± 0.000448929 (W 0.00116033) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.116277 ± 0.000223227 (W 0.00083921) | 0.161365 ± 0.00144393 (W 0.00331774) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.389618 ± 0.00289013 (W 0.00234126) | 1.10616 ± 0.00563583 (W 0.001696) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.432716 ± 0.00209381 (W 0.00238831) | 1.10742 ± 0.001873 (W 0.00369968) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0489 ± 0.0160408 (W 0.0116399) | 13.0688 ± 0.00977013 (W 0.026942) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3244 ± 0.0278084 (W 0.019885) | 13.2479 ± 0.0190499 (W 0.0315024) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.0396 ± 0.0738183 (W 0.010953) | 32.1766 ± 0.079727 (W 0.0619013) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.7755 ± 0.0215187 (W 0.016359) | 30.5603 ± 0.0136078 (W 0.160184) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31584 ± 0.0244002 (W 0.00114304) | 1.50531 ± 0.0421219 (W 0.0148961) | - | 🔵 colmat 4.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.330639 ± 0.00204412 (W 0.00244267) | 1.48355 ± 0.00800369 (W 0.00650287) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.558711 ± 0.00234559 (W 0.00196323) | 0.94607 ± 0.00812784 (W 0.00374818) | 0.478315 ± 0.000808709 (W 0.00193879) | 🔵 colmat 1.69× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 10.6356 ± 0.00701539 (W 0.0166389) | 18.9325 ± 0.21793 (W 0.135043) | 10.6546 ± 0.0319177 (W 0.0421102) | 🔵 colmat 1.78× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.44351 ± 0.02316 (W 0.0118913) | 7.25267 ± 0.158954 (W 0.213149) | 11.8888 ± 0.0178071 (W 0.0149238) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.224582 ± 0.00206231 (W 0.00148049) | 0.370329 ± 0.00362803 (W 0.00763881) | 0.427997 ± 0.00174358 (W 0.00130266) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.728915 ± 0.0100109 (W 0.00131579) | 1.19534 ± 0.00375333 (W 0.00966338) | 1.27274 ± 0.00500701 (W 0.0023805) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.11946 ± 0.00517408 (W 0.00348522) | 1.30731 ± 0.0428217 (W 0.149422) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 19.6359 ± 0.114809 (W 0.0396644) | 31.0697 ± 0.0311742 (W 0.270625) | 27.4994 ± 0.075598 (W 0.0354902) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 28.1736 ± 0.0881697 (W 0.0793585) | 40.1252 ± 4.35176 (W 3.41875) | - | 🔵 colmat 1.42× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.67881 ± 0.0540261 (W 0.00680804) | 7.47559 ± 0.265439 (W 0.20611) | 12.5007 ± 0.0148777 (W 0.0113801) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.15774 ± 0.0402207 (W 0.0127191) | 8.66262 ± 0.138351 (W 0.378916) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.244252 ± 0.000596364 (W 0.000979094) | 0.421498 ± 0.00409923 (W 0.00701108) | 0.482505 ± 0.000941612 (W 0.00187725) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.286481 ± 0.000651639 (W 0.00138891) | 0.465206 ± 0.00874073 (W 0.0101057) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.863192 ± 0.00142523 (W 0.00334678) | 1.44951 ± 0.0111319 (W 0.00581881) | 1.4338 ± 0.00829609 (W 0.00340509) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.865373 ± 0.00432766 (W 0.00225911) | 1.45507 ± 0.0122045 (W 0.00290959) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.9598 ± 0.188971 (W 0.0222485) | 30.7594 ± 0.0267856 (W 0.112387) | 19.9842 ± 0.144648 (W 0.108128) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.9468 ± 0.0175645 (W 0.0397373) | 30.7198 ± 0.00660734 (W 0.157662) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 24.7066 ± 0.0343579 (W 0.106765) | 39.7478 ± 2.45209 (W 0.117064) | 46.4837 ± 1.94607 (W 0.0873884) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 24.6504 ± 0.0769203 (W 0.146223) | 39.8162 ± 0.137246 (W 0.0700956) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.921863 ± 0.00233052 (W 0.00210633) | 1.52879 ± 0.0187305 (W 0.00587399) | 2.12802 ± 0.0138186 (W 0.0136144) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.940141 ± 0.0149511 (W 0.00240659) | 1.4993 ± 0.0278687 (W 0.00796795) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.23625 ± 0.0102864 (W 0.00339251) | 2.04335 ± 0.0118671 (W 0.0156551) | 2.73697 ± 0.00445384 (W 0.00395559) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.24903 ± 0.00631889 (W 0.00391388) | 2.09069 ± 0.0790997 (W 0.193173) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 27.7458 ± 0.0926736 (W 0.0519023) | 46.3815 ± 0.448931 (W 0.382207) | 44.4889 ± 0.399595 (W 0.163141) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 27.8909 ± 0.0676769 (W 0.0368605) | 46.7178 ± 0.15228 (W 0.332949) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 36.8007 ± 0.0562877 (W 0.0958036) | 55.3611 ± 0.371534 (W 0.318163) | 80.8957 ± 1.8434 (W 1.54611) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 36.8015 ± 0.178271 (W 0.100227) | 56.029 ± 0.140142 (W 1.38591) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.32319 ± 0.00795997 (W 0.00396851) | 2.14704 ± 0.00806568 (W 0.0076269) | 4.05531 ± 0.0288307 (W 0.0131551) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 3.06× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.31893 ± 0.00206345 (W 0.00320665) | 2.16637 ± 0.0108962 (W 0.00522319) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.196044 ± 0.003137 (W 0.000829417) | 0.223513 ± 0.0015598 (W 0.0110859) | 0.374498 ± 0.00175966 (W 0.00284803) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.198364 ± 0.0125287 (W 0.00243308) | 0.223913 ± 0.000231312 (W 0.0131021) | 0.781005 ± 0.00610531 (W 0.00250954) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.88 of the difference) | 🔵 colmat 3.94× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 11.8876 ± 0.375178 (W 0.0251045) | 10.7055 ± 0.0931915 (W 0.98902) | 18.6351 ± 0.220296 (W 0.111374) | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.84 of the difference) | 🔵 colmat 1.57× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 12.2895 ± 0.0571155 (W 0.0212037) | 8.55012 ± 1.25287 (W 1.17741) | 17.2926 ± 0.22917 (W 0.0340689) | 🔴 colmat 1.44× slower than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.128946 ± 0.00117719 (W 0.000491812) | 0.545983 ± 0.0030385 (W 0.00412877) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160458 ± 0.00017637 (W 0.00078867) | 0.201413 ± 0.00536225 (W 0.00622257) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.52501 ± 0.0169209 (W 0.00712279) | 15.9761 ± 0.030707 (W 0.0206239) | - | 🔵 colmat 10.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.52026 ± 0.0133255 (W 0.0326144) | 4.77192 ± 0.019078 (W 0.012016) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.684469 ± 0.00812075 (W 0.00490966) | 12.8376 ± 0.0551589 (W 2.06876) | - | 🔵 colmat 18.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.91621 ± 0.0273818 (W 0.0594463) | 10.5523 ± 2.66076 (W 0.0722905) | - | 🔵 colmat 3.62× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.042168 ± 0.000229384 (W 0.000290188) | 0.62762 ± 0.00177863 (W 0.106443) | - | 🔵 colmat 14.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.108986 ± 0.00030586 (W 0.00039964) | 0.208284 ± 0.002198 (W 0.00110545) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.239112 ± 0.00156223 (W 0.00263478) | 0.606211 ± 0.00563328 (W 0.00383923) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.276731 ± 0.00504584 (W 0.00253647) | 0.346989 ± 0.00885865 (W 0.00409346) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.75714 ± 0.0319168 (W 0.0396081) | 16.7661 ± 0.0847039 (W 0.01855) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.54438 ± 0.0189866 (W 0.0517192) | 6.9393 ± 0.0254436 (W 0.0482087) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 2.85771 ± 0.00718959 (W 0.00367729) | 4.69899 ± 0.0156389 (W 0.0101072) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.97819 ± 0.047583 (W 0.0576101) | 14.9185 ± 0.0122442 (W 0.0988784) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.169505 ± 0.00306966 (W 0.00275001) | 0.304261 ± 0.0010311 (W 0.00246517) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.298231 ± 0.000590675 (W 0.00243669) | 0.697479 ± 0.00224849 (W 0.00344477) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.283381 ± 0.00094735 (W 0.00136116) | 1.4542 ± 0.0198137 (W 0.040415) | - | 🔵 colmat 5.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.31569 ± 0.0738346 (W 0.0137675) | 33.5218 ± 0.0903087 (W 0.180027) | - | 🔵 colmat 10.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.3148 ± 0.0512123 (W 0.0135334) | 4.26491 ± 0.0951484 (W 0.0453025) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.34904 ± 0.00486713 (W 0.00427367) | 0.468715 ± 0.0024002 (W 0.00333587) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.348649 ± 0.000810699 (W 0.00244324) | 1.54015 ± 0.0135606 (W 0.0212179) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.434556 ± 0.00118492 (W 0.00186088) | 0.677019 ± 0.0178733 (W 0.0366849) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 4.69951 ± 0.0137183 (W 0.0135716) | 35.6098 ± 0.0756294 (W 0.126243) | - | 🔵 colmat 7.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 6.99821 ± 0.04695 (W 0.014429) | 12.3215 ± 0.0184309 (W 0.318932) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.46259 ± 0.309215 (W 0.0112378) | 4.56576 ± 0.056071 (W 0.0238897) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 3.61236 ± 0.0113959 (W 0.344957) | 12.1058 ± 2.69656 (W 0.667457) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.364539 ± 0.00293583 (W 0.00363831) | 0.491824 ± 0.00121479 (W 0.0060501) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.204974 ± 0.000881089 (W 0.00381964) | 0.360929 ± 0.00375112 (W 0.00377161) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.446816 ± 0.00220673 (W 0.00289205) | 0.883133 ± 0.00990844 (W 0.00478309) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.445666 ± 0.00217628 (W 0.00266958) | 0.884822 ± 0.00885851 (W 0.00554191) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.03313 ± 0.0148321 (W 0.00827754) | 14.4194 ± 0.0651541 (W 0.0417313) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.03065 ± 0.00721149 (W 0.0109946) | 14.3571 ± 0.0223358 (W 0.0500372) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 5.84433 ± 0.0143402 (W 0.0125062) | 12.0978 ± 0.0309882 (W 0.0301578) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 5.87131 ± 0.00452396 (W 0.00618663) | 12.0761 ± 0.0355704 (W 0.0476851) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.406088 ± 0.000355078 (W 0.00137921) | 0.859075 ± 0.00840589 (W 0.00491413) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.406178 ± 0.00129205 (W 0.00112101) | 0.865265 ± 0.00638691 (W 0.00348109) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.62291 ± 0.00144627 (W 0.0036163) | 1.0599 ± 0.00139983 (W 0.00634257) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.62601 ± 0.00403657 (W 0.00414469) | 1.0575 ± 0.00782381 (W 0.00538482) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 10.0174 ± 0.0303742 (W 0.0166063) | 17.6357 ± 0.0829045 (W 0.0525569) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 10.2206 ± 0.582815 (W 0.0107312) | 17.7129 ± 0.126126 (W 0.0296665) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.86608 ± 0.0276142 (W 0.0159925) | 15.7894 ± 0.154072 (W 0.0590542) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 8.00284 ± 0.00397984 (W 0.0164294) | 15.9347 ± 0.046472 (W 0.0973797) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.583662 ± 0.00230923 (W 0.00131832) | 1.05276 ± 0.0111288 (W 0.0128617) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.589281 ± 0.000956779 (W 0.00240516) | 1.05018 ± 0.0024268 (W 0.00338346) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.047279 ± 0.000566357 (W 0.00122509) | 0.051579 ± 0.000462501 (W 0.00141936) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.047049 ± 0.000590675 (W 0.00134023) | 0.052008 ± 0.000795372 (W 0.00172351) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.06414 ± 0.0125134 (W 0.00645086) | 1.30635 ± 0.104498 (W 0.0901231) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.05191 ± 0.0132397 (W 0.016177) | 1.31279 ± 0.105988 (W 0.101116) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086307 ± 0.000686212 (W 0.000725273) | 0.156869 ± 0.000265227 (W 0.00142768) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095039 ± 0.000312775 (W 0.00108299) | 0.166108 ± 0.000811832 (W 0.00169666) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.12618 ± 0.00698074 (W 0.00325302) | 2.38868 ± 0.00568119 (W 0.00795876) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.2729 ± 0.00861548 (W 0.00261664) | 2.53796 ± 0.017159 (W 0.0137368) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.574652 ± 0.00461969 (W 0.00147522) | 1.10481 ± 0.0301802 (W 0.0199224) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 0.67754 ± 0.0119003 (W 0.0024348) | 1.26267 ± 0.0285348 (W 0.0411409) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.032879 ± 0.000160935 (W 0.00025006) | 0.062678 ± 0.00205853 (W 0.00323942) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.041119 ± 0.000122094 (W 0.000366179) | 0.071778 ± 0.000610765 (W 0.00254468) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.197314 ± 0.00709303 (W 0.00651844) | 0.32396 ± 0.00805791 (W 0.0015829) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.208133 ± 0.00166197 (W 0.00283724) | 0.306391 ± 0.00581811 (W 0.00229465) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.30391 ± 0.00533522 (W 0.00808454) | 4.74383 ± 0.0115582 (W 0.0051915) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.24544 ± 0.029625 (W 0.00410089) | 4.68506 ± 0.00520148 (W 0.0128437) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.13927 ± 0.0120772 (W 0.00403462) | 10.1638 ± 0.0396162 (W 0.0236706) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.78597 ± 0.00983267 (W 0.00733944) | 9.83028 ± 0.015883 (W 0.0271644) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.237793 ± 0.00140608 (W 0.00102347) | 0.563813 ± 0.00116735 (W 0.004205) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.235722 ± 0.0199828 (W 0.00168383) | 0.542784 ± 0.00668304 (W 0.00306025) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.240772 ± 0.0012967 (W 0.00123021) | 0.550773 ± 0.00209247 (W 0.00127681) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.03604 ± 0.0049154 (W 0.00863779) | 7.5567 ± 0.0707586 (W 0.0230193) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.16771 ± 0.00137575 (W 0.00213903) | 2.17612 ± 0.0211579 (W 0.0393599) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.078398 ± 0.000220681 (W 0.000253516) | 0.180184 ± 0.00232382 (W 0.0053831) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.276222 ± 0.00257592 (W 0.00141114) | 0.610291 ± 0.00290009 (W 0.00357379) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.366828 ± 0.00201951 (W 0.00152986) | 0.63578 ± 0.0352778 (W 0.0133489) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 4.29226 ± 0.0347286 (W 0.0214073) | 9.62176 ± 0.0553622 (W 0.0286466) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 5.82167 ± 0.0114208 (W 0.0105484) | 9.98158 ± 0.158378 (W 0.398215) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.25487 ± 0.00516992 (W 0.00248405) | 2.39499 ± 0.0248123 (W 0.0269102) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.40501 ± 0.00341916 (W 0.00560197) | 2.62018 ± 0.0452548 (W 0.0298107) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.087067 ± 0.000621611 (W 0.000237108) | 0.207614 ± 0.0029552 (W 0.0019429) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.136486 ± 0.00018037 (W 0.00358408) | 0.221604 ± 0.00225369 (W 0.0028289) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.408077 ± 0.00185667 (W 0.00155412) | 0.864213 ± 0.00555577 (W 0.00267235) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.411437 ± 0.00268228 (W 0.00172631) | 0.862213 ± 0.00674693 (W 0.00467856) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 5.77325 ± 0.00947986 (W 0.00807543) | 12.1432 ± 0.0378504 (W 0.0450039) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 5.797 ± 0.0181885 (W 0.00614128) | 12.105 ± 0.0550062 (W 0.0442789) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 7.97716 ± 0.0551635 (W 0.0389773) | 14.3939 ± 0.138161 (W 0.0471239) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 7.97074 ± 0.0102774 (W 0.01046) | 14.4117 ± 0.574201 (W 0.0288985) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.444456 ± 0.00203007 (W 0.00478087) | 0.886214 ± 0.00411601 (W 0.00578112) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.446906 ± 0.0034807 (W 0.00216488) | 0.893803 ± 0.00832917 (W 0.00364177) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.581221 ± 0.0022101 (W 0.00177408) | 1.05665 ± 0.00741201 (W 0.0121321) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.589101 ± 0.00157452 (W 0.00195542) | 1.0641 ± 0.00920476 (W 0.00455781) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 7.92535 ± 0.0734156 (W 0.0160977) | 15.9353 ± 0.0707869 (W 0.04076) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 7.99813 ± 0.0834598 (W 0.0156938) | 15.9831 ± 0.0403769 (W 0.0448261) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.98103 ± 0.0731169 (W 0.0134572) | 17.7609 ± 0.0729589 (W 0.0675435) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 10.1693 ± 0.0322213 (W 0.0197181) | 17.7534 ± 0.112661 (W 0.0686543) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.62452 ± 0.00303996 (W 0.00388344) | 1.0513 ± 0.0108275 (W 0.00535063) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.622161 ± 0.000323744 (W 0.00319994) | 1.05441 ± 0.00930994 (W 0.0042405) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.039749 ± 0.000441173 (W 0.000489304) | 0.061258 ± 0.00191424 (W 0.00139552) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.040218 ± 0.000844441 (W 0.000794203) | 0.061378 ± 0.000605007 (W 0.0010522) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.41175 ± 0.0215356 (W 0.0158665) | 1.58391 ± 0.129751 (W 0.139104) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.39938 ± 0.0209604 (W 0.0122065) | 1.59565 ± 0.166166 (W 0.119559) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.262681 ± 0.000464511 (W 0.00138823) | 0.61953 ± 0.00439935 (W 0.00647262) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.29751 ± 0.00137069 (W 0.00145599) | 0.3186 ± 0.00240151 (W 0.00195643) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.9358 ± 0.0122052 (W 0.00746627) | 21.2672 ± 0.0345404 (W 0.063577) | - | 🔵 colmat 5.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.53095 ± 0.0122341 (W 0.0331898) | 8.40118 ± 0.0212673 (W 0.0343492) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.61694 ± 0.0127339 (W 0.00325899) | 20.7958 ± 3.03542 (W 0.187717) | - | 🔵 colmat 12.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.40989 ± 0.00791919 (W 0.0173911) | 7.8895 ± 0.230719 (W 0.0976388) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.091017 ± 0.000968143 (W 0.00128598) | 0.692148 ± 0.143957 (W 0.0101378) | - | 🔵 colmat 7.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.145996 ± 0.000157259 (W 0.000385665) | 0.250333 ± 0.00287893 (W 0.00809546) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.349689 ± 0.00228924 (W 0.00159791) | 0.884912 ± 0.00231104 (W 0.0025151) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.389397 ± 0.00286409 (W 0.00122364) | 0.668968 ± 0.000429221 (W 0.00302553) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.73156 ± 0.0122761 (W 0.00909586) | 27.7901 ± 0.0640175 (W 0.0296688) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.11094 ± 0.0474269 (W 0.0420824) | 11.8861 ± 0.0241141 (W 0.0321698) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.24086 ± 0.00941119 (W 0.0135832) | 7.59596 ± 0.0475316 (W 0.0122351) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.1491 ± 0.0213197 (W 0.0217034) | 25.0766 ± 0.686654 (W 1.42311) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.229523 ± 0.0023365 (W 0.00150912) | 0.571023 ± 0.0011144 (W 0.00168366) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.33412 ± 0.00385955 (W 0.00213925) | 0.94094 ± 0.00814744 (W 0.00330599) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.444196 ± 0.00147161 (W 0.00164971) | 2.0547 ± 0.0332181 (W 0.111752) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.59113 ± 0.00728169 (W 0.0133582) | 46.6956 ± 0.160002 (W 0.248506) | - | 🔵 colmat 6.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.30042 ± 0.114217 (W 0.0208267) | 6.57226 ± 0.190245 (W 0.107265) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.365519 ± 0.00162283 (W 0.00499855) | 0.480775 ± 0.0107473 (W 0.0116532) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.541753 ± 0.00130966 (W 0.00225087) | 2.15623 ± 0.067292 (W 0.0818372) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.755376 ± 0.00165973 (W 0.00413303) | 1.06317 ± 0.037883 (W 0.0337168) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 11.4736 ± 0.0316081 (W 0.0186967) | 52.5739 ± 0.550959 (W 0.237318) | - | 🔵 colmat 4.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 16.9497 ± 0.0935931 (W 0.0221601) | 24.9287 ± 1.26615 (W 0.442774) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.40505 ± 0.185779 (W 0.0117338) | 6.83941 ± 0.159421 (W 0.146418) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.23245 ± 0.0275044 (W 0.00936475) | 10.7815 ± 0.672933 (W 1.00366) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.378578 ± 0.00152588 (W 0.00313714) | 0.502214 ± 0.00726876 (W 0.00901607) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.255322 ± 0.000525097 (W 0.00105492) | 0.475585 ± 0.0217608 (W 0.00510948) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.64958 ± 0.0012026 (W 0.00429382) | 1.17993 ± 0.0167926 (W 0.0063556) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.65066 ± 0.00115729 (W 0.00310131) | 1.18476 ± 0.00305958 (W 0.00499714) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.8661 ± 1.37509 (W 0.0167988) | 24.5367 ± 0.0870352 (W 0.0937125) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.9149 ± 0.164332 (W 0.0201553) | 24.5855 ± 0.0633086 (W 0.0753166) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.9429 ± 0.219524 (W 0.0096373) | 20.469 ± 0.103949 (W 0.0973992) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.9582 ± 0.0161145 (W 0.0136476) | 20.4956 ± 0.0436328 (W 0.0618087) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.607051 ± 0.000124527 (W 0.00177847) | 1.13013 ± 0.00146113 (W 0.00423742) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.606961 ± 0.0011818 (W 0.00136288) | 1.12207 ± 0.00101535 (W 0.00320094) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.903183 ± 0.00463437 (W 0.00533831) | 1.45125 ± 0.00582679 (W 0.00637676) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.913451 ± 0.00104941 (W 0.00400236) | 1.46485 ± 0.0167376 (W 0.00782666) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 20.4059 ± 0.0585015 (W 0.0520471) | 32.622 ± 0.0934052 (W 0.117443) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 20.5057 ± 0.0517615 (W 0.0226543) | 33.0048 ± 0.866608 (W 0.260573) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 16.707 ± 0.0588497 (W 0.023287) | 28.7518 ± 0.222463 (W 0.118634) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 16.8006 ± 0.0274367 (W 0.0247724) | 29.0433 ± 0.199809 (W 0.0925135) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.874632 ± 0.000106127 (W 0.00159005) | 1.44357 ± 0.00467586 (W 0.00869334) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.879698 ± 0.0021326 (W 0.00155242) | 1.45205 ± 0.0260463 (W 0.00407953) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.096617 ± 0.000465439 (W 0.00203409) | 0.109226 ± 0.00501735 (W 0.00557667) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.096367 ± 0.00141992 (W 0.00212478) | 0.117807 ± 0.0044675 (W 0.00325068) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.36423 ± 0.00257989 (W 0.0131495) | 4.44112 ± 0.0240295 (W 0.542708) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.37279 ± 0.0127138 (W 0.0114161) | 4.44098 ± 0.00312015 (W 0.464699) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.214034 ± 0.0017445 (W 0.00158) | 0.243303 ± 0.00151245 (W 0.00197216) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.233903 ± 0.00124536 (W 0.00123182) | 0.261591 ± 0.0012094 (W 0.00171709) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.4274 ± 0.0117391 (W 0.00644579) | 4.04439 ± 0.0107861 (W 0.00923045) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.71295 ± 0.0103994 (W 0.00786059) | 4.31065 ± 0.00306101 (W 0.00761762) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.46832 ± 0.00432367 (W 0.00430977) | 1.98286 ± 0.0509893 (W 0.0470943) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.76739 ± 0.00355859 (W 0.00508825) | 2.28041 ± 0.0583898 (W 0.0660468) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.059079 ± 0.000169087 (W 0.000320916) | 0.097597 ± 0.000610246 (W 0.00231397) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.076387 ± 0.000305418 (W 0.000577938) | 0.114577 ± 0.000169903 (W 0.00145281) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.294431 ± 0.00103055 (W 0.00117826) | 0.606792 ± 0.000555657 (W 0.00155606) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.322249 ± 0.0041675 (W 0.00262874) | 0.612711 ± 0.00152804 (W 0.0011354) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.28388 ± 0.0147166 (W 0.00495422) | 7.82708 ± 0.0161924 (W 0.0103942) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.439 ± 0.0152824 (W 0.00777379) | 7.90306 ± 0.0333594 (W 0.017072) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.70971 ± 0.115253 (W 0.0103084) | 18.9398 ± 0.145235 (W 0.0602287) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.54464 ± 0.0325793 (W 0.0119311) | 18.3931 ± 0.0268117 (W 0.0229651) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.255812 ± 0.00247417 (W 0.00205909) | 0.810205 ± 0.00566203 (W 0.00161605) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.259932 ± 0.00341101 (W 0.00142029) | 0.798695 ± 0.00421844 (W 0.00218912) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.397158 ± 0.000703406 (W 0.00163729) | 0.795884 ± 0.00697698 (W 0.00404789) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.54722 ± 0.0112377 (W 0.0132937) | 13.8527 ± 0.0507159 (W 0.0369805) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.08617 ± 0.0119379 (W 0.00895123) | 4.3518 ± 0.00582234 (W 0.171298) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.151165 ± 0.000519711 (W 0.000236333) | 0.282711 ± 0.0030021 (W 0.00687216) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.482415 ± 0.00155902 (W 0.00117819) | 0.94496 ± 0.00700411 (W 0.00572481) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.684998 ± 0.00231813 (W 0.00324602) | 0.97856 ± 0.0233242 (W 0.0303909) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 11.4443 ± 0.0189196 (W 0.0298891) | 19.4953 ± 0.0889932 (W 0.131436) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 14.8945 ± 0.10674 (W 0.0242037) | 20.7225 ± 0.947675 (W 0.504287) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.28978 ± 0.0108116 (W 0.00716409) | 4.72149 ± 0.0731918 (W 0.126423) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.56245 ± 0.0125533 (W 0.00780455) | 5.13623 ± 0.118363 (W 0.121052) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.167704 ± 0.000396725 (W 0.00140865) | 0.31319 ± 0.00493008 (W 0.00581289) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.185184 ± 0.00159088 (W 0.0010004) | 0.340219 ± 0.00220913 (W 0.00304656) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.61068 ± 0.00255998 (W 0.00197833) | 1.14058 ± 0.00376631 (W 0.00372055) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.61042 ± 0.0020334 (W 0.00118657) | 1.13401 ± 0.00378365 (W 0.00422467) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.9282 ± 0.0310003 (W 0.0082697) | 20.5634 ± 0.101262 (W 0.0549741) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.9885 ± 0.100966 (W 0.0104189) | 20.6198 ± 0.0392858 (W 0.0628826) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.9164 ± 0.0376135 (W 0.0152727) | 24.5156 ± 0.0680741 (W 0.0804859) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.9233 ± 0.00792722 (W 0.0182169) | 24.5233 ± 0.033228 (W 0.0554505) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.654262 ± 0.00296958 (W 0.00422083) | 1.17759 ± 0.0124751 (W 0.0057402) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.654529 ± 0.00431148 (W 0.00623358) | 1.17634 ± 0.00611052 (W 0.0033852) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.862383 ± 0.00240159 (W 0.00172299) | 1.44296 ± 0.00684833 (W 0.00280462) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.867662 ± 0.0021445 (W 0.00195681) | 1.44702 ± 0.00967157 (W 0.0059934) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 16.4405 ± 0.00943876 (W 0.0287956) | 28.3809 ± 0.14153 (W 0.130424) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 16.507 ± 0.0347634 (W 0.0278207) | 28.6748 ± 0.120974 (W 0.731614) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 20.7233 ± 1.3171 (W 0.041694) | 32.7705 ± 0.128161 (W 0.196037) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 20.7067 ± 0.0202894 (W 0.0450005) | 33.0345 ± 0.0315672 (W 0.718483) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.923458 ± 0.00134299 (W 0.00355941) | 1.47137 ± 0.0117024 (W 0.00515167) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.932478 ± 0.00779779 (W 0.00449048) | 1.4802 ± 0.00638138 (W 0.00736627) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.096377 ± 0.00131381 (W 0.00106129) | 0.138726 ± 0.00103536 (W 0.00412169) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.096557 ± 0.00224665 (W 0.00102989) | 0.140806 ± 0.00347594 (W 0.00592313) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 5.27455 ± 0.188644 (W 0.1098) | 5.01746 ± 0.0459963 (W 0.541502) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 5.07326 ± 0.0292984 (W 0.0698615) | 4.99507 ± 0.0244452 (W 0.463089) | - | · | - | `*` one row has no measurement here |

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
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `41a404dc419a8332a7adbce11c347efa7b348b0f7ab05300ca04e3c2a16a5007`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-small-mkl-t8-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T002313Z-p276.2-small-mkl-t8-a/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 24 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2934922.451 kHz, median 2970193.0 kHz; max 54.875 °C; observer `8-15`; min_freq_khz 2850000 (18 cell(s), 5104 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (254 sample(s) across 13 cell(s); recorded; run kept).**
</details>

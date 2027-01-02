# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T01:33:04.909847Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.84%, worst 41.38% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 30 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00119 ± 2.51661e-05 (W 2.36685e-05) | 0.00209 ± 7.93725e-05 (W 0.000132443) | 0.00343 ± 8.14453e-05 (W 6.65522e-05) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0025 ± 1.73205e-05 (W 1.17558e-05) | 0.01125 ± 0.000335112 (W 0.00061555) | 0.009339 ± 5.61278e-05 (W 5.92647e-05) | 🔵 colmat 4.50× faster than `faer` | 🔵 colmat 3.74× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00602 ± 4.20357e-05 (W 2.75899e-05) | 0.037889 ± 0.00879088 (W 0.000924845) | 0.01447 ± 3.51188e-05 (W 5.7483e-05) | 🔵 colmat 6.29× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.014189 ± 5.83124e-05 (W 5.41784e-05) | 0.049478 ± 0.0024727 (W 0.00383019) | 0.036969 ± 0.000330807 (W 0.000207605) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042439 ± 0.000218175 (W 0.000156765) | 0.076547 ± 0.001455 (W 0.0123281) | 0.091097 ± 0.000294845 (W 0.000256184) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097867 ± 0.000614898 (W 0.000280749) | 0.114407 ± 0.00386508 (W 0.0148987) | 0.230753 ± 0.000932583 (W 0.00102545) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.90 of the difference) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.324738 ± 0.00853365 (W 0.00127328) | 0.32992 ± 0.00169836 (W 0.0035425) | 0.669259 ± 0.00147963 (W 0.00182158) | · | 🔵 colmat 2.06× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.783905 ± 0.00104024 (W 0.00333766) | 0.781655 ± 0.00276482 (W 0.00386734) | 2.1515 ± 0.143235 (W 0.00360425) | · | 🔵 colmat 2.74× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.60513 ± 0.00533727 (W 0.00536206) | 2.60576 ± 0.00564937 (W 0.00574339) | 5.14715 ± 0.0114168 (W 0.0172314) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133456 ± 0.000850176 (W 0.000445826) | 0.187354 ± 0.000445009 (W 0.000425757) | 0.254231 ± 0.000603614 (W 0.00120237) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.145435 ± 0.00131245 (W 0.00958701) | 0.210234 ± 0.000930394 (W 0.00116522) | 0.3361 ± 0.000669801 (W 0.00137246) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.100267 ± 0.00021 (W 0.000405956) | 0.121436 ± 0.000434646 (W 0.000936328) | 0.258381 ± 0.00194025 (W 0.00131916) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107046 ± 0.000448003 (W 0.000449311) | 0.119356 ± 0.00067883 (W 0.00170802) | 0.226783 ± 0.000630582 (W 0.00113868) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00119 ± 5.7735e-06 (W 1.41421e-05) | 0.00214 ± 2.88675e-05 (W 0.000108766) | 0.00349 ± 3.51188e-05 (W 8.01873e-05) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.93× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00252 ± 2.64575e-05 (W 2.28035e-05) | 0.010899 ± 8.75043e-05 (W 0.000531403) | 0.00932 ± 2.64575e-05 (W 8.61876e-05) | 🔵 colmat 4.33× faster than `faer` | 🔵 colmat 3.70× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00596 ± 6.1101e-05 (W 3.31994e-05) | 0.038258 ± 5.63057e-05 (W 0.00722428) | 0.01438 ± 7.57188e-05 (W 0.000121837) | 🔵 colmat 6.42× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.014139 ± 2.58908e-05 (W 9.37139e-05) | 0.044959 ± 0.00494017 (W 0.00817989) | 0.036959 ± 9.16515e-05 (W 0.000280787) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042219 ± 2.51064e-05 (W 0.000107402) | 0.076668 ± 0.000742294 (W 0.00252502) | 0.090787 ± 0.000184752 (W 0.000213705) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.098216 ± 0.000528041 (W 0.000121532) | 0.125276 ± 0.00864078 (W 0.0120923) | 0.231642 ± 0.000302755 (W 0.00146315) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.321209 ± 0.00711736 (W 0.00079989) | 0.32923 ± 0.000482691 (W 0.0027947) | 0.667349 ± 0.00230812 (W 0.00225457) | · | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.783766 ± 0.00171883 (W 0.00172544) | 0.780236 ± 0.00223905 (W 0.00173021) | 2.40812 ± 0.167596 (W 0.00414821) | · | 🔵 colmat 3.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.61325 ± 0.00342664 (W 0.0107803) | 2.60471 ± 0.00586827 (W 0.00696403) | 5.137 ± 0.00801645 (W 0.00715203) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096387 ± 0.00046694 (W 0.000394043) | 0.405127 ± 0.00119274 (W 0.00425592) | 0.399348 ± 0.00290822 (W 0.0014724) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 4.14× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.146345 ± 0.00996815 (W 0.0115283) | 0.184975 ± 0.00125507 (W 0.00113508) | 0.339999 ± 0.00139518 (W 0.00103032) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106496 ± 0.000449641 (W 0.000300466) | 0.119247 ± 0.000543789 (W 0.00114199) | 0.228253 ± 0.00122586 (W 0.00102943) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100027 ± 0.000605723 (W 0.000405042) | 0.122176 ± 0.00086341 (W 0.000695885) | 0.260072 ± 0.000257099 (W 0.00116395) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 3.4641e-05 (W 1.84445e-05) | 0.00324 ± 0 (W 3.52023e-05) | 0.009289 ± 8.45596e-05 (W 0.000135249) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 5.73× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00711 ± 4.58258e-05 (W 2.19818e-05) | 0.01989 ± 0.000679883 (W 0.00136147) | 0.023789 ± 0.000191572 (W 0.000383714) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 3.35× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02083 ± 6.03352e-05 (W 5.35742e-05) | 0.041009 ± 0.000368963 (W 0.00309039) | 0.065698 ± 0.000257747 (W 0.000957262) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047549 ± 0.000106927 (W 3.3709e-05) | 0.066138 ± 0.0011185 (W 0.0025753) | 0.156135 ± 0.00103655 (W 0.00160984) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.156495 ± 0.000230651 (W 0.000471572) | 0.159855 ± 0.000697878 (W 0.00119383) | 0.497934 ± 0.00214281 (W 0.00429089) | · | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.372018 ± 0.0064648 (W 0.00143491) | 0.382408 ± 0.00020664 (W 0.00186396) | 1.21666 ± 0.00126727 (W 0.00729352) | · | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23561 ± 0.00170071 (W 0.00198739) | 1.23426 ± 0.000189801 (W 0.001825) | 3.83751 ± 0.00543756 (W 0.0103496) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92705 ± 0.0032853 (W 0.00633033) | 2.914 ± 0.00320565 (W 0.00240329) | 9.20808 ± 0.0417735 (W 0.0256521) | · | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.99535 ± 0.0188352 (W 0.010447) | 9.94698 ± 0.0197486 (W 0.0062033) | 30.7099 ± 0.00556556 (W 0.0269402) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.390128 ± 0.00445005 (W 0.0016934) | 0.558232 ± 0.000998133 (W 0.00144784) | 1.23711 ± 0.00228758 (W 0.00376715) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.411197 ± 0.001535 (W 0.00281061) | 0.490904 ± 0.00247447 (W 0.00620043) | 1.35785 ± 0.00841144 (W 0.00157283) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.376438 ± 0.00107084 (W 0.00152295) | 0.404307 ± 0.00565183 (W 0.00518513) | 1.36406 ± 0.00197953 (W 0.00148061) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 3.62× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.383118 ± 0.00173997 (W 0.0013168) | 0.397258 ± 0.00160992 (W 0.00147464) | 1.29222 ± 0.00555058 (W 0.00815106) | · | 🔵 colmat 3.37× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00166 ± 1.73205e-05 (W 1.84445e-05) | 0.00325 ± 1.18462e-05 (W 4.08656e-05) | 0.0094 ± 3.49333e-05 (W 0.000105452) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 5.66× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00703 ± 7.3146e-05 (W 3.24238e-05) | 0.0191 ± 0.00122878 (W 0.00224498) | 0.023599 ± 3.78594e-05 (W 0.000408975) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020829 ± 7.81025e-05 (W 4.58607e-05) | 0.041629 ± 0.000635128 (W 0.00214233) | 0.065668 ± 0.000221886 (W 0.000823013) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047549 ± 0.000120625 (W 6.79507e-05) | 0.066028 ± 0.00146164 (W 0.00477765) | 0.156495 ± 0.000504777 (W 0.00195454) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.157125 ± 0.000444946 (W 0.000709056) | 0.160075 ± 0.000591946 (W 0.00110078) | 0.497744 ± 0.000729589 (W 0.00391531) | · | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.380538 ± 0.00389405 (W 0.00129599) | 0.383108 ± 0.000410406 (W 0.00130665) | 1.20098 ± 0.00414277 (W 0.00593072) | · | 🔵 colmat 3.16× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23807 ± 0.00207474 (W 0.00277957) | 1.23612 ± 0.00186194 (W 0.00408923) | 3.83659 ± 0.00648071 (W 0.0161126) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92066 ± 0.00575555 (W 0.00502559) | 2.91782 ± 0.00688834 (W 0.00482878) | 9.11836 ± 0.00654052 (W 0.0198488) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.99984 ± 0.00748315 (W 0.0080338) | 9.99042 ± 0.0453611 (W 0.00688092) | 30.6817 ± 0.0163271 (W 0.0457641) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345499 ± 0.000393743 (W 0.00120321) | 0.989639 ± 0.00371004 (W 0.00438889) | 6.68104 ± 0.0737765 (W 0.0036316) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 19.34× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.412437 ± 0.0014223 (W 0.00306111) | 0.462486 ± 0.00136402 (W 0.00234504) | 1.35649 ± 0.00321526 (W 0.0056166) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.383118 ± 0.000728858 (W 0.00250756) | 0.396168 ± 0.00265859 (W 0.00114358) | 1.23996 ± 0.015177 (W 0.00667491) | · | 🔵 colmat 3.24× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376838 ± 0.00101904 (W 0.00181927) | 0.405008 ± 0.0015096 (W 0.00451001) | 1.37097 ± 0.00153432 (W 0.00303552) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 3.64× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 3.1305e-05) | 0.00167 ± 6.37992e-05 (W 0.000112827) | 0.00237 ± 0.000165025 (W 6.43288e-05) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 3.82× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.001769 ± 5.7735e-05 (W 3.48023e-05) | 0.00582 ± 0.000346569 (W 0.000897536) | 0.0057 ± 7.23418e-05 (W 7.22302e-05) | 🔵 colmat 3.29× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003449 ± 6.97878e-05 (W 2.18678e-05) | 0.01909 ± 1.95021e-05 (W 0.000572085) | 0.01044 ± 7.54983e-05 (W 0.000148571) | 🔵 colmat 5.53× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00677 ± 5.1316e-05 (W 4.18115e-05) | 0.044828 ± 0.000690406 (W 0.00420028) | 0.02431 ± 0.000187804 (W 0.000265605) | 🔵 colmat 6.62× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021369 ± 5.1316e-05 (W 3.70567e-05) | 0.115816 ± 0.0259166 (W 0.0203312) | 0.066608 ± 5.50757e-05 (W 0.0011028) | 🔵 colmat 5.42× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051028 ± 0.000127123 (W 0.00026782) | 0.127266 ± 0.00773902 (W 0.0145624) | 0.171035 ± 0.00105683 (W 0.000966241) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 3.35× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158365 ± 0.000350761 (W 0.0008003) | 0.229433 ± 0.00329442 (W 0.00606718) | 0.499165 ± 0.000757166 (W 0.00455357) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.373268 ± 0.000121244 (W 0.001257) | 0.451316 ± 0.00365299 (W 0.0206089) | 1.22199 ± 0.00121196 (W 0.00251631) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29757 ± 0.00348469 (W 0.00388202) | 1.2955 ± 0.00659778 (W 0.00717236) | 3.84104 ± 0.00334563 (W 0.00801612) | · | 🔵 colmat 2.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064268 ± 0.000474377 (W 0.000213073) | 0.178905 ± 0.000188725 (W 0.00111378) | 0.175535 ± 0.00244396 (W 0.000876656) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.049939 ± 0.000387888 (W 0.000132929) | 0.085617 ± 0.000402095 (W 0.00150488) | 0.156245 ± 0.00149038 (W 0.000739529) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.048308 ± 8.41249e-05 (W 0.000143583) | 0.060889 ± 0.000986406 (W 0.000870678) | 0.242992 ± 0.000617117 (W 0.00139369) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 5.03× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.054199 ± 0.0015694 (W 0.000163156) | 0.066418 ± 0.00121167 (W 0.001347) | 0.181214 ± 0.00480767 (W 0.00156267) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 3.39116e-05) | 0.00173 ± 6.02771e-05 (W 0.000148896) | 0.00236 ± 0.000105987 (W 0.000125976) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 3.81× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00172 ± 6.50641e-05 (W 2.19363e-05) | 0.00546 ± 0.000458839 (W 0.000534902) | 0.005649 ± 4.57202e-05 (W 0.000111334) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00333 ± 3.60555e-05 (W 2.50998e-05) | 0.019129 ± 0.000238607 (W 0.000763867) | 0.01038 ± 0.000112947 (W 0.000103635) | 🔵 colmat 5.74× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0068 ± 9.50438e-05 (W 6.09278e-05) | 0.043478 ± 0.0045152 (W 0.00503829) | 0.024169 ± 0.000112398 (W 0.000322646) | 🔵 colmat 6.39× faster than `faer` | 🔵 colmat 3.55× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02132 ± 2.60832e-05 (W 2.40042e-05) | 0.115046 ± 0.000603197 (W 0.0243089) | 0.066698 ± 0.000894371 (W 0.000639117) | 🔵 colmat 5.40× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.050929 ± 0.000284488 (W 0.000156328) | 0.120166 ± 0.00975107 (W 0.0122046) | 0.171454 ± 0.000918884 (W 0.00264409) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158735 ± 0.000464794 (W 0.00143315) | 0.229213 ± 0.00203205 (W 0.00221201) | 0.497774 ± 0.000447921 (W 0.00232324) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.371478 ± 0.00136826 (W 0.00157345) | 0.446936 ± 0.0101173 (W 0.0117845) | 1.2157 ± 0.00141231 (W 0.00382036) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29554 ± 0.00131522 (W 0.00701169) | 1.29538 ± 0.00391902 (W 0.00680701) | 3.8379 ± 0.00759266 (W 0.00654897) | · | 🔵 colmat 2.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084837 ± 0.000319427 (W 0.00101795) | 0.243113 ± 0.00183534 (W 0.00149956) | 0.497405 ± 0.0139857 (W 0.00116529) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 5.86× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.057798 ± 0.000485386 (W 0.000240209) | 0.066988 ± 0.000823731 (W 0.000470393) | 0.221993 ± 0.00589494 (W 0.0147223) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.84× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.052378 ± 0.000222711 (W 0.000105214) | 0.066188 ± 0.000599083 (W 0.00112244) | 0.181644 ± 0.0035216 (W 0.00126561) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048428 ± 2.6839e-05 (W 6.72309e-05) | 0.060929 ± 0.000179101 (W 0.000674848) | 0.242502 ± 0.000861239 (W 0.00161507) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 5.01× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00173 ± 3.05505e-05 (W 2.56944e-05) | 0.00273 ± 5.7735e-05 (W 0.000113036) | 0.00359 ± 2.51661e-05 (W 0.000131401) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00378 ± 8.14453e-05 (W 3.16228e-05) | 0.01308 ± 4.89932e-05 (W 0.000954824) | 0.01282 ± 0.00010504 (W 0.000176916) | 🔵 colmat 3.46× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0107 ± 4e-05 (W 3.70176e-05) | 0.042779 ± 9.29157e-05 (W 0.00203862) | 0.033419 ± 0.000310859 (W 0.000573671) | 🔵 colmat 4.00× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025369 ± 6.37992e-05 (W 4.17397e-05) | 0.052539 ± 0.00285519 (W 0.00758615) | 0.085527 ± 0.000906973 (W 0.00132939) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077958 ± 0.00011537 (W 0.000803028) | 0.112227 ± 0.00173903 (W 0.00236512) | 0.246492 ± 0.00222374 (W 0.0031639) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.184274 ± 0.000572975 (W 0.0010052) | 0.213044 ± 0.000158925 (W 0.00177149) | 0.601591 ± 0.00128503 (W 0.00222668) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.61645 ± 0.000674559 (W 0.00144376) | 0.617431 ± 0.000987435 (W 0.00287747) | 1.92791 ± 0.00672318 (W 0.0114978) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.47863 ± 0.00140146 (W 0.00400071) | 1.48088 ± 0.00178603 (W 0.00327917) | 4.74534 ± 0.024305 (W 0.00733949) | · | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.9601 ± 0.00546802 (W 0.00685023) | 4.94256 ± 0.00124518 (W 0.00603554) | 15.1828 ± 0.00514014 (W 0.0265705) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209564 ± 0.000854712 (W 0.000780978) | 0.283191 ± 0.0016875 (W 0.00162388) | 0.595431 ± 0.000883195 (W 0.00190484) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.207344 ± 0.000590452 (W 0.00153423) | 0.263582 ± 0.00134675 (W 0.00973104) | 0.682499 ± 0.000765435 (W 0.0016404) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.195924 ± 0.00214893 (W 0.000997053) | 0.216304 ± 0.00176554 (W 0.00227565) | 0.683638 ± 0.00202526 (W 0.0011994) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.49× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193244 ± 0.000951273 (W 0.000950716) | 0.203944 ± 0.000914489 (W 0.00164531) | 0.61538 ± 0.00171432 (W 0.00451963) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00139 ± 3.21455e-05 (W 2.48998e-05) | 0.0028 ± 3.45977e-05 (W 0.000147648) | 0.003659 ± 3.76431e-05 (W 9.78938e-05) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00385 ± 2.88675e-05 (W 2.7225e-05) | 0.01339 ± 0.000188221 (W 0.000793315) | 0.012749 ± 7.16961e-05 (W 0.000123808) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01071 ± 5.68624e-05 (W 4.20143e-05) | 0.042728 ± 0.000195492 (W 0.00935632) | 0.033669 ± 0.00025482 (W 0.000474194) | 🔵 colmat 3.99× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02531 ± 7.55006e-05 (W 6.66723e-05) | 0.054418 ± 0.00596659 (W 0.00683096) | 0.085877 ± 0.000725443 (W 0.00102871) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078018 ± 7.68136e-05 (W 0.000922993) | 0.110267 ± 0.000399438 (W 0.00246703) | 0.250663 ± 0.0030618 (W 0.00335061) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.184144 ± 0.00121512 (W 0.000797088) | 0.211034 ± 0.001587 (W 0.0060604) | 0.598961 ± 0.00111635 (W 0.00231957) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.61658 ± 0.00118889 (W 0.00137598) | 0.61775 ± 0.0006995 (W 0.00133422) | 1.92639 ± 0.00602229 (W 0.00811751) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.48007 ± 0.00252276 (W 0.00420886) | 1.47779 ± 0.00176726 (W 0.00343443) | 4.69533 ± 0.0221323 (W 0.0129225) | · | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.95963 ± 0.00709247 (W 0.00642658) | 4.93609 ± 0.00520039 (W 0.00284111) | 15.1794 ± 0.0150133 (W 0.0162886) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.203493 ± 0.00548235 (W 0.000799354) | 0.514414 ± 0.00368077 (W 0.00294995) | 0.974739 ± 0.00215982 (W 0.00246145) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 4.79× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.204853 ± 0.000470369 (W 0.0017706) | 0.232833 ± 0.000564054 (W 0.00334912) | 0.673639 ± 0.00057655 (W 0.00199516) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.193814 ± 0.00116423 (W 0.00109497) | 0.204363 ± 0.000350172 (W 0.00162464) | 0.61328 ± 0.0010159 (W 0.00485152) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.199104 ± 0.00173581 (W 0.000948509) | 0.215973 ± 0.00130009 (W 0.00161955) | 0.680778 ± 0.000886956 (W 0.00257221) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `b03651e2f9b310bfa3c4a0ea453de544ad9d5ce18c7f91307d22650c80f7e781`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-mkl-4t --job-id 10947 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T012646Z-p281.6-after-colmat-kernels-mkl-4t/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2954170.033 kHz, median 2967247.0 kHz; max 44.875 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1200 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (27 sample(s) across 6 cell(s); recorded; run kept).**
</details>

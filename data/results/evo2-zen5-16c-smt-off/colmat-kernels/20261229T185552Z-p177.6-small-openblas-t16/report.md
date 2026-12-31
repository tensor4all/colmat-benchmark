# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-29T19:23:27.965332Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.60%, worst 631.22% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 223 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 1.23%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00146 ± 1.52753e-05 (W 1.09545e-05) | 0.00509 ± 0.000209572 (W 0.000485713) | 0.00078 ± 1.52753e-05 (W 2.91548e-05) | 🔵 colmat 3.49× faster than `faer` | 🔴 colmat 1.87× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00332 ± 0.000136163 (W 0.000452454) | 0.006549 ± 5.74485e-05 (W 0.000617447) | 0.00578 ± 1e-05 (W 2.57915e-05) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00603 ± 6.96443e-05 (W 0.000188131) | 0.0107 ± 0.000540617 (W 0.000663482) | 0.019369 ± 8.75043e-05 (W 3.68822e-05) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00826 ± 0.000287664 (W 0.000283534) | 0.01524 ± 0.000355697 (W 0.000685856) | 0.01196 ± 0.000130193 (W 0.000119584) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01582 ± 0.000245439 (W 0.000302659) | 0.021659 ± 0.0789301 (W 0.000383041) | 0.029129 ± 0.000295014 (W 0.00032117) | · | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030779 ± 0.000163707 (W 0.000294534) | 0.344709 ± 0.00332992 (W 0.00383175) | 0.048388 ± 0.000503061 (W 0.000344808) | 🔵 colmat 11.20× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.089487 ± 0.000482183 (W 0.000230658) | 0.487685 ± 0.00202314 (W 0.00545682) | 0.129216 ± 9.29157e-05 (W 0.00120218) | 🔵 colmat 5.45× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.483565 ± 0.00209331 (W 0.0046004) | 0.794204 ± 0.00641717 (W 0.0299783) | 0.285801 ± 0.000550727 (W 0.00119454) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.69× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.37697 ± 0.0107098 (W 0.035846) | 1.93685 ± 0.00718009 (W 0.0680098) | 0.816274 ± 0.00250393 (W 0.00168811) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.69× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037508 ± 0.000496465 (W 0.000552971) | 0.207663 ± 0.00151644 (W 0.00319543) | 0.126336 ± 0.000555908 (W 0.00067353) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.072187 ± 0.000119151 (W 0.000982003) | 0.150385 ± 0.00253598 (W 0.00645605) | 0.075617 ± 0.000473878 (W 0.00534175) | 🔵 colmat 2.08× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.038708 ± 0.000326241 (W 0.00069267) | 0.158924 ± 0.0016699 (W 0.0150499) | 0.057168 ± 0.000285715 (W 0.00037186) | 🔵 colmat 4.11× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035949 ± 0.00166934 (W 0.00229855) | 0.049028 ± 0.001133 (W 0.00216368) | 0.065978 ± 0.000234379 (W 0.000543065) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00145 ± 2.08167e-05 (W 1.81659e-05) | 0.00486 ± 0.000352467 (W 0.000307831) | 0.00077 ± 1.1547e-05 (W 2.23607e-05) | 🔵 colmat 3.35× faster than `faer` | 🔴 colmat 1.88× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00317 ± 2.64575e-05 (W 1.92354e-05) | 0.00677 ± 0.0001 (W 0.000346754) | 0.00574 ± 1.53948e-05 (W 2.51635e-05) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00582 ± 0.000274651 (W 0.000189156) | 0.01215 ± 0.000358097 (W 0.000544219) | 0.019229 ± 0.000100732 (W 3.32911e-05) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00801 ± 7.99396e-05 (W 0.000120828) | 0.015269 ± 0.000571679 (W 0.000376722) | 0.012059 ± 0.000105357 (W 0.000127414) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015249 ± 0.000369639 (W 0.000238393) | 0.02131 ± 0.000105025 (W 0.000356941) | 0.029269 ± 7.02377e-05 (W 0.000309241) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030429 ± 0.000112694 (W 0.000264707) | 0.343609 ± 0.000995148 (W 0.00339432) | 0.048219 ± 0.00175319 (W 0.000329879) | 🔵 colmat 11.29× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.087048 ± 0.000636459 (W 0.000346337) | 0.487234 ± 0.00202142 (W 0.00477768) | 0.128675 ± 0.000418314 (W 0.00105084) | 🔵 colmat 5.60× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.487184 ± 0.00499472 (W 0.00544726) | 0.793004 ± 0.00440114 (W 0.0346173) | 0.284771 ± 0.000890842 (W 0.000733846) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.71× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.37632 ± 0.0319858 (W 0.0421608) | 1.9153 ± 0.0379868 (W 0.14617) | 0.816625 ± 0.00155277 (W 0.00369012) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.69× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.029409 ± 0.000355949 (W 0.000403336) | 0.079107 ± 0.0034684 (W 0.00332084) | 0.061588 ± 0.000733008 (W 0.000586097) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.075278 ± 0.00102898 (W 0.00183593) | 0.197553 ± 0.0037891 (W 0.0166451) | 0.118026 ± 0.0057257 (W 0.00381583) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.035509 ± 0.000847604 (W 0.00133664) | 0.048389 ± 0.00177598 (W 0.00123746) | 0.065638 ± 4.04145e-05 (W 0.000679302) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038779 ± 0.000234307 (W 0.000326821) | 0.159605 ± 0.00097674 (W 0.00386966) | 0.056828 ± 0.000112429 (W 0.000322676) | 🔵 colmat 4.12× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002229 ± 6.09945e-05 (W 2.96648e-05) | 0.00327 ± 1.73205e-05 (W 2.48998e-05) | 0.0046 ± 1.1547e-05 (W 1.88468e-05) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00589 ± 0.000207767 (W 0.000154403) | 0.01219 ± 2e-05 (W 0.000482083) | 0.010339 ± 0.000162891 (W 9.2964e-05) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00928 ± 0.000103523 (W 0.000158796) | 0.01735 ± 0.000424347 (W 0.00093617) | 0.022169 ± 7.37111e-05 (W 9.26995e-05) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016539 ± 2.02567e-05 (W 0.00027452) | 0.022189 ± 0.000297377 (W 0.000406972) | 0.036959 ± 0.000110604 (W 0.000105277) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045208 ± 0.000115544 (W 0.000292362) | 0.057368 ± 0.000716194 (W 0.000827845) | 0.072238 ± 9.71253e-05 (W 0.000358087) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.099767 ± 0.000248261 (W 0.00025303) | 0.400007 ± 0.00176352 (W 0.0151956) | 0.152075 ± 0.000102031 (W 0.00104606) | 🔵 colmat 4.01× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.660579 ± 0.00107083 (W 0.0235698) | 0.92792 ± 0.00557298 (W 0.0299835) | 0.458085 ± 0.000565913 (W 0.0118142) | 🔵 colmat 1.40× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.16592 ± 0.00126794 (W 0.0100622) | 1.28128 ± 0.0967479 (W 0.125212) | 1.04961 ± 0.0459795 (W 0.0337052) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.11× slower than `lapack-openblas` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.23511 ± 0.0229913 (W 0.283764) | 3.12751 ± 0.0486848 (W 0.0740541) | 3.31999 ± 0.0213237 (W 0.00505277) | · | · |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.113056 ± 0.00241945 (W 0.000378495) | 0.3112 ± 0.00169237 (W 0.00263176) | 0.376828 ± 0.0751607 (W 0.00179632) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.138776 ± 0.000285196 (W 0.00151387) | 0.269432 ± 0.000647019 (W 0.00384356) | 0.263282 ± 0.00273128 (W 0.00268911) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.099817 ± 0.000599694 (W 0.000617108) | 0.254292 ± 0.00781182 (W 0.0124311) | 0.177314 ± 0.000577437 (W 0.00121847) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100977 ± 0.000150865 (W 0.000698119) | 0.115936 ± 0.00245619 (W 0.00229528) | 0.198665 ± 0.00192348 (W 0.00308525) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00224 ± 8.5049e-05 (W 0.000198301) | 0.00326 ± 2.02567e-05 (W 3.3663e-05) | 0.004579 ± 1.00167e-05 (W 2.47629e-05) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00626 ± 4.04145e-05 (W 7.06909e-05) | 0.012519 ± 0.000279244 (W 0.000541486) | 0.010359 ± 7.64875e-05 (W 0.000145682) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00921 ± 0.000215917 (W 0.000203323) | 0.01805 ± 0.000531809 (W 0.000589542) | 0.02202 ± 8.937e-05 (W 0.000125353) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0162 ± 0.000159155 (W 0.000177824) | 0.021979 ± 0.000205264 (W 0.000339808) | 0.036929 ± 5.68624e-05 (W 0.000186837) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043729 ± 0.000207558 (W 0.000219259) | 0.057498 ± 0.000527857 (W 0.00128368) | 0.072848 ± 0.000181678 (W 0.000537879) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.099517 ± 0.000477109 (W 0.00020879) | 0.400697 ± 0.00649856 (W 0.0229942) | 0.152635 ± 0.000391915 (W 0.00142697) | 🔵 colmat 4.03× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.65593 ± 0.00370332 (W 0.00488175) | 0.935399 ± 0.00144142 (W 0.0903672) | 0.456546 ± 0.00190499 (W 0.00189924) | 🔵 colmat 1.43× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.16802 ± 0.0157483 (W 0.0100481) | 1.15654 ± 0.14918 (W 0.100573) | 1.05104 ± 0.00120142 (W 0.00112789) | · | 🔴 colmat 1.11× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.09561 ± 0.00246867 (W 0.0490417) | 3.17045 ± 0.0583685 (W 0.0600923) | 3.33038 ± 0.0169197 (W 0.00536154) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102326 ± 0.000806083 (W 0.000590453) | 1.99228 ± 0.0545401 (W 0.0822779) | 0.186334 ± 0.00228 (W 0.00295829) | 🔵 colmat 19.47× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.148385 ± 0.000748223 (W 0.00196653) | 0.333 ± 0.0032233 (W 0.0130662) | 0.325099 ± 0.00864101 (W 0.0141473) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100927 ± 0.000543139 (W 0.00041691) | 0.120596 ± 0.00205695 (W 0.00323955) | 0.200694 ± 0.00202478 (W 0.00186962) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099207 ± 0.000415812 (W 0.000955495) | 0.262652 ± 0.00967031 (W 0.00624422) | 0.177385 ± 0.000678115 (W 0.000797922) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1.52753e-05 (W 2.94958e-05) | 0.00521 ± 0.000336601 (W 0.000419166) | 0.00044 ± 1.52753e-05 (W 2.07364e-05) | 🔵 colmat 8.27× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00236 ± 2.88675e-05 (W 0.000119666) | 0.00509 ± 0.000299712 (W 0.000394652) | 0.0029 ± 1.52753e-05 (W 2.60768e-05) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00447 ± 4.3589e-05 (W 4.0289e-05) | 0.0073 ± 0.000432936 (W 0.0005685) | 0.009569 ± 1.76163e-05 (W 3.99024e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00725 ± 0.000118745 (W 0.000165753) | 0.01024 ± 0.000116762 (W 0.000473726) | 0.00666 ± 5.50757e-05 (W 6.96656e-05) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00907 ± 5.91636e-05 (W 0.000170705) | 0.01999 ± 0.000641452 (W 0.000524394) | 0.017189 ± 0.000425088 (W 0.000541143) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.018919 ± 0.000223681 (W 0.000178475) | 0.395437 ± 0.00138799 (W 0.0107016) | 0.026909 ± 0.000501658 (W 0.000318826) | 🔵 colmat 20.90× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045999 ± 0.00017407 (W 0.000266618) | 0.64015 ± 0.00215756 (W 0.00778185) | 0.062028 ± 0.000411015 (W 0.000466938) | 🔵 colmat 13.92× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.105707 ± 0.000935222 (W 0.000300992) | 0.780984 ± 0.0231636 (W 0.189048) | 0.132795 ± 0.0637496 (W 0.00288356) | 🔵 colmat 7.39× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.676119 ± 0.003603 (W 0.00782093) | 1.15384 ± 0.00254762 (W 0.00491551) | 0.375798 ± 0.00161729 (W 0.00390531) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.80× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.032169 ± 0.000518588 (W 0.00356991) | 0.200103 ± 0.00136048 (W 0.00380735) | 0.064798 ± 0.000754785 (W 0.00080887) | 🔵 colmat 6.22× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.053308 ± 0.00035 (W 0.000251058) | 0.082777 ± 0.00213566 (W 0.00292552) | 0.054768 ± 0.000160416 (W 0.000475573) | 🔵 colmat 1.55× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.01964 ± 0.000543517 (W 0.000755422) | 0.082817 ± 0.000761774 (W 0.00137069) | 0.030119 ± 7.63763e-05 (W 0.000209093) | 🔵 colmat 4.22× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02369 ± 0.000440133 (W 0.00040292) | 0.028329 ± 0.00123286 (W 0.00183158) | 0.052538 ± 0.000190308 (W 0.0017135) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.1547e-05 (W 3.63318e-05) | 0.0051 ± 0.00019975 (W 0.000409422) | 0.00045 ± 1.1547e-05 (W 1.14018e-05) | 🔵 colmat 7.97× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00242 ± 2e-05 (W 0.000100594) | 0.0053 ± 1.1547e-05 (W 0.000510522) | 0.00288 ± 5.7735e-06 (W 3.1132e-05) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00328 ± 8.0829e-05 (W 4.09878e-05) | 0.00656 ± 0.000558301 (W 0.000443092) | 0.009549 ± 3.23574e-05 (W 3.52605e-05) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0061 ± 9.50438e-05 (W 0.000182283) | 0.01052 ± 0.000806387 (W 0.000600799) | 0.006549 ± 9.34719e-05 (W 9.01843e-05) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00936 ± 0.000147649 (W 0.000147574) | 0.02024 ± 0.000575007 (W 0.000526952) | 0.01715 ± 0.000311352 (W 0.000373586) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01703 ± 0.000119081 (W 0.000218743) | 0.393208 ± 0.00129269 (W 0.00874658) | 0.026979 ± 0.000370045 (W 0.000257041) | 🔵 colmat 23.09× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044689 ± 4.14769e-05 (W 0.000259735) | 0.63998 ± 0.00303925 (W 0.039406) | 0.062188 ± 0.000866391 (W 0.000344267) | 🔵 colmat 14.32× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.105207 ± 0.000536554 (W 0.000298026) | 0.791005 ± 0.0277771 (W 0.159233) | 0.134625 ± 0.000202411 (W 0.00143331) | 🔵 colmat 7.52× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.673838 ± 0.00174981 (W 0.00799123) | 1.15506 ± 0.00185646 (W 0.00952514) | 0.374568 ± 0.00217808 (W 0.00177756) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.80× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02858 ± 0.000443092 (W 0.000239274) | 0.509665 ± 0.027466 (W 0.029309) | 0.033279 ± 0.000447921 (W 0.000556507) | 🔵 colmat 17.83× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.058038 ± 0.00281924 (W 0.000246327) | 0.070668 ± 0.000528425 (W 0.00845198) | 0.102517 ± 0.000953799 (W 0.0139826) | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.67 of the difference) | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.023479 ± 0.00023499 (W 0.000514721) | 0.027799 ± 0.00130967 (W 0.0009999) | 0.051868 ± 0.00160421 (W 0.00208644) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.019589 ± 0.000528296 (W 0.000770116) | 0.083927 ± 0.000256379 (W 0.00147833) | 0.030099 ± 0.000160935 (W 0.00119238) | 🔵 colmat 4.28× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00208 ± 2.3094e-05 (W 0.000596967) | 0.00539 ± 0.00023029 (W 0.000427231) | 0.00227 ± 1e-05 (W 1.93959e-05) | 🔵 colmat 2.59× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00482 ± 3.78594e-05 (W 4.32458e-05) | 0.0092 ± 9.29157e-05 (W 0.000404242) | 0.00547 ± 6.55744e-05 (W 0.000156218) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00967 ± 0.000106927 (W 0.000171561) | 0.016919 ± 0.000361838 (W 0.000458449) | 0.010369 ± 0.000118196 (W 0.00010602) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01068 ± 0.000141539 (W 0.000141821) | 0.02104 ± 0.000121355 (W 0.000454143) | 0.0168 ± 7.37111e-05 (W 0.000130764) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024419 ± 0.000215005 (W 0.000152972) | 0.030859 ± 0.000357911 (W 0.000560295) | 0.035979 ± 0.000285365 (W 0.000294364) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051979 ± 7.68136e-05 (W 0.000316338) | 0.355159 ± 0.00187095 (W 0.0064043) | 0.066208 ± 0.000351615 (W 0.0005856) | 🔵 colmat 6.83× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.161895 ± 0.00107882 (W 0.000700574) | 0.551123 ± 0.000430171 (W 0.00261032) | 0.193884 ± 0.000411015 (W 0.00131616) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.667796 ± 0.000411209 (W 0.00434503) | 0.966919 ± 0.00820346 (W 0.0388283) | 0.491664 ± 0.00160802 (W 0.00219588) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.95212 ± 0.00260302 (W 0.20676) | 2.51133 ± 0.011699 (W 0.0107126) | 1.35715 ± 0.00880057 (W 0.00337866) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064468 ± 0.000305123 (W 0.000420987) | 0.30909 ± 0.00225306 (W 0.00409364) | 0.159655 ± 0.000497896 (W 0.0011126) | 🔵 colmat 4.79× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.072718 ± 0.000332591 (W 0.00194671) | 0.153485 ± 0.00331791 (W 0.0054573) | 0.133815 ± 0.000980396 (W 0.00120164) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.053728 ± 0.000329212 (W 0.000245418) | 0.175675 ± 0.0174136 (W 0.0153244) | 0.084387 ± 0.000342394 (W 0.000390896) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052788 ± 0.0549793 (W 0.0011035) | 0.065888 ± 0.00182601 (W 0.00107271) | 0.105997 ± 0.0018536 (W 0.00246957) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00175 ± 4.30155e-05 (W 0.000192754) | 0.00517 ± 0.000255148 (W 0.000345228) | 0.002259 ± 1.12694e-05 (W 2.70777e-05) | 🔵 colmat 2.95× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003769 ± 2.5632e-05 (W 0.000341351) | 0.0096 ± 8.3865e-05 (W 0.000611082) | 0.00544 ± 2.58908e-05 (W 0.000225322) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00711 ± 0.000181348 (W 0.000155904) | 0.016659 ± 0.000394293 (W 0.00057188) | 0.01021 ± 3.21455e-05 (W 7.55659e-05) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01039 ± 0.000237978 (W 0.000217406) | 0.02143 ± 0.000210761 (W 0.000588266) | 0.016809 ± 4.0501e-05 (W 0.000100897) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023769 ± 0.000275893 (W 0.000220266) | 0.030659 ± 0.000389358 (W 0.000369621) | 0.036358 ± 0.000256782 (W 0.000692567) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052389 ± 7.08543e-05 (W 0.000236075) | 0.353719 ± 0.0046728 (W 0.00200947) | 0.066308 ± 0.000288751 (W 0.000517687) | 🔵 colmat 6.75× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.158315 ± 0.000460876 (W 0.000352179) | 0.553133 ± 0.00148388 (W 0.00455673) | 0.195164 ± 0.000940908 (W 0.00104281) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.669319 ± 0.00278727 (W 0.00408761) | 0.961577 ± 0.00785077 (W 0.0291491) | 0.514004 ± 0.0020477 (W 0.00342728) | 🔵 colmat 1.44× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.94463 ± 0.0329855 (W 0.0303964) | 2.51017 ± 0.00026447 (W 0.127774) | 1.37043 ± 0.00270292 (W 0.00663597) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.060778 ± 0.0165776 (W 0.000525138) | 1.01814 ± 0.10656 (W 0.093692) | 0.091417 ± 0.000747509 (W 0.000506131) | 🔵 colmat 16.75× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` (marginal: spread 0.96 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.074358 ± 0.00107798 (W 0.00290088) | 0.189504 ± 0.00387863 (W 0.00809366) | 0.192394 ± 0.00675882 (W 0.00931619) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052678 ± 8.16721e-05 (W 0.000140358) | 0.065708 ± 0.00232777 (W 0.00157921) | 0.105887 ± 0.00195838 (W 0.00129665) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053729 ± 0.000126623 (W 0.000383211) | 0.177435 ± 0.00130463 (W 0.0122629) | 0.084277 ± 0.000421031 (W 0.000218232) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00459 ± 2.64575e-05 (W 2.77489e-05) | 0.00524 ± 3.72872e-05 (W 3.44558e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00596 ± 3.00056e-05 (W 0.00010181) | 0.00489 ± 5.7735e-06 (W 9.15161e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.017919 ± 0.0001905 (W 0.000196439) | 0.026879 ± 0.0014935 (W 0.00107302) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.021079 ± 0.000121766 (W 8.94388e-05) | 0.024119 ± 0.00346382 (W 0.00343783) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.044049 ± 0.000392726 (W 0.000735268) | 0.065558 ± 0.00543239 (W 0.004825) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.048978 ± 0.00101769 (W 0.00110912) | 0.060938 ± 0.00519352 (W 0.00846391) | - | 🔵 colmat 1.24× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.078097 ± 0.000990258 (W 0.00108189) | 0.192963 ± 0.00175758 (W 0.00956551) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.073508 ± 0.000207926 (W 0.000370365) | 0.123256 ± 0.00244095 (W 0.0126308) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.252322 ± 0.000456399 (W 0.00263402) | 1.55601 ± 0.00181368 (W 0.0145356) | - | 🔵 colmat 6.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.499075 ± 0.00559737 (W 0.00314894) | 0.689568 ± 0.0326297 (W 0.0263789) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.983829 ± 0.00135381 (W 0.00391767) | 8.72334 ± 0.260285 (W 0.13172) | - | 🔵 colmat 8.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.14087 ± 0.01527 (W 0.0050135) | 4.83649 ± 0.087532 (W 0.0630463) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.235413 ± 0.00074628 (W 0.00157589) | 0.718537 ± 0.00754597 (W 0.0110848) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.215793 ± 0.00137689 (W 0.00222406) | 0.351948 ± 0.0015781 (W 0.00429248) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.54744 ± 0.00526518 (W 0.00838614) | 23.2836 ± 0.0254218 (W 0.227053) | - | 🔵 colmat 9.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.45975 ± 0.0456977 (W 0.0415361) | 8.62495 ± 0.0462291 (W 0.0880697) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.01771 ± 0.00879793 (W 0.00777349) | 11.4301 ± 1.28985 (W 0.291023) | - | 🔵 colmat 11.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.02282 ± 0.0337765 (W 0.0948335) | 7.95638 ± 0.175896 (W 0.174342) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.097477 ± 0.00576364 (W 0.002353) | 0.445098 ± 0.00601761 (W 0.0120328) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.138816 ± 0.00267218 (W 0.0010404) | 0.278461 ± 0.00836052 (W 0.00819775) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00257 ± 1e-05 (W 1.87136e-05) | 0.00263 ± 2.64575e-05 (W 2.16795e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.002179 ± 1.12694e-05 (W 0.000140357) | 0.00227 ± 1.1547e-05 (W 2.49239e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00862 ± 0.000309892 (W 4.68316e-05) | 0.01925 ± 0.00018695 (W 5.1413e-05) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00763 ± 4.45758e-05 (W 5.24042e-05) | 0.01103 ± 5.97523e-05 (W 4.30848e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.019169 ± 4.72582e-05 (W 8.85393e-05) | 0.041799 ± 0.00344436 (W 0.00313664) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.018329 ± 3.46458e-05 (W 6.81418e-05) | 0.029859 ± 0.00172355 (W 0.0034813) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029999 ± 7.0946e-05 (W 0.000149566) | 0.072158 ± 0.00328287 (W 0.00391926) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.035019 ± 0.000155349 (W 0.000242219) | 0.058188 ± 0.0052657 (W 0.00538411) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.101867 ± 0.00104711 (W 0.000757192) | 0.411458 ± 0.0254863 (W 0.0460891) | - | 🔵 colmat 4.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.140656 ± 0.00121787 (W 0.000496356) | 0.290191 ± 0.0185867 (W 0.00839794) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.377898 ± 0.00408025 (W 0.00220325) | 1.54075 ± 0.0142442 (W 0.0454743) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.566022 ± 0.00159078 (W 0.00279569) | 1.90089 ± 0.057192 (W 0.16632) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00488 ± 5.08953e-05 (W 3.47879e-05) | 0.00573 ± 1.1547e-05 (W 2.67993e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00694 ± 2.3094e-05 (W 8.59895e-05) | 0.00555 ± 9.0185e-05 (W 5.42144e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01697 ± 0.000130347 (W 0.000187428) | 0.028149 ± 0.00206844 (W 0.00223824) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.022479 ± 0.000167721 (W 0.00012682) | 0.022809 ± 0.00133459 (W 0.00394616) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.034769 ± 0.000106616 (W 0.000409346) | 0.072048 ± 0.00132696 (W 0.00611389) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.043728 ± 9.25041e-05 (W 0.000269331) | 0.061788 ± 0.00469821 (W 0.00512403) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.061978 ± 0.00141756 (W 0.000618371) | 0.163255 ± 0.00345503 (W 0.00740604) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.074318 ± 0.000536128 (W 0.000308176) | 0.111117 ± 0.0139678 (W 0.0083049) | - | 🔵 colmat 1.50× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.272122 ± 0.00132953 (W 0.00198803) | 1.13266 ± 0.00578542 (W 0.0120388) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.32171 ± 0.00301876 (W 0.0017693) | 0.587531 ± 0.0253042 (W 0.0285531) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.921852 ± 0.00222812 (W 0.0028102) | 7.40059 ± 0.245357 (W 0.643395) | - | 🔵 colmat 8.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.2606 ± 0.00325442 (W 0.0105213) | 4.55123 ± 0.21385 (W 0.137364) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0037 ± 1.73205e-05 (W 4.50577e-05) | 0.00401 ± 4e-05 (W 3.1372e-05) | 0.00489 ± 5.19615e-05 (W 5.29264e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00475 ± 1.1547e-05 (W 0.000103682) | 0.00476 ± 7.57188e-05 (W 5.89067e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014519 ± 6.97639e-05 (W 7.20222e-05) | 0.023569 ± 0.00264954 (W 0.00252136) | 0.018589 ± 4.07063e-05 (W 4.93082e-05) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01685 ± 0.000160998 (W 0.000127583) | 0.021589 ± 0.000293116 (W 0.00327963) | - | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027709 ± 0.000115326 (W 0.000225211) | 0.042108 ± 0.0052645 (W 0.00397126) | 0.040598 ± 0.000146186 (W 7.12053e-05) | 🔵 colmat 1.52× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.039349 ± 0.000508167 (W 0.00142805) | 0.059319 ± 0.00404635 (W 0.00722133) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050789 ± 0.000302523 (W 0.000212679) | 0.078418 ± 0.00872217 (W 0.00685003) | 0.077998 ± 0.000268962 (W 0.000909301) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.057908 ± 0.000193477 (W 0.00030916) | 0.106767 ± 0.00607889 (W 0.014222) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.202824 ± 0.00111141 (W 0.00260655) | 0.541043 ± 0.00416719 (W 0.0304287) | 0.214703 ± 0.000537736 (W 0.0010639) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.439467 ± 0.0019904 (W 0.00286908) | 0.566312 ± 0.00840896 (W 0.0397453) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.839064 ± 0.00258166 (W 0.00609696) | 2.67322 ± 0.0784185 (W 0.0698325) | 1.98625 ± 0.00335522 (W 0.0209671) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.81557 ± 0.0107023 (W 0.00551542) | 2.89674 ± 0.153136 (W 0.122358) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.125406 ± 0.000225389 (W 0.000758637) | 0.270502 ± 0.000725695 (W 0.00523063) | 0.104117 ± 0.000765663 (W 0.000921775) | 🔵 colmat 2.16× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.149065 ± 0.000861046 (W 0.00169905) | 0.32816 ± 0.00666012 (W 0.00608005) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.87609 ± 0.047132 (W 0.00589) | 4.0791 ± 0.020757 (W 0.013327) | 2.28811 ± 0.0283914 (W 0.0122175) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.81555 ± 0.013236 (W 0.0102714) | 5.10089 ± 0.0479197 (W 0.10128) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.625371 ± 0.0605745 (W 0.29658) | 1.73189 ± 0.0573939 (W 0.124037) | 5.18088 ± 0.175082 (W 0.16527) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 8.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.07314 ± 0.0151983 (W 0.00652943) | 2.67666 ± 0.0182287 (W 0.059709) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.045789 ± 0.000751421 (W 0.00103829) | 0.094227 ± 0.00476375 (W 0.00582664) | 0.258602 ± 0.00133124 (W 0.0019638) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 5.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.076328 ± 0.000485655 (W 0.00102842) | 0.142556 ± 0.0023516 (W 0.0052868) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00167 ± 2.3094e-05 (W 1.34164e-05) | 0.00183 ± 5.7735e-06 (W 2.62145e-05) | 0.00189 ± 3.78594e-05 (W 2.38747e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00211 ± 5.7735e-06 (W 4.14729e-05) | 0.0022 ± 0 (W 3.20936e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00588 ± 0.000193418 (W 3.38851e-05) | 0.0099 ± 3.60555e-05 (W 2.98044e-05) | 0.007849 ± 4.32474e-05 (W 6.53238e-05) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0071 ± 0.000269964 (W 0.000147327) | 0.01087 ± 6.08276e-06 (W 3.42535e-05) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01524 ± 7.76745e-05 (W 7.39209e-05) | 0.028209 ± 0.00180119 (W 0.00121815) | 0.017669 ± 7.00024e-05 (W 5.12669e-05) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017889 ± 5.08626e-05 (W 0.000102992) | 0.031669 ± 0.00261364 (W 0.00135522) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02535 ± 0.000101425 (W 0.000158335) | 0.046158 ± 0.000616434 (W 0.00502256) | 0.039388 ± 0.000134686 (W 0.000462504) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030749 ± 0.000150444 (W 0.000114586) | 0.054208 ± 0.00475832 (W 0.00614802) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.084407 ± 0.00037072 (W 0.000713479) | 0.170084 ± 0.00475352 (W 0.0122048) | 0.135036 ± 0.000888219 (W 0.00129772) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.113667 ± 0.000761532 (W 0.000577424) | 0.239542 ± 0.000883278 (W 0.0147137) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.31187 ± 0.000515655 (W 0.00234519) | 0.845454 ± 0.0112875 (W 0.0435864) | 0.594721 ± 0.0112326 (W 0.00257268) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.455055 ± 0.00215777 (W 0.0036768) | 1.11657 ± 0.0194453 (W 0.0349155) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00432 ± 3.21455e-05 (W 4.54665e-05) | 0.00428 ± 2.51661e-05 (W 5.66057e-05) | 0.00486 ± 3.05505e-05 (W 5.01418e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00543 ± 5e-05 (W 0.000160559) | 0.00524 ± 0.000107858 (W 0.000125953) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0153 ± 0.000116762 (W 5.91718e-05) | 0.019019 ± 0.000473234 (W 0.00185914) | 0.017929 ± 0.000540031 (W 4.31775e-05) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017299 ± 0.000153526 (W 0.000109107) | 0.021669 ± 0.000226385 (W 0.00354501) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029809 ± 0.000185419 (W 7.05691e-05) | 0.040639 ± 0.00260762 (W 0.00407218) | 0.040719 ± 7.55447e-05 (W 7.78666e-05) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.033648 ± 0.00011537 (W 0.000162967) | 0.052269 ± 0.00401853 (W 0.00517416) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051309 ± 0.000301955 (W 0.00035182) | 0.089967 ± 0.00905567 (W 0.0102532) | 0.343959 ± 0.0033303 (W 0.00449302) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 6.70× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.057078 ± 9.45533e-05 (W 0.000452673) | 0.107636 ± 0.00260987 (W 0.0141732) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.196944 ± 0.000845123 (W 0.00155116) | 0.460736 ± 0.0177119 (W 0.0192308) | 0.770026 ± 0.00680273 (W 0.00706385) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 3.91× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.438347 ± 0.0028817 (W 0.00293544) | 0.494605 ± 0.0090662 (W 0.0222413) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.733477 ± 0.00129155 (W 0.00421717) | 2.18705 ± 0.0713594 (W 0.0651215) | 1.77121 ± 0.0101648 (W 0.00875252) | 🔵 colmat 2.98× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.7573 ± 0.0043927 (W 0.00423344) | 2.56357 ± 0.0450417 (W 0.0482104) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0094 ± 0.000117189 (W 4.76057e-05) | 0.00698 ± 6.02771e-05 (W 4.95601e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01104 ± 0.000107612 (W 0.0001082) | 0.00749 ± 4.04145e-05 (W 5.12952e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.037489 ± 0.00025482 (W 0.000425241) | 0.032039 ± 0.000153396 (W 0.000127386) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039118 ± 0.000108307 (W 0.00025601) | 0.030939 ± 0.000859089 (W 3.70135e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.081937 ± 0.000798269 (W 0.000627833) | 0.082918 ± 0.00927515 (W 0.00919237) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.120066 ± 0.00108546 (W 0.00119366) | 0.082987 ± 0.0163196 (W 0.0162833) | - | 🔴 colmat 1.45× slower than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.164375 ± 0.00345557 (W 0.00357686) | 0.378948 ± 0.00964464 (W 0.0127008) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.236423 ± 0.00123265 (W 0.00126522) | 0.205023 ± 0.0171491 (W 0.0260671) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.599241 ± 0.014901 (W 0.00339553) | 2.8109 ± 0.0406239 (W 0.0210632) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.03058 ± 0.0065951 (W 0.0431402) | 1.28982 ± 0.0583765 (W 0.0193678) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.08958 ± 0.0206448 (W 0.0115871) | 9.59575 ± 0.160043 (W 0.0827858) | - | 🔵 colmat 4.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.88046 ± 0.00884329 (W 0.247392) | 5.75709 ± 0.0215471 (W 0.323199) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.481265 ± 0.000548574 (W 0.00376129) | 1.01042 ± 0.00395287 (W 0.0100143) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.435216 ± 0.00531586 (W 0.00181861) | 0.544263 ± 0.0019998 (W 0.00486635) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.45627 ± 0.415709 (W 0.0133401) | 41.6479 ± 0.350465 (W 0.529972) | - | 🔵 colmat 6.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 8.49831 ± 0.0389207 (W 0.0472206) | 16.3673 ± 0.0660348 (W 0.0610747) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.07016 ± 0.0272562 (W 0.00620836) | 13.7311 ± 0.565151 (W 0.208645) | - | 🔵 colmat 6.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.75462 ± 0.116517 (W 0.0179547) | 8.44086 ± 6.58473 (W 0.297725) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.132085 ± 0.0015742 (W 0.0021185) | 0.466485 ± 0.00370556 (W 0.052656) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.198843 ± 0.00365499 (W 0.0018962) | 0.288562 ± 0.00637127 (W 0.00621842) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.004 ± 2e-05 (W 2.50839e-05) | 0.00601 ± 2.51661e-05 (W 2.3435e-05) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00343 ± 8.62168e-05 (W 0.000108766) | 0.003519 ± 2.52389e-05 (W 1.91364e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018799 ± 0.000136504 (W 8.51369e-05) | 0.046538 ± 3.55949e-05 (W 0.000113315) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018099 ± 0.000155275 (W 0.000109468) | 0.020329 ± 6.28517e-05 (W 6.97517e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044559 ± 0.000317857 (W 0.000187609) | 0.083997 ± 0.00135924 (W 0.00188231) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.045618 ± 0.000265161 (W 0.000183903) | 0.056858 ± 0.00272822 (W 0.00314063) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078727 ± 0.00046062 (W 0.000448722) | 0.171085 ± 0.00280771 (W 0.0859999) | - | 🔵 colmat 2.17× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.085958 ± 0.000178681 (W 0.000135714) | 0.119067 ± 0.00426782 (W 0.00998544) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.265191 ± 0.00122258 (W 0.00157857) | 0.845863 ± 0.0126766 (W 0.0848752) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.32594 ± 0.00202897 (W 0.00127593) | 0.570252 ± 0.0018798 (W 0.0168885) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.808395 ± 0.0102297 (W 0.00489732) | 2.37689 ± 0.140603 (W 0.150753) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.35271 ± 0.00330518 (W 0.0246595) | 2.4167 ± 0.028146 (W 0.306108) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009589 ± 5.64535e-05 (W 4.29453e-05) | 0.00762 ± 4.98698e-05 (W 0.000865789) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01216 ± 4.56107e-05 (W 8.20811e-05) | 0.0084 ± 5.45924e-05 (W 0.000140151) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033769 ± 0.000280416 (W 0.000262621) | 0.033369 ± 8.32666e-05 (W 0.00121537) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.041028 ± 0.000508773 (W 0.000335661) | 0.031959 ± 0.000120554 (W 0.000195525) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.067268 ± 5.7735e-06 (W 0.000350043) | 0.083147 ± 0.00444672 (W 0.00825019) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.080518 ± 7.62911e-05 (W 0.000315991) | 0.084207 ± 0.0136502 (W 0.013617) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.126456 ± 0.000915369 (W 0.00149553) | 0.258392 ± 0.0114276 (W 0.00656823) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.153535 ± 0.000806695 (W 0.00117951) | 0.191634 ± 0.0150857 (W 0.0232156) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.548803 ± 0.00334347 (W 0.0063631) | 2.14915 ± 0.0226739 (W 0.0221364) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.638871 ± 0.00640377 (W 0.00532303) | 1.32657 ± 0.114837 (W 0.032089) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.88842 ± 0.0298691 (W 0.0375117) | 8.01924 ± 0.00928247 (W 0.0835263) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.63099 ± 0.0102328 (W 0.00765256) | 5.26882 ± 0.0551174 (W 0.0434215) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008509 ± 6.6335e-05 (W 5.79327e-05) | 0.00661 ± 4.41626e-05 (W 5.10901e-05) | 0.0069 ± 6.08276e-05 (W 7.65519e-05) | 🔴 colmat 1.29× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009789 ± 3.60555e-05 (W 0.000157506) | 0.007619 ± 9.41293e-05 (W 7.50753e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030929 ± 0.0001695 (W 0.000228845) | 0.026909 ± 0.000161658 (W 0.00101524) | 0.02991 ± 9.48701e-05 (W 6.56681e-05) | 🔴 colmat 1.15× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034819 ± 0.000248462 (W 0.000223428) | 0.030779 ± 0.000983645 (W 7.4607e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.061068 ± 0.000270247 (W 0.000372666) | 0.071297 ± 0.000890285 (W 0.00165885) | 0.077257 ± 0.000326773 (W 0.00107843) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108567 ± 0.000156387 (W 0.00109561) | 0.080738 ± 0.0157902 (W 0.0151909) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.121726 ± 0.0017027 (W 0.000788625) | 0.185564 ± 0.00613926 (W 0.0313416) | 0.357409 ± 0.00143431 (W 0.00388571) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.227443 ± 0.00103992 (W 0.00154211) | 0.192444 ± 0.0244411 (W 0.0234943) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.466595 ± 0.00139502 (W 0.00376011) | 0.918321 ± 0.034112 (W 0.0565859) | 0.977729 ± 0.00789727 (W 0.00854817) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.979599 ± 0.00809455 (W 0.00760676) | 1.0614 ± 0.058228 (W 0.0576251) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.79167 ± 0.00603205 (W 0.0201906) | 3.76901 ± 0.200882 (W 0.572984) | 2.25312 ± 0.00539915 (W 0.0178415) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.60352 ± 0.0235186 (W 0.0108224) | 4.25182 ± 0.0699388 (W 0.0778471) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.335549 ± 0.000595189 (W 0.00277897) | 0.433746 ± 0.00306335 (W 0.00352935) | 0.370288 ± 0.0149381 (W 0.00683333) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` (marginal: spread 0.86 of the difference) | `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.408697 ± 0.00286176 (W 0.0022753) | 0.513624 ± 0.00705122 (W 0.00522669) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.31197 ± 0.106601 (W 0.0158891) | 7.87184 ± 0.539474 (W 0.528332) | 6.00844 ± 0.145281 (W 0.778662) | 🔵 colmat 1.48× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 7.14141 ± 0.0508198 (W 0.151991) | 9.40677 ± 0.0712931 (W 0.0852954) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.66987 ± 0.0179256 (W 0.10295) | 3.47417 ± 0.0725082 (W 0.181101) | 11.0196 ± 0.0915422 (W 0.080087) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 6.60× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 3.05055 ± 0.0116725 (W 0.00563017) | 5.06192 ± 0.0356297 (W 0.133205) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.092107 ± 0.0007502 (W 0.00089042) | 0.139036 ± 0.00131046 (W 0.00449609) | 0.455326 ± 0.00563125 (W 0.00335773) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 4.94× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.169755 ± 0.000938225 (W 0.00172456) | 0.230753 ± 0.00964645 (W 0.00985525) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00291 ± 0 (W 3.20936e-05) | 0.00312 ± 5.7735e-06 (W 1.30384e-05) | 0.00331 ± 6.30106e-05 (W 2.38747e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00348 ± 8.32666e-05 (W 8.34158e-05) | 0.00353 ± 1.73205e-05 (W 4.76466e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015709 ± 4.95008e-05 (W 8.67946e-05) | 0.018739 ± 6.96443e-05 (W 5.37429e-05) | 0.030239 ± 0.000477368 (W 0.00086025) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017999 ± 4.10731e-05 (W 8.82457e-05) | 0.020169 ± 4.58258e-05 (W 6.24524e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038079 ± 7.02377e-05 (W 8.87029e-05) | 0.047198 ± 0.00193362 (W 0.00190541) | 0.066398 ± 0.000897764 (W 0.0015316) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.045068 ± 0.000119709 (W 0.000129322) | 0.056598 ± 0.00349072 (W 0.00311402) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067198 ± 0.000256535 (W 0.000129615) | 0.092437 ± 0.000426654 (W 0.00495121) | 0.104907 ± 0.000722812 (W 0.000724064) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.077607 ± 0.000262742 (W 0.000204339) | 0.107266 ± 0.0105866 (W 0.00934039) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.236533 ± 0.000682447 (W 0.00163799) | 0.375509 ± 0.0126527 (W 0.0158724) | 0.482594 ± 0.00117966 (W 0.0019695) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.299071 ± 0.00254406 (W 0.00222932) | 0.488755 ± 0.0122274 (W 0.017476) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.753597 ± 0.00471607 (W 0.0201864) | 1.36348 ± 0.0332874 (W 0.0449663) | 1.19801 ± 0.00259711 (W 0.00525285) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.17403 ± 0.0067609 (W 0.0168373) | 1.7736 ± 0.0194632 (W 0.0288922) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00923 ± 5.74485e-05 (W 2.01817e-05) | 0.00707 ± 6.45523e-05 (W 4.54555e-05) | 0.00766 ± 6.18897e-05 (W 4.85829e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0107 ± 0.000136504 (W 4.77839e-05) | 0.008219 ± 4.17971e-05 (W 3.15785e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032209 ± 0.000274955 (W 0.000130115) | 0.028259 ± 8.96289e-05 (W 3.96232e-05) | 0.032759 ± 0.000172434 (W 6.73053e-05) | 🔴 colmat 1.14× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.036069 ± 0.000151438 (W 0.000198505) | 0.030899 ± 0.000878711 (W 7.63544e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.061948 ± 0.000275923 (W 0.00022764) | 0.073368 ± 0.00105571 (W 0.00207761) | 0.082678 ± 0.000473223 (W 0.000932296) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.108587 ± 0.000525167 (W 0.00196825) | 0.082117 ± 0.0150924 (W 0.0155465) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.119216 ± 0.000326987 (W 0.000892765) | 0.156916 ± 0.00424551 (W 0.0170031) | 0.360529 ± 0.00189515 (W 0.00227537) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.223474 ± 0.00118797 (W 0.00233365) | 0.183194 ± 0.0186974 (W 0.0156847) | - | 🔴 colmat 1.22× slower than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.462266 ± 0.00825194 (W 0.00590588) | 0.774506 ± 0.009531 (W 0.0290604) | 0.96443 ± 0.00684181 (W 0.0109368) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.952 ± 0.00278773 (W 0.00739868) | 0.867863 ± 0.0534557 (W 0.0286776) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.56088 ± 0.00493525 (W 0.00560625) | 3.26522 ± 0.116219 (W 0.0561008) | 2.16507 ± 0.0126881 (W 0.00865615) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 3.34343 ± 0.00461299 (W 0.00914637) | 3.86314 ± 0.0533572 (W 0.0450504) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00421 ± 4.16333e-05 (W 3.53723e-05) | 0.00512 ± 2.02567e-05 (W 3.92709e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00559 ± 8.544e-05 (W 0.000133492) | 0.00474 ± 7.3146e-05 (W 8.571e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013119 ± 6.08276e-06 (W 5.80543e-05) | 0.027409 ± 0.0010378 (W 0.000741193) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017359 ± 0.000163147 (W 0.000150028) | 0.02115 ± 0.0001138 (W 0.00208053) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035648 ± 0.000121162 (W 0.000682633) | 0.076937 ± 0.00262238 (W 0.00410959) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.036479 ± 0.000221676 (W 0.000153066) | 0.061508 ± 0.00287026 (W 0.00439744) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055698 ± 0.00066105 (W 0.0009391) | 0.145335 ± 0.00116143 (W 0.0468992) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059968 ± 0.000341223 (W 0.000320214) | 0.110587 ± 0.00309435 (W 0.00680008) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.171924 ± 0.00112927 (W 0.00206592) | 1.15127 ± 0.096681 (W 0.0693333) | - | 🔵 colmat 6.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.30728 ± 0.00211972 (W 0.00228291) | 0.535523 ± 0.0206974 (W 0.0272047) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.65847 ± 0.00196544 (W 0.00547191) | 5.67047 ± 0.0331648 (W 0.105713) | - | 🔵 colmat 8.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.32198 ± 0.00592059 (W 0.00723717) | 3.11761 ± 0.162186 (W 0.0926393) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.171635 ± 0.00056458 (W 0.00126769) | 0.625831 ± 0.00357488 (W 0.00798319) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.163185 ± 0.000880984 (W 0.000741012) | 0.257642 ± 0.00943577 (W 0.00694049) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.86116 ± 0.0604307 (W 0.0214152) | 16.7458 ± 0.103824 (W 0.503022) | - | 🔵 colmat 9.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.89988 ± 0.0465754 (W 0.0577638) | 5.31789 ± 0.0365087 (W 0.157193) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.696559 ± 0.0302397 (W 0.00784774) | 8.50616 ± 0.100218 (W 1.03954) | - | 🔵 colmat 12.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.81903 ± 0.0684577 (W 0.081575) | 7.30403 ± 11.4148 (W 0.134067) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.053528 ± 0.00108125 (W 0.00286675) | 0.456286 ± 0.0108226 (W 0.0158014) | - | 🔵 colmat 8.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.117896 ± 0.00105219 (W 0.000798335) | 0.239782 ± 0.00248381 (W 0.00499475) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0022 ± 5.7735e-06 (W 2.34521e-05) | 0.0026 ± 1e-05 (W 1.93442e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0018 ± 2.08167e-05 (W 4.54973e-05) | 0.0017 ± 5.7735e-06 (W 2.70185e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.009109 ± 0.000706385 (W 1.95013e-05) | 0.01895 ± 0.000237551 (W 4.81695e-05) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00675 ± 4.08697e-05 (W 0.00014663) | 0.00666 ± 2.64575e-05 (W 2.73167e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.016879 ± 0.000107037 (W 3.88111e-05) | 0.038149 ± 0.00205297 (W 0.00171909) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013409 ± 4.74377e-05 (W 6.83176e-05) | 0.023579 ± 0.00183829 (W 0.00195741) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029629 ± 0.000212211 (W 4.82701e-05) | 0.072968 ± 0.0357649 (W 0.00301501) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024609 ± 0.000133167 (W 0.000190345) | 0.048798 ± 0.00319162 (W 0.00376306) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.091317 ± 0.00315792 (W 0.000564243) | 0.30362 ± 0.0187479 (W 0.051661) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.105007 ± 0.00228902 (W 0.00130713) | 0.261732 ± 0.010094 (W 0.0151203) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.363969 ± 0.00107058 (W 0.0046791) | 1.3284 ± 0.0220695 (W 0.0597603) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.417577 ± 0.00191774 (W 0.00226285) | 1.31366 ± 0.0548538 (W 0.0620724) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00489 ± 2.64575e-05 (W 3.39116e-05) | 0.00557 ± 4.04145e-05 (W 3.63318e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00662 ± 2.64575e-05 (W 6.76993e-05) | 0.005429 ± 3.50761e-05 (W 9.2332e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01311 ± 0.000180325 (W 5.94079e-05) | 0.027509 ± 0.000519711 (W 0.00133002) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018819 ± 2.51064e-05 (W 8.01892e-05) | 0.020829 ± 0.00233629 (W 0.00229306) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029999 ± 0.000648614 (W 0.000361483) | 0.070787 ± 0.000987394 (W 0.00303968) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037979 ± 0.000223681 (W 0.000274234) | 0.061358 ± 0.00594887 (W 0.0039136) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046249 ± 0.000295449 (W 0.000403779) | 0.137456 ± 0.00370904 (W 0.00424428) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.062019 ± 0.0002155 (W 0.000113315) | 0.113387 ± 0.00340597 (W 0.0072301) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.189664 ± 0.000439811 (W 0.00261685) | 0.839094 ± 0.00420081 (W 0.012634) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.229313 ± 0.0014729 (W 0.0016184) | 0.516094 ± 0.0140651 (W 0.0193521) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.63738 ± 0.00298269 (W 0.00243674) | 4.80428 ± 0.278063 (W 0.047442) | - | 🔵 colmat 7.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.921462 ± 0.0253132 (W 0.00510258) | 2.77578 ± 0.030703 (W 0.0992682) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00343 ± 7.37111e-05 (W 4.72229e-05) | 0.00368 ± 4.7648e-05 (W 2.67058e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00423 ± 3.4641e-05 (W 3.94614e-05) | 0.00454 ± 5.85947e-05 (W 5.68331e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01176 ± 0.000160728 (W 0.000144185) | 0.01697 ± 0.000287351 (W 0.000511153) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01324 ± 7.38941e-05 (W 0.000162801) | 0.019319 ± 0.000280535 (W 0.00277603) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024189 ± 8.03762e-05 (W 0.000141054) | 0.052088 ± 0.0043946 (W 0.00334896) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.026669 ± 0.00015 (W 0.000146247) | 0.054759 ± 0.000751119 (W 0.00522427) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039879 ± 0.000750355 (W 0.000312383) | 0.101487 ± 0.0139127 (W 0.0100002) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.043949 ± 0.000155027 (W 0.000350931) | 0.118537 ± 0.00396908 (W 0.00942428) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.139196 ± 0.00119126 (W 0.000998265) | 0.444616 ± 0.0185273 (W 0.234125) | - | 🔵 colmat 3.19× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.251462 ± 0.00218506 (W 0.00229082) | 0.522293 ± 0.0402256 (W 0.0304847) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.558892 ± 0.0045246 (W 0.00465708) | 2.11657 ± 0.0117023 (W 0.0421692) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.04131 ± 0.00437671 (W 0.00324068) | 2.22048 ± 0.0156573 (W 0.0628164) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.087228 ± 0.000709885 (W 0.000963831) | 0.206864 ± 0.00642422 (W 0.00854131) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.095687 ± 0.000460471 (W 0.000596632) | 0.233753 ± 0.00344481 (W 0.00509723) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.38705 ± 0.00317802 (W 0.00541326) | 2.99421 ± 0.0144078 (W 0.0212499) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.92027 ± 0.0050416 (W 0.00449925) | 3.53835 ± 0.0378465 (W 0.0285806) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.402698 ± 0.000618361 (W 0.00125207) | 1.36502 ± 0.0344408 (W 0.0345413) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 0.63708 ± 0.0104955 (W 0.00262421) | 1.98658 ± 0.0349152 (W 0.696548) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.042839 ± 0.00018374 (W 0.000998624) | 0.092757 ± 0.00381581 (W 0.00602997) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.053438 ± 0.000234514 (W 0.00117044) | 0.112126 ± 0.00316557 (W 0.00715584) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 1e-05 (W 1.09545e-05) | 0.00127 ± 0 (W 1.73205e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00176 ± 5.7735e-06 (W 4.84066e-05) | 0.00169 ± 0 (W 2.23607e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00564 ± 0.000697161 (W 2.30478e-05) | 0.005599 ± 2.00083e-05 (W 2.78604e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00676 ± 3.78594e-05 (W 0.000192016) | 0.00677 ± 1.09697e-05 (W 5.26707e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.011189 ± 7.44782e-05 (W 2.51456e-05) | 0.021529 ± 0.0410152 (W 0.0021188) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013189 ± 1.0504e-05 (W 0.000151034) | 0.025459 ± 0.00181586 (W 0.00143323) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.018609 ± 0.00110118 (W 8.35961e-05) | 0.038539 ± 0.00163178 (W 0.0018869) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.024109 ± 9.86577e-05 (W 0.000195957) | 0.045159 ± 0.00420014 (W 0.00239087) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.067478 ± 0.000370783 (W 0.00133227) | 0.195994 ± 0.00693914 (W 0.0132537) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.082477 ± 0.00031281 (W 0.000396434) | 0.243912 ± 0.00535268 (W 0.00836626) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.225723 ± 0.00165488 (W 0.00597643) | 0.855634 ± 0.0449782 (W 0.0308932) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.304701 ± 0.000277735 (W 0.00127204) | 1.086 ± 0.0222651 (W 0.0495764) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00417 ± 2e-05 (W 3.94994e-05) | 0.00401 ± 1.18462e-05 (W 3.11448e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00526 ± 3.06649e-05 (W 0.000176545) | 0.00499 ± 2.08167e-05 (W 3.84213e-05) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012509 ± 0.000191364 (W 4.93589e-05) | 0.01796 ± 0.000611736 (W 0.001511) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.014199 ± 9.02238e-05 (W 3.85396e-05) | 0.019939 ± 0.00040501 (W 0.00176109) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025029 ± 6.245e-05 (W 0.00011324) | 0.051318 ± 0.000721963 (W 0.00389134) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028149 ± 0.000192147 (W 0.00024611) | 0.057578 ± 0.00139438 (W 0.00458405) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041639 ± 0.000447828 (W 0.000215859) | 0.097297 ± 0.0021418 (W 0.00641534) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045319 ± 7.93725e-05 (W 0.000481318) | 0.104436 ± 0.00216738 (W 0.0088321) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.143455 ± 0.000341702 (W 0.0011595) | 0.423487 ± 0.0106195 (W 0.0246549) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.253672 ± 0.000323471 (W 0.00157493) | 0.447567 ± 0.00937128 (W 0.0233086) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.510644 ± 0.00250216 (W 0.00408797) | 1.9767 ± 0.0914908 (W 0.108341) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.02512 ± 0.00628068 (W 0.00562649) | 2.18076 ± 0.0193768 (W 0.0902805) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00699 ± 1.52753e-05 (W 2.89517e-05) | 0.00665 ± 3.78594e-05 (W 3.37964e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008279 ± 1.53948e-05 (W 6.11089e-05) | 0.0063 ± 5.50757e-05 (W 4.10634e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028519 ± 0.000434319 (W 0.000563232) | 0.034539 ± 0.00153637 (W 0.00201865) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.028769 ± 9.53939e-05 (W 0.000270587) | 0.027849 ± 0.00498632 (W 0.00386726) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.060738 ± 0.00096111 (W 0.000450851) | 0.088587 ± 0.00751485 (W 0.0104731) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.058828 ± 0.00010583 (W 0.00023184) | 0.076978 ± 0.00515079 (W 0.00835945) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100037 ± 0.000586504 (W 0.00108659) | 0.214284 ± 0.00206042 (W 0.00702299) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097717 ± 0.000278747 (W 0.000378922) | 0.137666 ± 0.00736337 (W 0.0123756) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.387167 ± 0.00145001 (W 0.00283215) | 1.59517 ± 0.0165755 (W 0.024883) | - | 🔵 colmat 4.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.607111 ± 0.00158784 (W 0.00288886) | 0.724748 ± 0.0170502 (W 0.0741023) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.39208 ± 0.0120256 (W 0.00515308) | 8.67587 ± 0.047514 (W 0.227591) | - | 🔵 colmat 6.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.54916 ± 0.00834675 (W 0.00785375) | 4.88674 ± 0.0154086 (W 0.0968302) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.342909 ± 0.000419175 (W 0.00287506) | 0.743827 ± 0.00781916 (W 0.00659585) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.33143 ± 0.00314172 (W 0.00129289) | 0.399927 ± 0.00290182 (W 0.006063) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.70034 ± 0.0166076 (W 0.0111394) | 22.3598 ± 0.106451 (W 0.112726) | - | 🔵 colmat 4.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.99487 ± 0.0130944 (W 0.0464658) | 9.22224 ± 0.0201436 (W 0.277484) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.37946 ± 0.0228175 (W 0.0125909) | 12.1171 ± 0.719417 (W 0.365337) | - | 🔵 colmat 8.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.98306 ± 0.00851679 (W 0.106135) | 11.3078 ± 7.19728 (W 0.173924) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.088308 ± 0.000473811 (W 0.00120657) | 0.478485 ± 0.00559965 (W 0.058705) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.158575 ± 0.00204789 (W 0.000577867) | 0.30417 ± 0.0103483 (W 0.0056861) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00859 ± 2.08167e-05 (W 2.85692e-05) | 0.00597 ± 2.08167e-05 (W 1.12339e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00811 ± 2.95014e-05 (W 7.17377e-05) | 0.00802 ± 8.7178e-05 (W 6.90883e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047359 ± 0.000186039 (W 8.31703e-05) | 0.046009 ± 3.51188e-05 (W 3.25315e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044898 ± 0.000204287 (W 0.000227619) | 0.044499 ± 0.000166644 (W 0.000138792) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071668 ± 0.000136346 (W 0.000235088) | 0.079398 ± 0.00372182 (W 0.00336383) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.068597 ± 8.6122e-05 (W 0.000153721) | 0.080767 ± 0.00167399 (W 0.00335896) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122476 ± 0.00031225 (W 0.000518536) | 0.143155 ± 0.116001 (W 0.095454) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.122117 ± 0.000418115 (W 0.000748175) | 0.139266 ± 0.00696005 (W 0.00325736) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.394897 ± 0.00142011 (W 0.00298298) | 0.553633 ± 0.0860147 (W 0.100451) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.372448 ± 0.000868929 (W 0.00209385) | 0.504634 ± 0.00990278 (W 0.0129126) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.02958 ± 2.67585 (W 0.00248947) | 2.14618 ± 0.0331706 (W 0.101578) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.09496 ± 0.000570544 (W 0.00699344) | 2.2424 ± 0.00964401 (W 0.174056) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00765 ± 1.47309e-05 (W 2.2939e-05) | 0.007329 ± 3.05505e-05 (W 3.57239e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00946 ± 3.00056e-05 (W 0.00010934) | 0.007209 ± 4.95681e-05 (W 3.26986e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02744 ± 0.000312411 (W 0.00033712) | 0.033859 ± 0.000331813 (W 0.00280181) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030019 ± 7.40968e-05 (W 0.000137004) | 0.028699 ± 0.000383014 (W 0.00274038) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.054348 ± 0.000138924 (W 0.000319756) | 0.077417 ± 0.00595334 (W 0.00455136) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.067558 ± 0.0010992 (W 0.00153264) | 0.067738 ± 0.00866938 (W 0.00816543) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.086217 ± 0.000830482 (W 0.000455725) | 0.185754 ± 0.0109474 (W 0.162743) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.098277 ± 0.000168573 (W 0.000327097) | 0.150615 ± 0.00173637 (W 0.0156463) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.383658 ± 0.00140993 (W 0.00265708) | 1.22066 ± 0.021095 (W 0.010583) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.421027 ± 0.0026733 (W 0.00186014) | 0.63054 ± 0.0355784 (W 0.0283108) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.30802 ± 0.00221569 (W 0.00327187) | 7.09474 ± 0.205962 (W 0.0588456) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.63885 ± 0.0069085 (W 0.00609287) | 4.54492 ± 0.055473 (W 0.0694133) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00597 ± 3.78594e-05 (W 4.6853e-05) | 0.00529 ± 2.51661e-05 (W 3.43511e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00715 ± 2.08167e-05 (W 0.000188126) | 0.00618 ± 2.51661e-05 (W 4.88283e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0216 ± 0.000138264 (W 0.000135762) | 0.029069 ± 0.00276876 (W 0.00239441) | - | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.024089 ± 0.00022 (W 0.00012987) | 0.026709 ± 0.000889976 (W 0.00427476) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.044339 ± 0.00026839 (W 0.000280601) | 0.063898 ± 0.00226213 (W 0.00852738) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.048308 ± 0.000275015 (W 0.000172196) | 0.079658 ± 0.00339332 (W 0.00863333) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073738 ± 0.000237136 (W 0.000470167) | 0.117087 ± 0.00811187 (W 0.00906079) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.081067 ± 0.000377227 (W 0.000321183) | 0.138056 ± 0.00685608 (W 0.0145644) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.30896 ± 0.00561088 (W 0.00216827) | 0.551292 ± 0.0303084 (W 0.0536147) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.547393 ± 0.00180143 (W 0.00315912) | 0.62576 ± 0.0362598 (W 0.0313769) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.22092 ± 0.00356137 (W 0.00617904) | 2.61437 ± 0.222177 (W 0.0668056) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.24252 ± 0.00499797 (W 0.00479691) | 2.84489 ± 0.0370352 (W 0.093938) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.245933 ± 0.000713045 (W 0.0018747) | 0.308681 ± 0.00678464 (W 0.00505) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.273422 ± 0.000539124 (W 0.0020553) | 0.361159 ± 0.0132425 (W 0.00590534) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 3.92259 ± 0.00648614 (W 0.00958645) | 4.70596 ± 0.00799692 (W 0.0284577) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.92532 ± 0.0428299 (W 0.115765) | 5.67978 ± 0.0085477 (W 0.0226971) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.97734 ± 0.0015308 (W 0.00243609) | 2.05899 ± 0.065636 (W 0.0962966) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.42203 ± 0.0154324 (W 0.00925506) | 2.87578 ± 0.0503581 (W 0.125735) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.066848 ± 0.000255147 (W 0.000941738) | 0.119007 ± 0.110479 (W 0.00900787) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.105357 ± 0.00204668 (W 0.00118221) | 0.156265 ± 0.00592913 (W 0.00442921) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00771 ± 3.46458e-05 (W 3.32009e-05) | 0.00766 ± 2.3094e-05 (W 2.93803e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00806 ± 4.3589e-05 (W 4.59587e-05) | 0.008019 ± 1.00167e-05 (W 3.52605e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043769 ± 0.000121327 (W 0.000154189) | 0.043508 ± 0.000139644 (W 8.44109e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044759 ± 0.000164418 (W 0.000216731) | 0.044889 ± 0.000164044 (W 0.000143775) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.065468 ± 0.000134536 (W 0.000188997) | 0.074168 ± 0.00115001 (W 0.00233097) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068117 ± 0.000164531 (W 0.000187198) | 0.079177 ± 0.00216432 (W 0.00320852) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112446 ± 0.000109531 (W 0.000363706) | 0.126976 ± 0.00224729 (W 0.00378273) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117956 ± 0.000403906 (W 0.000268217) | 0.134296 ± 0.00320494 (W 0.00388342) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.31406 ± 0.000930161 (W 0.0017397) | 0.387718 ± 0.00733229 (W 0.00517564) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.342159 ± 0.00114894 (W 0.00192948) | 0.442586 ± 0.00707846 (W 0.0224714) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.807635 ± 0.00441463 (W 0.0029573) | 1.26528 ± 0.0105223 (W 0.021051) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.95983 ± 0.00322677 (W 0.00214219) | 1.52935 ± 0.0412017 (W 0.0362082) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00681 ± 3.60555e-05 (W 1.88468e-05) | 0.00592 ± 9.58662e-05 (W 3.77253e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00797 ± 2.08167e-05 (W 0.000150802) | 0.00688 ± 1.52753e-05 (W 2.71698e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022819 ± 7.97517e-05 (W 0.000107904) | 0.025399 ± 0.0027282 (W 0.00255599) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.0247 ± 0.000341087 (W 0.000144296) | 0.02804 ± 0.00465886 (W 0.00105677) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.045098 ± 0.000314866 (W 0.000193678) | 0.062878 ± 0.000808517 (W 0.00591811) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056729 ± 0.00138671 (W 0.00155253) | 0.065278 ± 0.0117778 (W 0.00896489) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.074658 ± 0.000556867 (W 0.000492436) | 0.115976 ± 0.00471992 (W 0.00818489) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.081717 ± 0.000473139 (W 0.000280796) | 0.130526 ± 0.00760894 (W 0.0171861) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.300731 ± 0.00195773 (W 0.00163453) | 0.518244 ± 0.0497337 (W 0.0186957) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.538023 ± 0.00117605 (W 0.00167072) | 0.581581 ± 0.124839 (W 0.0238427) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.07247 ± 0.00555303 (W 0.00718285) | 2.27091 ± 0.112207 (W 0.0494492) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.0965 ± 0.00345067 (W 0.00795439) | 2.7792 ± 0.355827 (W 0.304569) | - | 🔵 colmat 1.33× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms openblas --threads 16 --label p177.6-small-openblas-t16`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261229T185552Z-p177.6-small-openblas-t16/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2940887.647 kHz, median 2971347.0 kHz; max 54.5 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (24 cell(s), 4199 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (319 sample(s) across 21 cell(s); recorded; run kept).**
</details>

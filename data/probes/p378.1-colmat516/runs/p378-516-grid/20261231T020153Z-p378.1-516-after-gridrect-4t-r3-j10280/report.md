# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T02:07:51.541874Z`
- colmat (fork, measured) commit: `61c0d883cf7136b6ee652a2a534ac361fc388966`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.38%, worst 356.02% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 51 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.41%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111537 ± 9.60902e-05 (W 0.000405189) | 0.211673 ± 0.000302854 (W 0.00143799) | 0.108927 ± 0.000848729 (W 0.00081684) | 🔵 colmat 1.90× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128376 ± 0.000262742 (W 0.000444545) | 0.229423 ± 0.000952593 (W 0.0015549) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.58088 ± 0.00647839 (W 0.0036166) | 2.87384 ± 0.120016 (W 0.172135) | 5.62502 ± 0.00588971 (W 0.00557654) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 3.56× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.80195 ± 0.00484113 (W 0.00408028) | 2.75345 ± 0.143576 (W 0.181751) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.01156 ± 0.0591503 (W 0.00331597) | 3.66277 ± 0.00465849 (W 0.00989548) | 2.8388 ± 0.0443944 (W 0.00439297) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.20686 ± 0.00656372 (W 0.00979189) | 3.90723 ± 0.163454 (W 0.00549033) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.058478 ± 0.000175594 (W 0.000121737) | 0.083638 ± 0.00019619 (W 0.00786011) | 0.274041 ± 0.00106984 (W 0.000766247) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 4.69× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.071507 ± 0.000321663 (W 0.000260732) | 0.099427 ± 0.00102481 (W 0.00747426) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.274352 ± 0.000617476 (W 0.00264384) | 0.523554 ± 0.000745274 (W 0.00160164) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.284941 ± 0.00132027 (W 0.00186133) | 0.485745 ± 0.00299541 (W 0.002152) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.68097 ± 0.0195231 (W 0.00757498) | 22.6922 ± 0.0437581 (W 0.0738738) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.38231 ± 0.132721 (W 0.00530512) | 20.7873 ± 0.115003 (W 0.0789233) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.78997 ± 0.0425289 (W 0.0193528) | 10.2537 ± 0.0575322 (W 0.011344) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.30052 ± 0.0252185 (W 0.0144092) | 9.79922 ± 0.316791 (W 0.0146265) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.319071 ± 0.0212299 (W 0.00191374) | 0.721319 ± 0.00208795 (W 0.00142019) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31655 ± 0.00129516 (W 0.00134504) | 0.678239 ± 0.0029222 (W 0.00418341) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.169705 ± 0.00252339 (W 0.00111953) | 0.582232 ± 0.0056774 (W 0.0046178) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.183375 ± 0.00229122 (W 0.000986593) | 0.283061 ± 0.00200192 (W 0.00150473) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.64602 ± 0.0222425 (W 0.00445254) | 21.8583 ± 8.26135 (W 8.12129) | - | 🔵 colmat 13.28× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.93963 ± 0.162851 (W 0.0433532) | 10.5536 ± 1.14892 (W 0.641797) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.73783 ± 0.0204365 (W 0.012126) | 22.5079 ± 0.0478604 (W 0.0639711) | - | 🔵 colmat 8.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.40886 ± 0.0204306 (W 0.0129605) | 8.01619 ± 0.179259 (W 0.0404598) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.076777 ± 0.000817653 (W 0.00125026) | 1.10237 ± 0.0172255 (W 0.258539) | - | 🔵 colmat 14.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.132765 ± 0.000752715 (W 0.000833073) | 0.251722 ± 0.00419102 (W 0.0117877) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.34203 ± 0.00269346 (W 0.00168247) | 0.792726 ± 0.00488832 (W 0.00240955) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.34818 ± 0.00255453 (W 0.00157743) | 0.540843 ± 0.00182719 (W 0.00251525) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 8.33478 ± 0.0412962 (W 0.0113674) | 10.4076 ± 0.0854443 (W 0.00905917) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.6759 ± 0.0873565 (W 0.0324636) | 29.6001 ± 15.9405 (W 1.33325) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 9.50652 ± 0.0146396 (W 0.0227952) | 31.8275 ± 0.157399 (W 0.0751291) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.64758 ± 0.0229353 (W 0.0285109) | 15.9023 ± 1.33972 (W 0.0334395) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.238593 ± 0.00150364 (W 0.00135323) | 0.508624 ± 0.000563678 (W 0.00197534) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.369818 ± 0.00202705 (W 0.00187439) | 0.829545 ± 0.00510482 (W 0.00163755) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.290131 ± 0.000641652 (W 0.00128135) | 0.355699 ± 0.00238923 (W 0.00110527) | 0.29713 ± 0.00419602 (W 0.00107064) | 🔵 colmat 1.23× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.32893 ± 0.00123662 (W 0.00132783) | 0.392658 ± 0.00278312 (W 0.00159323) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.56363 ± 0.0392164 (W 0.00947469) | 8.48647 ± 0.0205816 (W 0.781563) | 13.4088 ± 0.013593 (W 0.014195) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.07036 ± 0.0737983 (W 0.0112365) | 8.0712 ± 0.34144 (W 0.328515) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.40551 ± 0.186812 (W 0.00749774) | 7.7874 ± 0.655483 (W 0.0157268) | 9.65159 ± 0.0746272 (W 0.0101515) | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.82 of the difference) | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 7.02692 ± 0.0117872 (W 0.00840218) | 8.39039 ± 0.0284263 (W 0.0289575) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.137726 ± 0.000510979 (W 0.000375176) | 0.186074 ± 0.0171956 (W 0.0247742) | 0.397408 ± 0.00262355 (W 0.00181387) | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 2.89× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.166245 ± 0.00011576 (W 0.000385632) | 0.213813 ± 0.010569 (W 0.0245795) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.491524 ± 0.00144576 (W 0.00211608) | 1.09906 ± 0.000551644 (W 0.00164858) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.525144 ± 0.000786435 (W 0.00152514) | 1.09446 ± 0.00308532 (W 0.00162481) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 21.2128 ± 0.112361 (W 0.0580278) | 41.5808 ± 0.138294 (W 0.0565642) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.1056 ± 0.821002 (W 0.0261508) | 39.1963 ± 0.105346 (W 0.0913985) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 19.1335 ± 0.209214 (W 0.0228464) | 20.9676 ± 0.0768949 (W 0.053745) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.8343 ± 0.0399734 (W 0.0927226) | 20.7554 ± 2.17316 (W 0.047117) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.445007 ± 0.00306731 (W 0.00227669) | 1.49667 ± 0.0488588 (W 0.00619878) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.450666 ± 0.00248087 (W 0.00158909) | 1.50931 ± 0.0197736 (W 0.0095058) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.354329 ± 0.00118993 (W 0.00175995) | 0.833474 ± 0.035024 (W 0.00788568) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.385198 ± 0.00312148 (W 0.00135789) | 0.462946 ± 0.00391523 (W 0.00171344) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.62415 ± 0.447726 (W 0.00806048) | 54.7386 ± 51.3165 (W 0.396477) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 7.99557 ± 0.0792461 (W 0.0430634) | 13.5362 ± 4.57634 (W 0.768621) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 8.89522 ± 0.190108 (W 0.0180589) | 41.8947 ± 0.296194 (W 0.168244) | - | 🔵 colmat 4.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.2966 ± 0.260597 (W 0.030018) | 17.3763 ± 0.195352 (W 0.0365699) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.167645 ± 0.0032 (W 0.0011587) | 0.789446 ± 0.254906 (W 0.269861) | - | 🔵 colmat 4.71× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.232193 ± 0.0042624 (W 0.001268) | 0.295991 ± 0.0311404 (W 0.0308506) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.562973 ± 0.0019068 (W 0.00180442) | 1.7837 ± 0.0583234 (W 0.0223894) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.585922 ± 0.0108982 (W 0.00227991) | 1.1794 ± 0.00617113 (W 0.00176625) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 18.1424 ± 0.0339439 (W 0.0282866) | 20.7433 ± 4.09153 (W 0.0626872) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 23.0962 ± 0.492867 (W 0.0419605) | 49.4593 ± 100.258 (W 0.130979) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 21.0152 ± 0.391998 (W 0.0311078) | 56.563 ± 0.371458 (W 0.0782449) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.8959 ± 0.418675 (W 0.0565782) | 33.7103 ± 3.81869 (W 0.0500159) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.418647 ± 0.00168143 (W 0.00123699) | 1.06294 ± 0.00459218 (W 0.00248534) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.521724 ± 0.00287026 (W 0.00148156) | 1.66805 ± 0.0613665 (W 0.00832304) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086627 ± 0.000420159 (W 0.000877205) | 0.155995 ± 0.000855102 (W 0.00151132) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094997 ± 0.000343381 (W 0.000418248) | 0.162325 ± 0.00205383 (W 0.00110738) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.02305 ± 0.000740744 (W 0.00359428) | 1.60362 ± 0.0576463 (W 0.0930262) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.13998 ± 0.00684557 (W 0.0045361) | 1.80708 ± 0.050106 (W 0.111015) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.3946 ± 0.0110064 (W 0.00265549) | 2.5068 ± 0.00442842 (W 0.0128839) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.54342 ± 0.0127074 (W 0.00448756) | 2.63595 ± 0.00723794 (W 0.0109268) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050368 ± 0.000320625 (W 0.000306451) | 0.074378 ± 0.00586267 (W 0.00744269) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057438 ± 0.000196044 (W 0.00030694) | 0.083807 ± 0.00104406 (W 0.00986807) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.206704 ± 0.00887042 (W 0.00577033) | 0.31722 ± 0.00201099 (W 0.00185251) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.211004 ± 0.000692955 (W 0.00162122) | 0.300251 ± 0.000191808 (W 0.00101044) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.39278 ± 0.0355745 (W 0.0119934) | 12.3543 ± 0.0290236 (W 0.0287179) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.96971 ± 0.0627883 (W 0.00749842) | 11.6944 ± 0.198936 (W 0.033151) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.96178 ± 0.0239461 (W 0.0385232) | 6.24082 ± 0.0204141 (W 0.0126184) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.69715 ± 0.0411115 (W 0.0850386) | 5.91329 ± 0.0172682 (W 0.00642452) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.33636 ± 0.0396655 (W 0.00158856) | 0.552933 ± 0.00483575 (W 0.00262053) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.296151 ± 0.00151302 (W 0.00127787) | 0.541723 ± 0.00591862 (W 0.00352029) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.137846 ± 0.00177684 (W 0.00185468) | 0.520224 ± 0.00614413 (W 0.00634435) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160965 ± 0.00305424 (W 0.000519346) | 0.196804 ± 0.0012766 (W 0.005197) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.965909 ± 0.00730665 (W 0.00432578) | 22.6597 ± 1.64454 (W 5.01926) | - | 🔵 colmat 23.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.33468 ± 0.0122706 (W 0.063154) | 7.58149 ± 0.335667 (W 0.163209) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.07148 ± 0.0140026 (W 0.0165738) | 15.8502 ± 0.109841 (W 0.0563769) | - | 🔵 colmat 7.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.88125 ± 0.024281 (W 0.0217491) | 4.88764 ± 0.0251163 (W 0.0109691) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.051548 ± 0.000445332 (W 0.00069776) | 1.06862 ± 0.263194 (W 0.257291) | - | 🔵 colmat 20.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126716 ± 0.00145372 (W 0.00035843) | 0.224313 ± 0.00728822 (W 0.0121958) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.264522 ± 0.000767876 (W 0.00139745) | 0.598631 ± 0.0040965 (W 0.00266051) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.280201 ± 0.00132334 (W 0.00232626) | 0.33494 ± 0.00251334 (W 0.0040301) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.51654 ± 0.00163327 (W 0.00903173) | 6.34484 ± 0.0945386 (W 0.00756763) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.20686 ± 0.050796 (W 0.0626883) | 21.6691 ± 2.93574 (W 0.172217) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.69067 ± 0.0284274 (W 0.045558) | 18.9895 ± 0.033278 (W 0.0465528) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.00388 ± 0.0500544 (W 0.0539112) | 8.17137 ± 0.0234889 (W 0.0109179) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.173425 ± 0.00147482 (W 0.00148842) | 0.301481 ± 0.000558957 (W 0.00185266) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.363479 ± 0.000453332 (W 0.00210487) | 0.689369 ± 0.00190934 (W 0.00234022) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.227013 ± 0.0029186 (W 0.000790139) | 0.246072 ± 0.0016401 (W 0.00154471) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.245383 ± 0.000762798 (W 0.00119968) | 0.263442 ± 0.000837447 (W 0.00149091) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.65029 ± 0.0424424 (W 0.00650701) | 3.42222 ± 0.035944 (W 0.273206) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.87352 ± 0.0649158 (W 0.0164887) | 3.61558 ± 0.101125 (W 0.199608) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 4.12517 ± 0.0115196 (W 0.0101481) | 4.66493 ± 0.0139238 (W 0.00495674) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.40353 ± 0.0452641 (W 0.0108416) | 4.86962 ± 0.0107345 (W 0.00790913) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.095227 ± 0.000887938 (W 0.000257158) | 0.150236 ± 0.019629 (W 0.0146591) | - | 🔵 colmat 1.58× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109986 ± 0.000395509 (W 0.000307308) | 0.134966 ± 0.0190703 (W 0.0215128) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.346289 ± 0.00893296 (W 0.00230143) | 0.605891 ± 0.000295314 (W 0.00214188) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.370588 ± 0.00645311 (W 0.00144516) | 0.609791 ± 0.00132787 (W 0.00110017) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.9068 ± 0.09746 (W 0.0177688) | 23.7705 ± 0.101718 (W 0.0241843) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.0378 ± 0.0783147 (W 0.0113683) | 22.5933 ± 0.134195 (W 0.0332291) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.6812 ± 0.241415 (W 0.0153821) | 11.7851 ± 0.196531 (W 0.0151294) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.6395 ± 0.260147 (W 0.0224006) | 11.7455 ± 0.198175 (W 0.0103207) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.3383 ± 0.000215484 (W 0.00140103) | 0.799606 ± 0.00287653 (W 0.00301147) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.34313 ± 0.00120075 (W 0.00233638) | 0.796836 ± 0.00157216 (W 0.00224606) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.292361 ± 0.00207201 (W 0.000875158) | 0.61547 ± 0.000512081 (W 0.00307719) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31819 ± 0.00091 (W 0.00123898) | 0.31443 ± 0.00273401 (W 0.00257702) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.87919 ± 0.185093 (W 0.00811877) | 38.0993 ± 8.66985 (W 7.27112) | - | 🔵 colmat 13.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.4227 ± 0.0375131 (W 0.054501) | 11.0525 ± 15.5593 (W 0.111016) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.08292 ± 0.0152148 (W 0.0151572) | 21.7282 ± 0.121889 (W 0.0676609) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.99754 ± 0.106214 (W 0.0150178) | 8.98299 ± 0.0356215 (W 0.0295694) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.116367 ± 0.00106444 (W 0.00159665) | 1.19193 ± 0.265581 (W 0.269171) | - | 🔵 colmat 10.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.188534 ± 0.000225389 (W 0.000972114) | 0.273352 ± 0.0135469 (W 0.00881304) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.422517 ± 0.00710609 (W 0.00206905) | 0.877654 ± 0.020823 (W 0.00335444) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.448247 ± 0.000227597 (W 0.00277285) | 0.66413 ± 0.00257364 (W 0.00261896) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.29008 ± 0.0339934 (W 0.00641588) | 13.9882 ± 2.03781 (W 0.0274727) | - | 🔵 colmat 1.51× faster than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.5863 ± 0.284742 (W 0.0429529) | 42.785 ± 6.68497 (W 0.144045) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.6055 ± 0.201662 (W 0.0268233) | 32.8437 ± 0.761508 (W 0.0892774) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.1696 ± 0.211988 (W 0.0193549) | 17.6815 ± 1.15725 (W 0.0350887) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.260272 ± 0.00099985 (W 0.00259407) | 0.570343 ± 0.000880561 (W 0.0023627) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.417958 ± 0.0112679 (W 0.00393201) | 0.946581 ± 0.00379258 (W 0.00150643) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `a5295a04167f058429b92d047168e0f8ea4c0345`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `8e9b3404b5af6c915b0f43ce7e40a4011cd727c42d105b58fecc62414b6492d0`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridrect-4t-r3-j10280 --job-id 10280 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T020153Z-p378.1-516-after-gridrect-4t-r3-j10280/`

**What was measured**

The `colmat-rs#516 lu/full_piv_lu/solve 4T/8T declared grid, order f and c, four native dtypes, ABBA 3 rounds` workload, declared in `benchmarks/suites/p378-516-grid.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2930926.13 kHz, median 2970303.5 kHz; max 44.625 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1193 sample(s))  **WARNING: run0-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (93 sample(s) across 3 cell(s); recorded; run kept).**
</details>

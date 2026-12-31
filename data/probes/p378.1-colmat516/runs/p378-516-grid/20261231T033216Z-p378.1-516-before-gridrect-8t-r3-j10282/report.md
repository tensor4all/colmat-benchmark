# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T03:38:09.073894Z`
- colmat (fork, measured) commit: `460d103b6dafff60850a99233decaecf7a1550cf`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.31%, worst 341.41% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 50 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.45%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.109017 ± 0.000568402 (W 0.000335676) | 0.212833 ± 0.00170826 (W 0.00165749) | 0.105116 ± 0.000491732 (W 0.00126226) | 🔵 colmat 1.95× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128176 ± 0.000706463 (W 0.000595172) | 0.231173 ± 0.00110689 (W 0.00144362) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.865123 ± 0.00126805 (W 0.00619042) | 1.74312 ± 0.0135233 (W 0.0533685) | 4.62243 ± 0.0116754 (W 0.00598459) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 5.34× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.14035 ± 0.00189314 (W 0.0018999) | 1.85369 ± 0.0716336 (W 0.0548721) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.49963 ± 0.0429268 (W 0.00210306) | 3.36913 ± 0.00491543 (W 0.00954836) | 1.89511 ± 0.0213681 (W 0.00282898) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 1.79487 ± 0.00197352 (W 0.00429001) | 3.71456 ± 0.135332 (W 0.0147449) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.039069 ± 0.000260263 (W 0.00027482) | 0.069598 ± 0.00145789 (W 0.00339425) | 0.256182 ± 0.00307939 (W 0.00194708) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 6.56× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.055908 ± 0.000245153 (W 0.000242661) | 0.088667 ± 0.000752861 (W 0.00487199) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.269951 ± 0.000913997 (W 0.0013059) | 0.540631 ± 0.00935315 (W 0.0072393) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.292431 ± 0.00056723 (W 0.00172976) | 0.487784 ± 0.00160845 (W 0.00138934) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.05485 ± 0.0581224 (W 0.00738705) | 18.2234 ± 0.120363 (W 0.0510257) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.72349 ± 0.0596218 (W 0.00693046) | 17.2818 ± 0.0989438 (W 0.03449) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.30853 ± 0.00783495 (W 0.0164749) | 7.01405 ± 1.93948 (W 0.0298553) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.20378 ± 0.0107645 (W 0.011621) | 6.96145 ± 0.542083 (W 0.0694237) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.31031 ± 0.000334605 (W 0.0012637) | 0.725088 ± 0.00306057 (W 0.000696182) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.316901 ± 0.0018695 (W 0.00146533) | 0.682957 ± 0.00550553 (W 0.00647779) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.158825 ± 0.000321455 (W 0.0014216) | 0.63064 ± 0.0036614 (W 0.00828254) | - | 🔵 colmat 3.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.184244 ± 0.00342843 (W 0.00103437) | 0.286501 ± 0.00293446 (W 0.00282534) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.12852 ± 0.0689609 (W 0.00765725) | 30.8626 ± 8.9407 (W 0.0942992) | - | 🔵 colmat 27.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.16306 ± 0.0514737 (W 0.0353738) | 34.2969 ± 35.2744 (W 1.01765) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.89378 ± 0.0017818 (W 0.00580948) | 22.1347 ± 0.0254585 (W 0.0768793) | - | 🔵 colmat 11.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.9109 ± 0.0383464 (W 0.057217) | 7.71628 ± 0.0123812 (W 0.024354) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.061878 ± 0.000512282 (W 0.000622238) | 0.63847 ± 0.00733844 (W 0.00339857) | - | 🔵 colmat 10.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.126466 ± 0.00515392 (W 0.000358965) | 0.234982 ± 0.00139658 (W 0.00316249) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.31014 ± 0.0021416 (W 0.00176221) | 0.793086 ± 0.0061304 (W 0.00272779) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.34272 ± 0.00781475 (W 0.00215171) | 0.544253 ± 0.00341204 (W 0.0031244) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.82036 ± 0.0139515 (W 0.00488946) | 7.2642 ± 3.09152 (W 0.0175345) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.56481 ± 0.111158 (W 0.038082) | 23.8718 ± 0.817413 (W 0.270164) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.72882 ± 0.0151628 (W 0.0101932) | 27.3737 ± 0.0378033 (W 0.0372301) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.47629 ± 0.0485172 (W 0.0664276) | 10.8625 ± 3.15889 (W 0.0620057) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.238323 ± 0.00118723 (W 0.00108767) | 0.511052 ± 0.00207233 (W 0.0028168) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.367827 ± 0.00143506 (W 0.00220745) | 0.823605 ± 0.555626 (W 0.00491968) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.268432 ± 0.00149061 (W 0.0012235) | 0.354708 ± 0.00309845 (W 0.00212067) | 0.258902 ± 0.00240807 (W 0.00309671) | 🔵 colmat 1.32× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.305791 ± 0.00273538 (W 0.00205535) | 0.390818 ± 0.00644291 (W 0.00157953) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.4408 ± 0.00836403 (W 0.00734842) | 4.34335 ± 0.0251865 (W 0.117983) | 10.6263 ± 0.0226347 (W 0.00979472) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 4.35× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 2.98927 ± 0.0112485 (W 0.00628012) | 4.74646 ± 0.0805666 (W 0.116856) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.69828 ± 0.107568 (W 0.00574957) | 6.51349 ± 0.349308 (W 0.0183491) | 6.81521 ± 0.851701 (W 0.0178452) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` (marginal: spread 0.80 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.1601 ± 0.193348 (W 0.0104662) | 7.10872 ± 0.264268 (W 0.00870645) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.086297 ± 0.000314802 (W 0.000170374) | 0.125286 ± 0.000626844 (W 0.00365662) | 0.342549 ± 0.00447295 (W 0.000977573) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.97× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.119597 ± 0.000742765 (W 0.000456771) | 0.158735 ± 0.000785905 (W 0.00259851) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.419487 ± 0.000589237 (W 0.00284861) | 1.1206 ± 0.0023988 (W 0.00156012) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.464935 ± 0.00527304 (W 0.00248597) | 1.12551 ± 0.018851 (W 0.00159016) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 11.769 ± 0.223257 (W 0.0213931) | 32.1216 ± 0.176952 (W 0.0775671) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 11.0858 ± 0.634227 (W 0.0213371) | 30.7938 ± 0.107293 (W 0.0597669) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.0683 ± 0.0202419 (W 0.0142142) | 13.3997 ± 3.39071 (W 0.0505927) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.4012 ± 0.0279939 (W 0.0161495) | 14.8661 ± 0.681808 (W 0.0397679) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.357139 ± 0.00615871 (W 0.00241136) | 1.45 ± 0.0594518 (W 0.00936993) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.382638 ± 0.00272061 (W 0.00161999) | 1.50615 ± 0.0456496 (W 0.00814372) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.31981 ± 0.00310643 (W 0.00163253) | 0.848301 ± 0.0565071 (W 0.00788368) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.372959 ± 0.00141632 (W 0.00164739) | 0.454796 ± 0.00343949 (W 0.00193697) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.61278 ± 0.149248 (W 0.00632677) | 22.4014 ± 6.76673 (W 3.4375) | - | 🔵 colmat 8.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.73502 ± 0.134665 (W 0.0549382) | 68.7381 ± 40.3624 (W 0.0914478) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.8755 ± 0.0238464 (W 0.0153683) | 39.5813 ± 0.0833391 (W 0.0899022) | - | 🔵 colmat 6.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.97031 ± 0.0906064 (W 0.0585922) | 15.9041 ± 0.0163289 (W 0.0212988) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.114936 ± 0.00234308 (W 0.000713947) | 0.686719 ± 0.0174068 (W 0.0127468) | - | 🔵 colmat 5.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.193384 ± 0.00127404 (W 0.00119313) | 0.262222 ± 0.0682908 (W 0.00189654) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.481185 ± 0.00327672 (W 0.00171183) | 1.72784 ± 0.0543022 (W 0.0225697) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.533484 ± 0.00647592 (W 0.00129604) | 1.20436 ± 0.00557433 (W 0.00219776) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.0048 ± 0.0129982 (W 0.0181231) | 19.8004 ± 4.24794 (W 0.0324671) | - | 🔵 colmat 1.98× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 14.3917 ± 0.599761 (W 0.108489) | 44.065 ± 8.27315 (W 2.57508) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 12.1425 ± 0.0338186 (W 0.0343309) | 46.7683 ± 0.285037 (W 0.176332) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.9856 ± 0.0788746 (W 0.0319116) | 27.2425 ± 1.65271 (W 0.0733903) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.352229 ± 0.0050299 (W 0.00194977) | 1.07202 ± 0.0075378 (W 0.00130517) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.450746 ± 0.0014609 (W 0.00169064) | 1.64999 ± 0.114481 (W 0.00994958) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086428 ± 0.000415977 (W 0.000844434) | 0.158035 ± 0.000920652 (W 0.00184031) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095607 ± 0.000888819 (W 0.00071827) | 0.167455 ± 9.49052e-05 (W 0.00205739) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.583571 ± 0.00152364 (W 0.00320833) | 1.06993 ± 0.0212534 (W 0.038634) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.701018 ± 0.00924037 (W 0.00750529) | 1.22973 ± 0.0112147 (W 0.0260286) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.13292 ± 0.00919931 (W 0.00802204) | 2.38325 ± 0.0107287 (W 0.00856272) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28962 ± 0.00239865 (W 0.00433988) | 2.57584 ± 0.05862 (W 0.00661148) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034689 ± 0.000120554 (W 0.000208926) | 0.058428 ± 0.00380369 (W 0.00404683) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.043419 ± 0.000304566 (W 0.000505992) | 0.072028 ± 0.000998229 (W 0.00192873) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.216854 ± 0.000780769 (W 0.00187272) | 0.31724 ± 0.000970974 (W 0.00166043) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.225593 ± 0.000931826 (W 0.00135831) | 0.30112 ± 0.000931171 (W 0.00123585) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 3.13102 ± 0.032298 (W 0.0149433) | 10.1457 ± 0.0464043 (W 0.0218089) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.9481 ± 0.168488 (W 0.00738667) | 9.78714 ± 0.0228709 (W 0.0290617) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 3.41224 ± 0.0153367 (W 0.0272228) | 4.75792 ± 0.20234 (W 0.00795724) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.34753 ± 0.0231938 (W 0.0115818) | 4.66963 ± 0.0831941 (W 0.00727821) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31176 ± 0.0700511 (W 0.00137267) | 0.545964 ± 0.00171036 (W 0.00482524) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30569 ± 0.0010311 (W 0.00134673) | 0.536433 ± 0.00434123 (W 0.00888032) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.128996 ± 0.00111635 (W 0.000627597) | 0.545303 ± 0.00226011 (W 0.0057332) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160925 ± 0.00121347 (W 0.000678233) | 0.201354 ± 0.00328575 (W 0.00480606) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.650001 ± 0.0322955 (W 0.00312708) | 12.9417 ± 3.66987 (W 2.51906) | - | 🔵 colmat 19.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.94351 ± 0.0748047 (W 0.047648) | 7.01947 ± 0.980162 (W 0.0501094) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.527 ± 0.00911871 (W 0.015357) | 15.8281 ± 0.100737 (W 0.0302035) | - | 🔵 colmat 10.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.56008 ± 0.042224 (W 0.0308437) | 4.72937 ± 0.0409095 (W 0.0161838) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.043868 ± 0.000260225 (W 0.000697077) | 0.62001 ± 0.0054579 (W 0.104823) | - | 🔵 colmat 14.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110927 ± 0.000326492 (W 0.000474681) | 0.209874 ± 0.00129504 (W 0.00128568) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.263152 ± 0.00160718 (W 0.00215461) | 0.593002 ± 0.00155678 (W 0.00342031) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.284921 ± 0.00210861 (W 0.00130808) | 0.34158 ± 0.00459226 (W 0.00652147) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 2.95691 ± 0.0043743 (W 0.00241542) | 4.69169 ± 0.179309 (W 0.013334) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.18783 ± 0.0545317 (W 0.0393262) | 16.3557 ± 31.7185 (W 0.171859) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 3.80703 ± 0.00401199 (W 0.0100144) | 16.7268 ± 0.0866949 (W 0.0272671) | - | 🔵 colmat 4.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.59863 ± 0.00759755 (W 0.0300911) | 6.83069 ± 0.0234413 (W 0.00881437) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.182494 ± 0.000907873 (W 0.00114893) | 0.302081 ± 0.000114849 (W 0.00218631) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.377348 ± 0.000631799 (W 0.00112373) | 0.68232 ± 0.0058609 (W 0.00271814) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.221634 ± 0.00162718 (W 0.00185989) | 0.251552 ± 0.00108316 (W 0.0014333) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.240563 ± 0.000472398 (W 0.00145744) | 0.270901 ± 0.00201508 (W 0.00139675) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.46259 ± 0.00498441 (W 0.00261794) | 1.98998 ± 0.0378568 (W 0.0496638) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.73073 ± 0.0050604 (W 0.00820084) | 2.28346 ± 0.0841814 (W 0.0837947) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 3.49573 ± 0.0145712 (W 0.0110219) | 4.12582 ± 0.0871564 (W 0.00934855) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.79314 ± 0.00881334 (W 0.00897351) | 4.39981 ± 0.0643628 (W 0.0068983) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.061309 ± 0.000334156 (W 0.000200288) | 0.096837 ± 0.000855381 (W 0.00278121) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.077668 ± 7.50555e-05 (W 0.000451263) | 0.113917 ± 0.00126244 (W 0.00596903) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.31858 ± 0.00311437 (W 0.0034181) | 0.606842 ± 0.00178317 (W 0.00274938) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.34337 ± 0.00230595 (W 0.0032954) | 0.611442 ± 0.00171565 (W 0.00197299) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.59899 ± 0.022307 (W 0.00800707) | 19.0362 ± 0.0335123 (W 0.084851) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.53919 ± 0.123182 (W 0.00560537) | 18.2859 ± 0.0460813 (W 0.0260145) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.34614 ± 0.0102404 (W 0.00822515) | 7.96368 ± 1.0887 (W 0.0126471) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.53397 ± 0.0147338 (W 0.0195385) | 7.94251 ± 0.116687 (W 0.0060026) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.319491 ± 0.0011342 (W 0.00161158) | 0.809346 ± 0.00097588 (W 0.00295759) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.327421 ± 0.000663664 (W 0.00139393) | 0.803706 ± 0.00603241 (W 0.00867241) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.269162 ± 0.00200488 (W 0.00191055) | 0.63681 ± 0.00300047 (W 0.0027491) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.307681 ± 0.000406789 (W 0.00862902) | 0.32521 ± 0.00109947 (W 0.00126094) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.5745 ± 0.04686 (W 0.00511322) | 21.6646 ± 1.64709 (W 0.186469) | - | 🔵 colmat 13.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.40987 ± 0.0360227 (W 0.018161) | 12.1777 ± 4.99369 (W 0.0499314) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 3.98634 ± 0.0131271 (W 0.00461846) | 21.0812 ± 0.146369 (W 0.0293198) | - | 🔵 colmat 5.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.54087 ± 0.0214315 (W 0.0869881) | 8.4313 ± 0.00986186 (W 0.0270466) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.088897 ± 0.00109124 (W 0.000849929) | 0.698208 ± 0.0036611 (W 0.0158086) | - | 🔵 colmat 7.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.149185 ± 0.000584842 (W 0.000442554) | 0.252982 ± 0.0452692 (W 0.00776007) | - | 🔵 colmat 1.70× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.370428 ± 0.00112348 (W 0.00230523) | 0.886543 ± 0.00430535 (W 0.00370998) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.414717 ± 0.00209449 (W 0.00172371) | 0.66716 ± 0.00147655 (W 0.00482561) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.30267 ± 0.0174237 (W 0.00486877) | 7.5763 ± 0.105491 (W 0.0197017) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.08742 ± 0.151602 (W 0.095606) | 36.791 ± 39.8745 (W 1.51687) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 6.81255 ± 0.0213011 (W 0.0112871) | 27.7929 ± 0.026403 (W 0.0384894) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.20515 ± 0.0109385 (W 0.0393473) | 11.9149 ± 0.0696518 (W 0.0287525) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.252662 ± 0.0008743 (W 0.00164395) | 0.572854 ± 0.0017709 (W 0.000831235) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.394929 ± 0.00112641 (W 0.00218224) | 0.95671 ± 0.000809717 (W 0.00279707) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `88b0cb4b5113b998a7ff22fe98bfb0a15584790388db971692d3c73061d654d3`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridrect-8t-r3-j10282 --job-id 10282 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T033216Z-p378.1-516-before-gridrect-8t-r3-j10282/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2937746.938 kHz, median 2971270.0 kHz; max 49.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1177 sample(s))  **WARNING: run0-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (86 sample(s) across 3 cell(s); recorded; run kept).**
</details>

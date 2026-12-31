# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T02:01:46.142430Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.97%, worst 130.14% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 36 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.43%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111506 ± 0.00054896 (W 0.000521855) | 0.212783 ± 0.000639922 (W 0.00119203) | 0.108557 ± 0.000353034 (W 0.000984998) | 🔵 colmat 1.91× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128776 ± 0.000581922 (W 0.000435063) | 0.228563 ± 0.00150742 (W 0.00104382) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.54164 ± 0.00512449 (W 0.00529042) | 2.85287 ± 0.0923944 (W 0.214366) | 5.63759 ± 0.00989873 (W 0.00653553) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 3.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.76223 ± 0.0010541 (W 0.00337876) | 2.84956 ± 0.0158778 (W 0.158024) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.05616 ± 0.012064 (W 0.00299194) | 3.66657 ± 0.00217221 (W 0.00455699) | 2.82823 ± 0.0781372 (W 0.00341188) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.23254 ± 0.0242137 (W 0.00839557) | 3.89138 ± 0.00525921 (W 0.00970413) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.058638 ± 0.000414802 (W 0.000184573) | 0.084198 ± 0.0160154 (W 0.010698) | 0.275472 ± 0.00226058 (W 0.000933483) | · | 🔵 colmat 4.70× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071908 ± 0.000506491 (W 0.000294549) | 0.099247 ± 0.00724525 (W 0.010706) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.274462 ± 0.00226074 (W 0.0032709) | 0.526484 ± 0.00985958 (W 0.00178857) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.287301 ± 0.0012115 (W 0.00172528) | 0.487205 ± 0.000671387 (W 0.00783564) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.61013 ± 0.0633652 (W 0.0109919) | 22.6528 ± 0.0229299 (W 0.0249993) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.50006 ± 0.1201 (W 0.00943358) | 20.8704 ± 0.123552 (W 0.0449058) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.7748 ± 0.0307588 (W 0.0155332) | 10.4457 ± 0.689023 (W 0.0599833) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.29951 ± 0.00719466 (W 0.0140304) | 9.8242 ± 0.200737 (W 0.0447624) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32244 ± 0.00143996 (W 0.00181716) | 0.721108 ± 0.000793788 (W 0.00192994) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.32012 ± 0.0029636 (W 0.00117896) | 0.683089 ± 0.000705502 (W 0.00361397) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.174345 ± 0.00281391 (W 0.00644354) | 0.595122 ± 0.00550025 (W 0.00743039) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.184665 ± 0.000932288 (W 0.00158023) | 0.285561 ± 0.00469788 (W 0.00199255) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.70194 ± 0.102761 (W 0.00817159) | 36.463 ± 11.8635 (W 7.77292) | - | 🔵 colmat 21.42× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.073 ± 0.105826 (W 0.0142991) | 12.3519 ± 8.4538 (W 0.466514) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.75059 ± 0.0404535 (W 0.0055312) | 22.7186 ± 0.193646 (W 0.0389543) | - | 🔵 colmat 8.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.43819 ± 0.152284 (W 0.0275406) | 7.98622 ± 0.0308279 (W 0.0271545) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.076037 ± 0.00124451 (W 0.00203205) | 1.09307 ± 0.272309 (W 0.24685) | - | 🔵 colmat 14.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.136005 ± 0.00288881 (W 0.000512723) | 0.250312 ± 0.00996615 (W 0.0113381) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.34755 ± 0.00129919 (W 0.00176886) | 0.794886 ± 0.00839603 (W 0.00583034) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.346529 ± 0.000871264 (W 0.00232337) | 0.555532 ± 0.0089412 (W 0.00785636) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 8.30962 ± 0.00179688 (W 0.00812421) | 10.5028 ± 0.0166387 (W 0.0117837) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5656 ± 0.0399429 (W 0.0569449) | 43.3192 ± 18.0577 (W 0.192465) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 9.52312 ± 0.0229456 (W 0.0147252) | 31.9929 ± 0.150456 (W 0.126823) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.70156 ± 0.0468089 (W 0.0769856) | 16.0329 ± 0.0469252 (W 0.0553198) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.240903 ± 0.000617333 (W 0.00273962) | 0.507945 ± 0.000428284 (W 0.00220918) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.382509 ± 0.00437098 (W 0.00388663) | 0.822725 ± 0.00936957 (W 0.00351426) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.276632 ± 0.00030315 (W 0.00157646) | 0.364439 ± 0.000605087 (W 0.00167577) | 0.295611 ± 0.00243644 (W 0.000934862) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31571 ± 0.000824239 (W 0.00169403) | 0.401787 ± 0.000970825 (W 0.00227782) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.49935 ± 0.0095622 (W 0.00827512) | 7.80714 ± 0.5233 (W 0.726685) | 13.3914 ± 0.0456139 (W 0.0133851) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 2.98× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.00707 ± 0.0135268 (W 0.00597613) | 8.52222 ± 0.0524799 (W 0.782295) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.27968 ± 0.0250592 (W 0.0209151) | 7.90806 ± 0.0389259 (W 0.0283853) | 9.55584 ± 0.0299265 (W 0.00902046) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 6.8592 ± 0.0478341 (W 0.00873814) | 8.45268 ± 0.0542132 (W 0.0207136) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.137555 ± 0.00021764 (W 0.000376242) | 0.158175 ± 0.0210836 (W 0.0228847) | 0.394318 ± 0.000578979 (W 0.0013585) | · | 🔵 colmat 2.87× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.166065 ± 0.000556175 (W 0.000505648) | 0.187444 ± 0.0160052 (W 0.0298996) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.490255 ± 0.00240712 (W 0.00198913) | 1.11749 ± 0.00316318 (W 0.000793768) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.524415 ± 0.00343914 (W 0.00231172) | 1.11789 ± 0.000443629 (W 0.00195394) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 21.2731 ± 0.433946 (W 0.0842426) | 41.5236 ± 0.35627 (W 0.0465899) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.022 ± 0.514331 (W 0.0246774) | 39.4873 ± 0.167862 (W 0.0558625) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.1287 ± 0.0973675 (W 0.0230074) | 21.1585 ± 0.01406 (W 0.0224034) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.8782 ± 0.0700702 (W 0.0294664) | 21.3037 ± 0.374128 (W 0.0776955) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.442677 ± 0.00491536 (W 0.00166003) | 1.5031 ± 0.00757055 (W 0.00869016) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.453236 ± 0.00339359 (W 0.00263847) | 1.49367 ± 0.0124742 (W 0.0066327) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.343949 ± 0.000372066 (W 0.00195867) | 0.895723 ± 0.022395 (W 0.00720215) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.382468 ± 0.000688808 (W 0.00168206) | 0.464026 ± 0.00241829 (W 0.00121813) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.64335 ± 0.00525468 (W 0.0143181) | 39.068 ± 7.36644 (W 6.68031) | - | 🔵 colmat 8.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.03431 ± 0.0544929 (W 0.0582762) | 48.4734 ± 23.6851 (W 1.07634) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 8.6837 ± 0.094385 (W 0.0297124) | 41.2115 ± 0.024059 (W 0.0932312) | - | 🔵 colmat 4.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.2839 ± 0.102772 (W 0.0691535) | 17.4575 ± 0.0733617 (W 0.0351804) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.165285 ± 0.0026334 (W 0.00088075) | 1.21257 ± 0.269534 (W 0.20175) | - | 🔵 colmat 7.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.241792 ± 0.000784188 (W 0.00132932) | 0.910752 ± 0.406597 (W 0.0324632) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.565062 ± 0.00533915 (W 0.00280061) | 1.74111 ± 0.0425929 (W 0.0180964) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.604872 ± 0.00336508 (W 0.00172357) | 1.19915 ± 0.00552482 (W 0.00141742) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 18.036 ± 0.0630849 (W 0.0181531) | 20.7809 ± 0.236527 (W 0.0327467) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 22.7261 ± 0.459401 (W 0.0530677) | 52.589 ± 7.79338 (W 1.12804) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 20.9227 ± 0.119029 (W 0.0411184) | 55.9296 ± 0.117756 (W 0.0526499) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.5999 ± 0.167621 (W 0.0445101) | 30.0192 ± 3.03806 (W 2.43137) | - | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.418108 ± 0.000570611 (W 0.00214442) | 1.063 ± 0.0033992 (W 0.00181186) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.534714 ± 0.00231651 (W 0.00170255) | 1.63494 ± 1.01984 (W 0.0237899) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086427 ± 0.000698737 (W 0.000627893) | 0.155335 ± 0.000675626 (W 0.000613234) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094547 ± 0.000342394 (W 0.000710106) | 0.163055 ± 0.000255016 (W 0.0010535) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.0295 ± 0.00576886 (W 0.00251025) | 1.59724 ± 0.092548 (W 0.0950116) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.13444 ± 0.00611782 (W 0.0022566) | 1.67548 ± 0.0793282 (W 0.074495) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.38307 ± 0.00827524 (W 0.00202322) | 2.52819 ± 0.00699588 (W 0.0127945) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.53904 ± 0.00544245 (W 0.00396973) | 2.6688 ± 0.00632861 (W 0.0085672) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050138 ± 0.000196817 (W 0.000295234) | 0.076387 ± 0.000807694 (W 0.0139203) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.056958 ± 0.000333182 (W 0.000259423) | 0.083537 ± 0.000446923 (W 0.0110169) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.208844 ± 0.00175308 (W 0.00392885) | 0.31803 ± 0.001239 (W 0.00169883) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.213553 ± 0.00154557 (W 0.00279888) | 0.300391 ± 0.000292973 (W 0.00102956) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.42398 ± 0.0171248 (W 0.00782529) | 12.4673 ± 0.124608 (W 0.0491499) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.01695 ± 0.0340953 (W 0.00759615) | 11.6991 ± 0.0839424 (W 0.0244985) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.96528 ± 0.0326832 (W 0.033003) | 6.19924 ± 0.0207837 (W 0.00755132) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.66121 ± 0.027416 (W 0.039104) | 5.90625 ± 0.0193389 (W 0.0181754) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.30344 ± 0.00127104 (W 0.000768713) | 0.544224 ± 0.00043763 (W 0.00121288) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.302771 ± 0.00303291 (W 0.000785532) | 0.531774 ± 0.00283803 (W 0.00511615) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.140106 ± 0.00239777 (W 0.00116042) | 0.518514 ± 0.00338961 (W 0.0056126) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160105 ± 0.000607481 (W 0.000756948) | 0.200093 ± 7.05006e-05 (W 0.0023708) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.963752 ± 0.00164842 (W 0.00425023) | 22.366 ± 0.123942 (W 4.96919) | - | 🔵 colmat 23.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.38212 ± 0.0112956 (W 0.0379727) | 7.16833 ± 0.12754 (W 0.153359) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.13424 ± 0.031922 (W 0.0235322) | 15.8171 ± 0.218084 (W 0.0369367) | - | 🔵 colmat 7.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.81048 ± 0.0193092 (W 0.0281683) | 4.89109 ± 0.0164885 (W 0.0145447) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.051788 ± 0.000136163 (W 0.00107996) | 1.08511 ± 0.265234 (W 0.248978) | - | 🔵 colmat 20.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126566 ± 0.000110604 (W 0.000562997) | 0.223623 ± 0.00553227 (W 0.00820229) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.269612 ± 0.00276156 (W 0.00351905) | 0.593052 ± 0.000988551 (W 0.00427457) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.282032 ± 0.0010074 (W 0.00156209) | 0.33604 ± 0.00155979 (W 0.00515473) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.49573 ± 0.00813545 (W 0.0102591) | 6.21589 ± 0.0105737 (W 0.0108941) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.29809 ± 0.0828129 (W 0.0344046) | 20.3545 ± 2.72573 (W 0.0251248) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.70551 ± 0.0121138 (W 0.0411424) | 19.1017 ± 0.0595645 (W 0.0552687) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.03255 ± 0.019751 (W 0.0316769) | 8.14226 ± 0.0230976 (W 0.0148046) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.175894 ± 0.00116006 (W 0.00166321) | 0.301361 ± 0.000490266 (W 0.00157938) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.370539 ± 0.00250404 (W 0.0014773) | 0.68176 ± 0.0025201 (W 0.00258239) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.228133 ± 0.00228369 (W 0.00156351) | 0.254042 ± 0.000907359 (W 0.00162455) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.245033 ± 0.000995575 (W 0.00182556) | 0.271722 ± 0.000206027 (W 0.00157939) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.64187 ± 0.00592419 (W 0.00652709) | 3.22555 ± 0.0963993 (W 0.209531) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.88458 ± 0.00663426 (W 0.00474906) | 3.62917 ± 0.201406 (W 0.214593) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 4.13593 ± 0.00734162 (W 0.00994496) | 4.72548 ± 0.00636823 (W 0.00770132) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.36231 ± 0.00723911 (W 0.00589516) | 4.9174 ± 0.0120782 (W 0.00956122) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.095387 ± 0.000270075 (W 0.000253867) | 0.121266 ± 0.0181975 (W 0.0153392) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109446 ± 0.000508262 (W 0.000274815) | 0.134316 ± 0.0110141 (W 0.0226926) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32529 ± 0.00188081 (W 0.00228271) | 0.604492 ± 0.000447635 (W 0.00146029) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.346769 ± 0.00164429 (W 0.000965909) | 0.608771 ± 0.000382867 (W 0.00188) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.8993 ± 0.0537276 (W 0.00941107) | 23.9486 ± 0.0282306 (W 0.130069) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 9.98061 ± 0.0281094 (W 0.0106136) | 22.542 ± 0.132889 (W 0.029432) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.2967 ± 0.0135061 (W 0.0123138) | 11.6327 ± 0.0435282 (W 0.00544855) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.2458 ± 0.00921056 (W 0.0155738) | 11.5944 ± 0.157314 (W 0.0104013) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.33605 ± 0.000573429 (W 0.00158413) | 0.804965 ± 0.00237121 (W 0.00241663) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.33974 ± 0.00132895 (W 0.00182723) | 0.804985 ± 0.00106694 (W 0.00154043) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.288472 ± 0.00198467 (W 0.00193128) | 0.612731 ± 0.00398525 (W 0.00179843) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31142 ± 0.000522242 (W 0.00195669) | 0.32206 ± 0.00184706 (W 0.00282641) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.73729 ± 0.0381657 (W 0.00416755) | 36.3419 ± 8.08442 (W 6.26852) | - | 🔵 colmat 13.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.56709 ± 0.0291438 (W 0.0129794) | 9.4634 ± 2.45621 (W 0.418895) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.01857 ± 0.0166659 (W 0.0118283) | 21.6786 ± 0.159224 (W 0.0448092) | - | 🔵 colmat 4.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.19883 ± 0.0380259 (W 0.0171674) | 9.04611 ± 0.0245992 (W 0.0247802) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.117377 ± 0.00120844 (W 0.00193968) | 1.19016 ± 0.271746 (W 0.263299) | - | 🔵 colmat 10.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.182685 ± 0.00173412 (W 0.000426611) | 0.292561 ± 0.0144986 (W 0.0186822) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.397188 ± 0.00383394 (W 0.00144389) | 0.879693 ± 0.00167703 (W 0.00309091) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.420037 ± 0.00168693 (W 0.00255395) | 0.664239 ± 0.00732935 (W 0.00408461) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.25312 ± 0.0075166 (W 0.0072034) | 11.4383 ± 0.0428076 (W 0.0137932) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.6869 ± 0.0267205 (W 0.162004) | 33.2812 ± 3.59966 (W 0.292771) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.1003 ± 0.0272483 (W 0.0151938) | 32.8188 ± 0.0208069 (W 0.0270748) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.9543 ± 0.00386707 (W 0.0416239) | 17.6026 ± 0.678778 (W 0.0995274) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.260032 ± 0.0003177 (W 0.00113988) | 0.569292 ± 0.000414045 (W 0.00169998) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.406768 ± 0.00146388 (W 0.00182477) | 0.950301 ± 0.00276703 (W 0.00224796) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridrect-4t-r3-j10280 --job-id 10280 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T015549Z-p378.1-516-before-gridrect-4t-r3-j10280/`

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
  - 4T: min 2000000 kHz, mean 2943033.11 kHz, median 2969981.0 kHz; max 44.75 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1184 sample(s))  **WARNING: run0-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (58 sample(s) across 3 cell(s); recorded; run kept).**
</details>

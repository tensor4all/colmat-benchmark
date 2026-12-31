# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T03:26:08.309341Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.17%, worst 829.97% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 48 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.43%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.110396 ± 0.000682144 (W 0.000807271) | 0.212253 ± 0.000299054 (W 0.0013672) | 0.105227 ± 0.000288023 (W 0.000891595) | 🔵 colmat 1.92× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128926 ± 0.000400666 (W 0.000726911) | 0.232672 ± 0.000372501 (W 0.00226602) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.884222 ± 0.00132247 (W 0.00244565) | 1.74656 ± 0.0327247 (W 0.0683895) | 4.63278 ± 0.00880252 (W 0.00616953) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 5.24× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.16077 ± 0.00334952 (W 0.00486386) | 1.83798 ± 0.00527825 (W 0.0532322) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.51892 ± 0.0592209 (W 0.00182537) | 3.37624 ± 0.191255 (W 0.00894226) | 1.90225 ± 0.00906466 (W 0.00272109) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 1.78837 ± 0.00419523 (W 0.00527588) | 3.7126 ± 0.112569 (W 0.0117663) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.038989 ± 0.000398037 (W 0.000284653) | 0.070278 ± 0.000910165 (W 0.00400357) | 0.257221 ± 0.000210191 (W 0.0016583) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 6.60× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.056718 ± 7.51465e-05 (W 0.000243564) | 0.089267 ± 0.00096033 (W 0.00314517) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.270232 ± 0.000337095 (W 0.00180037) | 0.524043 ± 0.0020182 (W 0.0015523) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.288551 ± 0.00415657 (W 0.00183896) | 0.485785 ± 0.000681934 (W 0.00143047) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.12551 ± 0.0975693 (W 0.0134904) | 18.1363 ± 0.026207 (W 0.0229503) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.71729 ± 0.0352881 (W 0.00583191) | 17.2026 ± 0.0242056 (W 0.0213496) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.33792 ± 0.0201442 (W 0.0211451) | 6.92536 ± 0.0484231 (W 0.032406) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.19956 ± 0.0166341 (W 0.00864353) | 7.7446 ± 0.941391 (W 0.0284707) | - | 🔵 colmat 1.49× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.30952 ± 0.00101425 (W 0.00127318) | 0.722867 ± 0.0090589 (W 0.0028323) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31568 ± 0.00136011 (W 0.00112168) | 0.681748 ± 0.00207202 (W 0.00396955) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.156865 ± 0.00146118 (W 0.0015336) | 0.615801 ± 0.0023351 (W 0.00624017) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.181624 ± 0.000569239 (W 0.000752768) | 0.284371 ± 0.00281953 (W 0.00219042) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.02818 ± 0.00852226 (W 0.00580643) | 20.4052 ± 13.6704 (W 0.082799) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.17242 ± 0.0119812 (W 0.0469765) | 7.76187 ± 26.9457 (W 0.233488) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.87752 ± 0.00752689 (W 0.00773494) | 22.149 ± 0.0709384 (W 0.0518579) | - | 🔵 colmat 11.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.91054 ± 0.0306305 (W 0.0335791) | 7.74958 ± 0.264142 (W 0.0266194) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.061978 ± 0.00074144 (W 0.000927863) | 0.63405 ± 0.00237037 (W 0.0104728) | - | 🔵 colmat 10.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.113806 ± 0.00269857 (W 0.000425864) | 0.241602 ± 0.00850423 (W 0.00410091) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.31338 ± 0.00326501 (W 0.00170838) | 0.793585 ± 0.0019886 (W 0.00353338) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.343319 ± 0.0013154 (W 0.00273829) | 0.550553 ± 0.00505112 (W 0.00197641) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.82355 ± 0.00745462 (W 0.0065893) | 7.96949 ± 1.35853 (W 0.0255105) | - | 🔵 colmat 1.65× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.86149 ± 0.062473 (W 0.0634299) | 23.3924 ± 2.84398 (W 0.151209) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.70145 ± 0.0317883 (W 0.0164955) | 27.2722 ± 0.0818751 (W 0.0163179) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.42327 ± 0.113649 (W 0.0783353) | 10.9582 ± 0.258009 (W 0.162479) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.239313 ± 0.00154666 (W 0.00134846) | 0.508814 ± 0.00208591 (W 0.00220175) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.366329 ± 0.00314017 (W 0.00150476) | 0.826913 ± 0.0033152 (W 0.00268469) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.279521 ± 0.00108987 (W 0.00127189) | 0.345479 ± 0.00115846 (W 0.0021785) | 0.259011 ± 0.000493863 (W 0.00152043) | 🔵 colmat 1.24× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.320829 ± 0.000857106 (W 0.000955215) | 0.381918 ± 0.00135692 (W 0.00150337) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.46345 ± 0.0147065 (W 0.00749562) | 4.36081 ± 0.0880363 (W 0.141626) | 10.6455 ± 0.0107325 (W 0.0152496) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 4.32× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 3.01076 ± 0.0205112 (W 0.0182123) | 4.71694 ± 0.131757 (W 0.19003) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 4.76795 ± 0.0622559 (W 0.00595889) | 6.38417 ± 0.0151014 (W 0.0151814) | 6.12742 ± 0.619142 (W 0.0190614) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.36804 ± 0.118614 (W 0.0083285) | 7.16556 ± 0.691084 (W 0.0211139) | - | 🔵 colmat 1.33× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.087447 ± 0.000372066 (W 0.000472948) | 0.124796 ± 0.000175784 (W 0.00423031) | 0.339379 ± 0.000901521 (W 0.00161291) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.88× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.121196 ± 0.00014 (W 0.000286475) | 0.158565 ± 0.00338616 (W 0.00799119) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.421466 ± 0.00246685 (W 0.00162649) | 1.10318 ± 0.00388577 (W 0.00196172) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.468245 ± 0.000743034 (W 0.00179834) | 1.09781 ± 0.00228789 (W 0.00168236) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 11.5206 ± 0.521849 (W 0.0219214) | 32.0703 ± 0.0513819 (W 0.0825573) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.9303 ± 0.653877 (W 0.0106785) | 30.812 ± 0.114165 (W 0.0430454) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.043 ± 0.135198 (W 0.0131286) | 13.0218 ± 3.63159 (W 0.030068) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3752 ± 0.0206164 (W 0.0328199) | 19.7869 ± 2.18126 (W 0.0346998) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.358348 ± 0.00611572 (W 0.00133083) | 1.488 ± 0.085989 (W 0.0115323) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.379668 ± 0.0261188 (W 0.00156304) | 1.42352 ± 0.0647633 (W 0.0144771) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32909 ± 0.00345095 (W 0.00128665) | 0.877863 ± 0.0428636 (W 0.00903051) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.378428 ± 0.00421534 (W 0.00124633) | 0.444416 ± 0.00343046 (W 0.00216478) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.68168 ± 0.05921 (W 0.00807158) | 22.1929 ± 7.54574 (W 0.204698) | - | 🔵 colmat 8.28× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.88697 ± 0.115204 (W 0.0295694) | 15.2278 ± 20.0596 (W 0.147657) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.03197 ± 0.0380937 (W 0.0178596) | 40.3056 ± 0.3764 (W 0.113311) | - | 🔵 colmat 6.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 9.20855 ± 0.0256194 (W 0.0524164) | 16.0925 ± 0.725386 (W 0.0237267) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.117567 ± 0.00168101 (W 0.000392403) | 0.681048 ± 0.0143244 (W 0.0104749) | - | 🔵 colmat 5.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.185214 ± 0.00301756 (W 0.00101297) | 0.290041 ± 0.707808 (W 0.00955356) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.480215 ± 0.000361576 (W 0.00193329) | 1.64463 ± 0.0963565 (W 0.0154764) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.523194 ± 0.00547638 (W 0.00271623) | 1.18136 ± 0.00775203 (W 0.00373713) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.0398 ± 0.025205 (W 0.0154262) | 15.2759 ± 2.51999 (W 0.0471788) | - | 🔵 colmat 1.52× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.4916 ± 0.688754 (W 0.0437542) | 40.0146 ± 32.919 (W 4.9403) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 12.1401 ± 0.0355536 (W 0.0215256) | 46.9978 ± 0.337053 (W 0.190736) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.2641 ± 0.0628341 (W 0.0327611) | 26.76 ± 4.04514 (W 2.34187) | - | 🔵 colmat 1.88× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.359259 ± 0.00300895 (W 0.0016574) | 1.07017 ± 0.00180408 (W 0.00204873) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.442966 ± 0.00292995 (W 0.0021824) | 1.65791 ± 0.23786 (W 0.00745946) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086437 ± 0.000873098 (W 0.000501617) | 0.157086 ± 0.00069544 (W 0.00168542) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095137 ± 0.000318957 (W 0.000510803) | 0.167295 ± 0.00125906 (W 0.00134292) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.585231 ± 0.00291462 (W 0.00200607) | 1.05984 ± 0.0320783 (W 0.0459303) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 0.691728 ± 0.0109602 (W 0.00289635) | 1.24148 ± 0.0180621 (W 0.0356229) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.13384 ± 0.00113121 (W 0.00212002) | 2.36025 ± 0.00418006 (W 0.00942946) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28972 ± 0.00777478 (W 0.00390876) | 2.52798 ± 0.00274502 (W 0.00805434) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034719 ± 0.000210373 (W 0.000129889) | 0.062958 ± 0.00247072 (W 0.00071286) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.043969 ± 0.00022723 (W 0.000565629) | 0.072087 ± 0.000697166 (W 0.00522017) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.212893 ± 0.00128146 (W 0.00125818) | 0.31841 ± 0.000669054 (W 0.00120529) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.232293 ± 0.00912009 (W 0.0059745) | 0.30177 ± 0.000846623 (W 0.00213539) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1` | 3.08639 ± 0.0102164 (W 0.00713865) | 10.1354 ± 0.0447127 (W 0.0206308) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.91616 ± 0.00376636 (W 0.00523978) | 9.77445 ± 0.0434185 (W 0.0335654) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.41446 ± 0.0225145 (W 0.0413236) | 4.69416 ± 0.0223602 (W 0.00349297) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.43072 ± 0.0494762 (W 0.0769842) | 4.65783 ± 0.0235995 (W 0.00492571) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.30647 ± 0.00317462 (W 0.00194956) | 0.548523 ± 0.00536721 (W 0.00451023) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30455 ± 0.00162371 (W 0.00127834) | 0.545363 ± 0.00173629 (W 0.00787466) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.128936 ± 0.000572212 (W 0.00094033) | 0.546272 ± 0.00625677 (W 0.00749682) | - | 🔵 colmat 4.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160604 ± 0.000709364 (W 0.00103415) | 0.197494 ± 0.00191628 (W 0.00536934) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.654169 ± 0.0194171 (W 0.00361508) | 13.0315 ± 1.66317 (W 0.455225) | - | 🔵 colmat 19.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.92732 ± 0.0327449 (W 0.346559) | 6.48563 ± 31.0153 (W 0.0784427) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.48295 ± 0.00567946 (W 0.0206609) | 15.8976 ± 0.0887809 (W 0.0210793) | - | 🔵 colmat 10.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.59908 ± 0.0374313 (W 0.0509008) | 4.73222 ± 0.0337188 (W 0.0112572) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.043799 ± 0.000555635 (W 0.000651131) | 0.6263 ± 0.00517258 (W 0.105225) | - | 🔵 colmat 14.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110996 ± 0.000306627 (W 0.0006571) | 0.212264 ± 0.00465142 (W 0.00292082) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.255942 ± 0.000581877 (W 0.00135357) | 0.599141 ± 0.00189677 (W 0.00336633) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.282011 ± 0.004173 (W 0.00343003) | 0.343739 ± 0.00387632 (W 0.00314184) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 2.95029 ± 0.0125512 (W 0.00778542) | 4.71404 ± 0.0673531 (W 0.00737097) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.19474 ± 0.0798029 (W 0.357299) | 15.1738 ± 1.28488 (W 0.0458665) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 3.80548 ± 0.0248216 (W 0.0541505) | 16.7476 ± 0.0512095 (W 0.0218609) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.6871 ± 0.0737141 (W 0.0610842) | 7.0829 ± 0.115875 (W 0.0192447) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.182334 ± 0.000507149 (W 0.000884833) | 0.30297 ± 0.0012155 (W 0.00147458) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.370138 ± 0.0271683 (W 0.00118339) | 0.694318 ± 0.00453282 (W 0.00370884) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.220663 ± 0.000872372 (W 0.00054062) | 0.244143 ± 0.00122682 (W 0.00177527) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.240072 ± 0.000775507 (W 0.00116577) | 0.264122 ± 0.00100861 (W 0.00145379) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.45232 ± 0.00413157 (W 0.00264353) | 1.97197 ± 0.0169201 (W 0.0626377) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.72876 ± 0.0018643 (W 0.00414393) | 2.28169 ± 0.0645206 (W 0.0684578) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 3.51083 ± 0.0377099 (W 0.00406071) | 4.07987 ± 0.113902 (W 0.00882922) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 3.77933 ± 0.00223097 (W 0.00915831) | 4.35785 ± 0.0503221 (W 0.00841497) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.060858 ± 0.000231805 (W 0.000234585) | 0.097017 ± 0.00104096 (W 0.00210552) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.077758 ± 0.000442279 (W 0.000212498) | 0.116406 ± 0.00145754 (W 0.00767145) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.33922 ± 0.00181437 (W 0.0013354) | 0.60874 ± 0.00152463 (W 0.0022326) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.363719 ± 0.00174124 (W 0.000892469) | 0.612351 ± 0.00443496 (W 0.00152751) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.65825 ± 0.317631 (W 0.0131477) | 18.9443 ± 0.13022 (W 0.0661526) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.56499 ± 0.0232172 (W 0.00622486) | 18.2731 ± 0.0147297 (W 0.0315894) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.69144 ± 0.0258333 (W 0.0084035) | 7.87672 ± 0.0320713 (W 0.0198519) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.85451 ± 0.0171951 (W 0.0085291) | 7.90281 ± 0.234745 (W 0.0154341) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.32278 ± 0.00139953 (W 0.00105739) | 0.802215 ± 0.00173969 (W 0.00300453) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.348359 ± 0.0420011 (W 0.00154544) | 0.795854 ± 0.000916952 (W 0.00363009) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.271261 ± 0.000612944 (W 0.00106117) | 0.633789 ± 0.0024939 (W 0.00270841) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31361 ± 0.000759737 (W 0.00134396) | 0.320789 ± 0.00390997 (W 0.00140509) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.59873 ± 0.0822407 (W 0.00767188) | 19.1937 ± 2.4777 (W 0.205493) | - | 🔵 colmat 12.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.29402 ± 0.00765856 (W 0.0760638) | 7.83149 ± 36.9205 (W 0.36457) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 4.01138 ± 0.00268387 (W 0.0101116) | 21.0747 ± 0.0678041 (W 0.0479578) | - | 🔵 colmat 5.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.40056 ± 0.0340772 (W 0.0177826) | 8.39729 ± 0.0314026 (W 0.0189274) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.087117 ± 0.00123668 (W 0.00136432) | 0.684148 ± 0.0127482 (W 0.114067) | - | 🔵 colmat 7.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.156575 ± 0.000890468 (W 0.000195371) | 0.256902 ± 0.00406144 (W 0.0014866) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.397267 ± 0.00238128 (W 0.00259226) | 0.881792 ± 0.00371263 (W 0.00615664) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.443616 ± 0.00104582 (W 0.00172544) | 0.668279 ± 0.00172163 (W 0.00216833) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.32545 ± 0.00918283 (W 0.00503963) | 7.61466 ± 0.035011 (W 0.0126451) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.15152 ± 0.0335265 (W 0.0417006) | 24.9927 ± 2.06971 (W 0.0419692) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 7.20423 ± 0.00774918 (W 0.0636126) | 27.7185 ± 0.0181184 (W 0.0404498) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.49831 ± 0.0414478 (W 0.0387721) | 11.8932 ± 0.243198 (W 0.0334983) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.254521 ± 0.000775279 (W 0.00151633) | 0.572411 ± 0.000674344 (W 0.00174659) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.404177 ± 0.000748487 (W 0.00156121) | 0.950719 ± 0.0167948 (W 0.0035576) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridrect-8t-r2-j10282 --job-id 10282 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T032016Z-p378.1-516-after-gridrect-8t-r2-j10282/`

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
  - 8T: min 2000000 kHz, mean 2933028.665 kHz, median 2970006.0 kHz; max 48.875 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1172 sample(s))  **WARNING: run0-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (84 sample(s) across 3 cell(s); recorded; run kept).**
</details>

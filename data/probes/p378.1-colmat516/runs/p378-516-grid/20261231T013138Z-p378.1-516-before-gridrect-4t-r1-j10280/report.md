# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T01:37:34.201565Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.06%, worst 151.18% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 41 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.42%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111546 ± 0.00103139 (W 0.000664079) | 0.212943 ± 0.00129083 (W 0.00182071) | 0.109627 ± 0.00089534 (W 0.00107621) | 🔵 colmat 1.91× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129166 ± 0.000464737 (W 0.000788372) | 0.230633 ± 0.00105685 (W 0.00164626) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.53949 ± 0.00365287 (W 0.00249102) | 2.71767 ± 0.180407 (W 0.202317) | 5.63507 ± 0.00996121 (W 0.00736859) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 3.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.76113 ± 0.00226035 (W 0.00572798) | 2.85228 ± 0.101181 (W 0.24516) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.05592 ± 0.0374014 (W 0.00396527) | 3.64533 ± 0.0145193 (W 0.0132058) | 2.77758 ± 0.0379396 (W 0.00591478) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.20164 ± 0.0235049 (W 0.00799421) | 3.89363 ± 0.00760459 (W 0.0109165) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.058628 ± 0.000173782 (W 0.000285095) | 0.071897 ± 0.00739034 (W 0.0130264) | 0.273321 ± 0.00322168 (W 0.00184159) | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.98 of the difference) | 🔵 colmat 4.66× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.072028 ± 0.000897095 (W 0.000153347) | 0.101146 ± 0.00974689 (W 0.0085054) | - | 🔵 colmat 1.40× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.274522 ± 0.00102141 (W 0.00217534) | 0.525103 ± 0.0052015 (W 0.0027674) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.286422 ± 0.00198863 (W 0.00186897) | 0.485685 ± 0.0101541 (W 0.00153244) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.6124 ± 0.0185658 (W 0.0118124) | 22.6464 ± 0.123033 (W 0.0463454) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.41838 ± 0.0291718 (W 0.0111532) | 20.9222 ± 0.169599 (W 0.00934044) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.78839 ± 0.0269588 (W 0.0143677) | 10.4393 ± 0.205107 (W 0.0436871) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.27936 ± 0.0303589 (W 0.0176296) | 9.77254 ± 0.0659119 (W 0.040192) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32457 ± 0.01821 (W 0.00139269) | 0.718137 ± 0.00259981 (W 0.00331085) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31968 ± 0.0038079 (W 0.00172201) | 0.682038 ± 0.0111483 (W 0.000916796) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.171274 ± 0.00315378 (W 0.00107425) | 0.598402 ± 0.0052673 (W 0.0107142) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.185634 ± 0.00526248 (W 0.000925416) | 0.284181 ± 0.000855903 (W 0.00273526) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1` | 1.67979 ± 0.0104103 (W 0.00657269) | 36.1951 ± 6.56058 (W 6.46357) | - | 🔵 colmat 21.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.9324 ± 0.0772848 (W 0.146638) | 8.65769 ± 0.84536 (W 0.60312) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.76575 ± 0.0372435 (W 0.0177227) | 22.4156 ± 0.168507 (W 0.068244) | - | 🔵 colmat 8.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.5668 ± 0.107581 (W 0.0606722) | 7.97186 ± 0.00589152 (W 0.01096) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.075448 ± 0.00195041 (W 0.00227797) | 1.10101 ± 0.255705 (W 0.249967) | - | 🔵 colmat 14.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.131476 ± 0.00122075 (W 0.000327139) | 0.253372 ± 0.00395729 (W 0.00901612) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.345409 ± 0.00106744 (W 0.00323258) | 0.791885 ± 0.00299368 (W 0.00311156) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.348479 ± 0.0048498 (W 0.00234553) | 0.545532 ± 0.00455479 (W 0.00273287) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 8.29658 ± 0.00872345 (W 0.00423355) | 10.5047 ± 0.228918 (W 0.0239016) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5013 ± 0.142057 (W 0.054189) | 31.641 ± 26.2921 (W 1.13778) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 9.51091 ± 0.0172651 (W 0.025352) | 31.9215 ± 0.20516 (W 0.0706434) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.63156 ± 0.0447883 (W 0.0132555) | 16.0437 ± 0.0515006 (W 0.0670043) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.242573 ± 0.000125261 (W 0.000986004) | 0.508264 ± 0.00102235 (W 0.0013099) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.375258 ± 0.00296216 (W 0.00236268) | 0.823214 ± 0.00416069 (W 0.00229786) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.277862 ± 0.000909522 (W 0.00138843) | 0.365878 ± 0.00167954 (W 0.000961931) | 0.296561 ± 0.00195373 (W 0.00114744) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31571 ± 0.000688864 (W 0.000888465) | 0.400337 ± 0.000718527 (W 0.00242601) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.48414 ± 0.0092504 (W 0.0118113) | 7.75913 ± 0.0386922 (W 0.76309) | 13.4335 ± 0.0397054 (W 0.0122164) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.04064 ± 0.0134573 (W 0.0142785) | 7.44617 ± 0.27545 (W 0.903679) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.27013 ± 0.0425925 (W 0.0149322) | 7.93675 ± 0.0629824 (W 0.0265918) | 9.53796 ± 0.0348841 (W 0.012179) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 6.83828 ± 0.0217419 (W 0.0182683) | 8.49106 ± 0.00361953 (W 0.0369202) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.137926 ± 0.000981056 (W 0.000311819) | 0.157805 ± 0.0162677 (W 0.0278222) | 0.400247 ± 0.00370029 (W 0.00135532) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.90× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.165784 ± 0.000542697 (W 0.000438157) | 0.186494 ± 0.0011069 (W 0.0242414) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.486304 ± 0.00102066 (W 0.00189396) | 1.11972 ± 0.00531537 (W 0.00219692) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.523853 ± 0.00237496 (W 0.00123339) | 1.12059 ± 0.00298166 (W 0.00203004) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 21.269 ± 0.911774 (W 0.0392554) | 41.5757 ± 0.264102 (W 0.0711116) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 19.9382 ± 0.17192 (W 0.0351169) | 39.515 ± 0.480113 (W 0.0593456) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.0858 ± 0.0104097 (W 0.0275419) | 21.1434 ± 0.0642487 (W 0.0322728) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.9081 ± 0.0212286 (W 0.0183585) | 20.9493 ± 0.557664 (W 0.0281768) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.443606 ± 0.0224795 (W 0.00170325) | 1.53398 ± 0.0448313 (W 0.0103146) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.451496 ± 0.0033266 (W 0.00180474) | 1.49403 ± 0.0367826 (W 0.0107596) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.344209 ± 0.000632693 (W 0.00242889) | 0.873882 ± 0.0152835 (W 0.00741453) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.381378 ± 0.0020263 (W 0.00113542) | 0.467355 ± 0.00100286 (W 0.00186794) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.62132 ± 0.0156267 (W 0.0133791) | 38.9949 ± 7.93502 (W 8.1821) | - | 🔵 colmat 8.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.11698 ± 0.0960535 (W 0.0605869) | 13.3878 ± 2.42669 (W 0.581576) | - | 🔵 colmat 1.65× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 8.68442 ± 0.0659509 (W 0.0334217) | 40.9823 ± 0.0870517 (W 0.206312) | - | 🔵 colmat 4.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.9129 ± 0.365796 (W 0.0489306) | 17.4183 ± 0.0815364 (W 0.0126397) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.163995 ± 0.00478699 (W 0.00124782) | 1.22016 ± 0.023957 (W 0.264936) | - | 🔵 colmat 7.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.242022 ± 0.00334629 (W 0.00104852) | 0.834254 ± 0.287879 (W 0.0219797) | - | 🔵 colmat 3.45× faster than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.562362 ± 0.000885042 (W 0.00255842) | 1.74889 ± 0.0382337 (W 0.00993222) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.600051 ± 0.00645062 (W 0.00214925) | 1.19781 ± 0.00519202 (W 0.00392016) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 18.061 ± 0.0209545 (W 0.0211986) | 20.8009 ± 0.16226 (W 0.0375513) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 22.6023 ± 0.483567 (W 0.0378665) | 55.4045 ± 2.09464 (W 1.4839) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 20.983 ± 0.0939828 (W 0.0295627) | 55.9332 ± 0.341756 (W 0.0951558) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.6641 ± 0.0921229 (W 0.0529131) | 33.9675 ± 2.50678 (W 0.0683173) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.418727 ± 0.00316154 (W 0.00261745) | 1.06458 ± 0.00316735 (W 0.0012273) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.536524 ± 0.00740682 (W 0.00292486) | 1.65745 ± 1.07378 (W 0.0103287) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.087457 ± 0.00111644 (W 0.000716261) | 0.156005 ± 0.00121541 (W 0.00139038) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095277 ± 0.00103016 (W 0.000743149) | 0.163284 ± 0.00136864 (W 0.00137674) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.02335 ± 0.000921326 (W 0.00245684) | 1.63312 ± 0.00792542 (W 0.111071) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.14534 ± 0.0121367 (W 0.00249708) | 1.78188 ± 0.10534 (W 0.0920471) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.38678 ± 0.00516676 (W 0.00224291) | 2.52857 ± 0.000337055 (W 0.0199266) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.54065 ± 0.00444105 (W 0.00320343) | 2.67165 ± 0.0196473 (W 0.0157142) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.049858 ± 0.000246901 (W 0.000267356) | 0.076538 ± 0.00771052 (W 0.0101713) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057518 ± 0.00052144 (W 0.000350671) | 0.083158 ± 0.000240069 (W 0.012545) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.207573 ± 0.00181009 (W 0.00382225) | 0.31735 ± 0.000531633 (W 0.00158263) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.213793 ± 0.00163096 (W 0.00302953) | 0.29988 ± 0.00134051 (W 0.00137925) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.50014 ± 0.0456846 (W 0.00871797) | 12.389 ± 0.0290461 (W 0.0385954) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.04303 ± 0.0696934 (W 0.00617386) | 11.6752 ± 0.147238 (W 0.0257141) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.9437 ± 0.042153 (W 0.0105308) | 6.19662 ± 0.0104253 (W 0.00455454) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.6818 ± 0.0203691 (W 0.0189341) | 5.89298 ± 0.00835067 (W 0.00620132) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.300699 ± 0.00210137 (W 0.00128964) | 0.543749 ± 0.00138797 (W 0.00445905) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.300509 ± 0.0360838 (W 0.00110827) | 0.53229 ± 0.00270114 (W 0.00430803) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.141796 ± 0.000754527 (W 0.000975483) | 0.518173 ± 0.00135015 (W 0.00191091) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160295 ± 0.00265782 (W 0.00090707) | 0.199084 ± 0.00209272 (W 0.00423088) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.967059 ± 0.0232507 (W 0.00263848) | 22.3826 ± 0.164247 (W 4.99646) | - | 🔵 colmat 23.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.34209 ± 0.0490065 (W 0.0602889) | 7.15414 ± 4.27974 (W 0.148208) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.14226 ± 0.00449364 (W 0.0247446) | 15.8965 ± 0.0476995 (W 0.0419852) | - | 🔵 colmat 7.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.86379 ± 0.0178858 (W 0.0287849) | 4.90745 ± 0.00689942 (W 0.0162002) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050928 ± 7.02875e-05 (W 0.000450371) | 0.64656 ± 0.255406 (W 0.251295) | - | 🔵 colmat 12.70× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126726 ± 0.000132791 (W 0.000549709) | 0.225163 ± 0.00232844 (W 0.0118619) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.268622 ± 0.000981687 (W 0.00352145) | 0.593622 ± 0.00143569 (W 0.0032055) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.284071 ± 0.00182245 (W 0.00318989) | 0.335349 ± 0.0020353 (W 0.00489583) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.51342 ± 0.0110476 (W 0.00458782) | 6.19377 ± 0.0151619 (W 0.0066209) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.30514 ± 0.0426452 (W 0.0474371) | 21.3869 ± 2.91414 (W 0.0424128) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.68974 ± 0.0131269 (W 0.03544) | 19.0886 ± 0.0799492 (W 0.025884) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.99711 ± 0.00663022 (W 0.0391828) | 8.17192 ± 0.0122025 (W 0.0185627) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.177074 ± 0.0010387 (W 0.000681484) | 0.302671 ± 0.000251365 (W 0.00186587) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.369836 ± 0.037029 (W 0.0014965) | 0.683824 ± 0.00204349 (W 0.00291118) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.225403 ± 0.00247449 (W 0.0015488) | 0.25491 ± 0.000437746 (W 0.00132267) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.244551 ± 0.000759516 (W 0.00121217) | 0.271721 ± 0.000467921 (W 0.00115774) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.6512 ± 0.00771327 (W 0.00974662) | 3.41928 ± 0.103716 (W 0.243515) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.87553 ± 0.00279771 (W 0.0101084) | 3.63429 ± 0.102422 (W 0.140809) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 4.12403 ± 0.00318555 (W 0.00700897) | 4.72509 ± 0.011281 (W 0.00512594) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.35502 ± 0.00623654 (W 0.007526) | 4.91558 ± 0.00118132 (W 0.00557829) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.095437 ± 0.000149778 (W 0.000250829) | 0.138365 ± 0.00976541 (W 0.014736) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109696 ± 0.00074643 (W 0.000248435) | 0.137235 ± 0.0156863 (W 0.0138609) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32604 ± 0.000419144 (W 0.00199823) | 0.604587 ± 0.00164291 (W 0.0013017) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.346059 ± 0.000776755 (W 0.00208909) | 0.61024 ± 0.002544 (W 0.00145442) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.9063 ± 0.0728648 (W 0.0143851) | 23.8502 ± 0.135807 (W 0.0271674) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 9.95831 ± 0.039428 (W 0.0189049) | 22.6625 ± 0.205714 (W 0.0302831) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.318 ± 0.0188034 (W 0.00900802) | 11.6948 ± 0.463795 (W 0.0236059) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.2493 ± 0.0207339 (W 0.0105024) | 11.4972 ± 0.0155925 (W 0.0211366) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.33322 ± 0.00192834 (W 0.00168459) | 0.804675 ± 0.000766707 (W 0.00225376) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.34177 ± 0.0401897 (W 0.00158274) | 0.799435 ± 0.00125613 (W 0.00298562) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.290351 ± 0.00163554 (W 0.000857275) | 0.613007 ± 0.00580422 (W 0.00193783) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31161 ± 0.00102507 (W 0.00126225) | 0.322028 ± 0.00232529 (W 0.00285484) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.67282 ± 0.0110349 (W 0.00446405) | 39.5719 ± 0.53586 (W 0.269853) | - | 🔵 colmat 14.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.56366 ± 0.00442937 (W 0.111416) | 9.82314 ± 4.06292 (W 0.279737) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.00264 ± 0.0253373 (W 0.00701179) | 21.6798 ± 0.0440966 (W 0.0451609) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.13157 ± 0.0852828 (W 0.0154065) | 9.02723 ± 0.0169318 (W 0.0274927) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.117717 ± 0.00123957 (W 0.00163304) | 1.18884 ± 0.247765 (W 0.277477) | - | 🔵 colmat 10.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.181685 ± 0.000635503 (W 0.000309476) | 0.3021 ± 0.0358355 (W 0.014209) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.402845 ± 0.000887098 (W 0.00210658) | 0.879612 ± 0.00155376 (W 0.00384954) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.416657 ± 0.00147307 (W 0.0016651) | 0.666595 ± 0.00274894 (W 0.0022972) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.27225 ± 0.0242032 (W 0.0120621) | 11.4868 ± 0.0568327 (W 0.0171505) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.6799 ± 0.0932438 (W 0.167959) | 34.6278 ± 14.1061 (W 0.129799) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.115 ± 0.00746841 (W 0.00974455) | 32.8587 ± 0.0465751 (W 0.0437025) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.9528 ± 0.0217232 (W 0.0272952) | 17.8075 ± 0.0159461 (W 0.0309494) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.260851 ± 0.000529642 (W 0.00161652) | 0.570652 ± 0.000875386 (W 0.00300647) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.407237 ± 0.000880076 (W 0.00187911) | 0.94598 ± 0.00291923 (W 0.00336908) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridrect-4t-r1-j10280 --job-id 10280 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T013138Z-p378.1-516-before-gridrect-4t-r1-j10280/`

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
  - 4T: min 2000000 kHz, mean 2945823.999 kHz, median 2970238.0 kHz; max 42.875 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1184 sample(s))  **WARNING: run0-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (60 sample(s) across 3 cell(s); recorded; run kept).**
</details>

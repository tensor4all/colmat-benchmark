# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T01:49:38.197825Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.93%, worst 152.24% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 31 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.42%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111876 ± 0.000566963 (W 0.000632028) | 0.211253 ± 0.000415812 (W 0.00180049) | 0.109527 ± 0.000340735 (W 0.000815436) | 🔵 colmat 1.89× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128966 ± 0.000609945 (W 0.000699521) | 0.230283 ± 0.000798394 (W 0.00188232) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.581 ± 0.00358578 (W 0.00316998) | 2.87087 ± 0.0148904 (W 0.2806) | 5.64039 ± 0.0123155 (W 0.00343357) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 3.57× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.80313 ± 0.00377615 (W 0.00491559) | 2.75087 ± 0.277061 (W 0.250618) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.00462 ± 0.0539783 (W 0.00367543) | 3.65683 ± 0.0221671 (W 0.0142449) | 2.84145 ± 0.0464042 (W 0.00392431) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.20985 ± 0.0141752 (W 0.010785) | 3.90298 ± 0.0180856 (W 0.0103191) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.058528 ± 0.000447836 (W 0.000303093) | 0.083818 ± 0.00274493 (W 0.00982412) | 0.275081 ± 0.000812182 (W 0.00183537) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 4.70× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071868 ± 0.000512933 (W 0.000307768) | 0.099077 ± 0.000937674 (W 0.0149021) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.273161 ± 0.000356904 (W 0.001605) | 0.523764 ± 0.00408042 (W 0.00104043) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.286482 ± 0.000327796 (W 0.00190178) | 0.483355 ± 0.00159427 (W 0.00196617) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.6994 ± 0.0164982 (W 0.0103731) | 22.6464 ± 0.0356575 (W 0.0235026) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.39153 ± 0.0421828 (W 0.0109464) | 20.9358 ± 0.187605 (W 0.0252972) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.78074 ± 0.023232 (W 0.0136356) | 10.297 ± 0.00417533 (W 0.0138742) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.31751 ± 0.0303406 (W 0.0098939) | 9.68343 ± 0.0464972 (W 0.0165974) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31999 ± 0.00200076 (W 0.00156554) | 0.719688 ± 0.000715984 (W 0.00241861) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31611 ± 0.00146452 (W 0.00132124) | 0.679509 ± 0.00361905 (W 0.00606682) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.169585 ± 0.00236814 (W 0.00118395) | 0.590463 ± 0.00553777 (W 0.00846329) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.182725 ± 0.00118228 (W 0.00127695) | 0.281921 ± 0.00416758 (W 0.00148207) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.64052 ± 0.076325 (W 0.00690972) | 35.3946 ± 5.58026 (W 7.75066) | - | 🔵 colmat 21.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.93701 ± 0.0187792 (W 0.0432669) | 8.80105 ± 7.72429 (W 0.548743) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.70114 ± 0.0194233 (W 0.00993163) | 22.5553 ± 0.0703088 (W 0.0531748) | - | 🔵 colmat 8.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.38975 ± 0.010899 (W 0.0134674) | 7.97973 ± 0.00880487 (W 0.0172679) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.075178 ± 0.000443058 (W 0.000802461) | 1.09233 ± 0.00942587 (W 0.258492) | - | 🔵 colmat 14.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.133456 ± 0.00412255 (W 0.000476844) | 0.252952 ± 0.00387248 (W 0.00652833) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.341149 ± 0.00079891 (W 0.00225493) | 0.788616 ± 0.00442025 (W 0.00187416) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.342839 ± 0.00177151 (W 0.00291459) | 0.542703 ± 0.00603965 (W 0.00247786) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 8.33415 ± 0.0176075 (W 0.00737555) | 10.5202 ± 0.0631127 (W 0.00840343) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5436 ± 0.0434729 (W 0.0265038) | 29.5264 ± 1.44254 (W 0.49909) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 9.51621 ± 0.0376513 (W 0.0105723) | 31.8404 ± 0.0685547 (W 0.0497332) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.72496 ± 0.034335 (W 0.060646) | 15.9847 ± 0.0640794 (W 0.00907804) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.237983 ± 0.000877268 (W 0.00179687) | 0.507705 ± 0.000254127 (W 0.00174503) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.372509 ± 0.00291171 (W 0.00125609) | 0.825034 ± 0.00322866 (W 0.00187494) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.28755 ± 0.00141918 (W 0.00134055) | 0.355919 ± 0.00212972 (W 0.00303396) | 0.295981 ± 0.00354196 (W 0.00100545) | 🔵 colmat 1.24× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.330539 ± 0.000527159 (W 0.00127651) | 0.390648 ± 0.00165661 (W 0.00236551) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.50579 ± 0.0123749 (W 0.00659751) | 8.46868 ± 0.0167541 (W 0.780161) | 13.4179 ± 0.0253597 (W 0.0102944) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.98× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.06914 ± 0.0403118 (W 0.0128921) | 8.50926 ± 0.305173 (W 0.531997) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.4095 ± 0.0703288 (W 0.00941979) | 7.81986 ± 0.0235758 (W 0.0285557) | 9.49691 ± 0.0287947 (W 0.00557884) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 7.04347 ± 0.0286166 (W 0.0224589) | 8.37942 ± 0.0439319 (W 0.0332932) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.137365 ± 0.000415018 (W 0.000196214) | 0.158735 ± 0.0256016 (W 0.0299286) | 0.395538 ± 0.00164764 (W 0.00120461) | · | 🔵 colmat 2.88× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.166415 ± 0.000309462 (W 0.000391857) | 0.186424 ± 0.00967439 (W 0.0304729) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.485566 ± 0.00209501 (W 0.00151467) | 1.09191 ± 0.0049553 (W 0.00150788) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.525624 ± 0.00126036 (W 0.0019156) | 1.09707 ± 0.00632323 (W 0.00152138) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 21.546 ± 0.0540052 (W 0.0185832) | 41.7754 ± 0.181482 (W 0.0508019) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.0615 ± 0.207504 (W 0.0326247) | 39.4345 ± 0.0587203 (W 0.0611051) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.0755 ± 0.0864285 (W 0.0323522) | 20.7857 ± 0.462872 (W 0.0342632) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.8805 ± 0.0637476 (W 0.0267317) | 20.523 ± 0.0478657 (W 0.0599204) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.441756 ± 0.0010794 (W 0.00233468) | 1.49155 ± 0.0284695 (W 0.00560866) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.450936 ± 0.0014272 (W 0.00185229) | 1.4826 ± 0.0146577 (W 0.00418271) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.354539 ± 0.00156421 (W 0.00149243) | 0.855144 ± 0.0123788 (W 0.0102412) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.386958 ± 0.000512338 (W 0.00146336) | 0.454785 ± 0.00804758 (W 0.00147012) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.63371 ± 0.0507851 (W 0.00827611) | 43.5729 ± 2.35615 (W 7.90114) | - | 🔵 colmat 9.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.03006 ± 0.167911 (W 0.0575037) | 13.2511 ± 4.57434 (W 0.867316) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 8.85373 ± 0.0688263 (W 0.0230037) | 41.6045 ± 0.0255957 (W 0.113473) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.1636 ± 0.26466 (W 0.0487969) | 17.2858 ± 0.0405685 (W 0.0293287) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.164645 ± 0.00428342 (W 0.0012368) | 1.21794 ± 0.249941 (W 0.270988) | - | 🔵 colmat 7.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.232093 ± 0.00430146 (W 0.00158612) | 0.30269 ± 0.00107567 (W 0.0207238) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.564453 ± 0.00384261 (W 0.00300151) | 1.77849 ± 0.0280545 (W 0.0233644) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.593972 ± 0.00298103 (W 0.00516882) | 1.17284 ± 0.018996 (W 0.0027706) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 18.0955 ± 0.0019549 (W 0.0270485) | 20.7163 ± 0.331154 (W 0.0361764) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 23.1264 ± 0.721491 (W 0.0370234) | 48.7407 ± 2.6873 (W 0.0682797) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 21.161 ± 0.0369898 (W 0.0370291) | 56.1639 ± 0.137239 (W 0.0593259) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.8055 ± 0.0186524 (W 0.0668035) | 33.7156 ± 0.463134 (W 0.0569011) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.416587 ± 0.00146936 (W 0.00208405) | 1.06479 ± 0.00229136 (W 0.00144201) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.536484 ± 0.00793154 (W 0.00108578) | 1.63891 ± 0.262463 (W 0.00887569) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086287 ± 0.000434856 (W 0.000659586) | 0.155975 ± 0.000377955 (W 0.00144231) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094677 ± 0.000485077 (W 0.000451298) | 0.163385 ± 0.000477127 (W 0.00187827) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.025 ± 0.00171996 (W 0.00334381) | 1.66044 ± 0.0183039 (W 0.103044) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.14198 ± 0.00621982 (W 0.00540087) | 1.79337 ± 0.0748884 (W 0.104931) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.39226 ± 0.00757588 (W 0.00168025) | 2.50493 ± 0.0159072 (W 0.00901964) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.54989 ± 0.00408725 (W 0.00424844) | 2.6516 ± 0.0115342 (W 0.00990576) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050038 ± 0.000205029 (W 0.000241202) | 0.076128 ± 0.000684324 (W 0.00967019) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.057478 ± 0.000399541 (W 0.000225489) | 0.084327 ± 0.000724735 (W 0.0110025) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.205613 ± 0.00879357 (W 0.00144561) | 0.318099 ± 0.00132694 (W 0.00151836) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.211853 ± 0.00364966 (W 0.0069813) | 0.30083 ± 0.00112645 (W 0.00111389) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.43224 ± 0.0424279 (W 0.0126242) | 12.4063 ± 0.0143549 (W 0.0202244) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.14251 ± 0.103783 (W 0.00347435) | 11.5318 ± 0.0985128 (W 0.0213953) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.95121 ± 0.00772484 (W 0.0343282) | 6.21344 ± 0.00558448 (W 0.0115371) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.70235 ± 0.015618 (W 0.0271787) | 5.92437 ± 0.0250787 (W 0.00772498) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.378159 ± 0.0452785 (W 0.00121736) | 0.546623 ± 0.00370918 (W 0.00558176) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.297171 ± 0.00145001 (W 0.00132248) | 0.544593 ± 0.00462246 (W 0.00462059) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.139615 ± 0.0008903 (W 0.0019312) | 0.518073 ± 0.00174914 (W 0.00512562) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.163545 ± 0.000727759 (W 0.000932078) | 0.199534 ± 0.00357271 (W 0.00735773) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.968078 ± 0.00332005 (W 0.00512604) | 22.6754 ± 0.208492 (W 5.01918) | - | 🔵 colmat 23.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.3537 ± 0.0141524 (W 0.0993445) | 6.92938 ± 0.152043 (W 0.153883) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.0795 ± 0.0270727 (W 0.0206012) | 15.8835 ± 0.0895619 (W 0.0609844) | - | 🔵 colmat 7.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.87061 ± 0.0233486 (W 0.0509831) | 4.85222 ± 0.0136493 (W 0.0186092) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.051518 ± 0.000299555 (W 0.00027941) | 0.639208 ± 0.261113 (W 0.213518) | - | 🔵 colmat 12.41× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126646 ± 0.000418255 (W 0.000777322) | 0.225202 ± 0.00436674 (W 0.00806144) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.263812 ± 0.00153214 (W 0.00218311) | 0.59711 ± 0.00226906 (W 0.00283913) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.278972 ± 0.00132464 (W 0.00714842) | 0.338569 ± 0.00512947 (W 0.00622014) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.54182 ± 0.021466 (W 0.00340932) | 6.21637 ± 0.0284557 (W 0.0103182) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.21821 ± 0.0583601 (W 0.0492053) | 20.9021 ± 3.50563 (W 1.511) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.6884 ± 0.0224341 (W 0.0485144) | 18.9973 ± 0.0613982 (W 0.0258433) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.99198 ± 0.0317785 (W 0.0686642) | 8.19135 ± 0.0591484 (W 0.0138812) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.174065 ± 0.00153207 (W 0.00106726) | 0.302331 ± 0.000853942 (W 0.00157587) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.364469 ± 0.00031559 (W 0.00143975) | 0.692379 ± 0.00320952 (W 0.00365649) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.227193 ± 0.000499032 (W 0.000973769) | 0.246672 ± 0.00148084 (W 0.00135625) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.244822 ± 0.00146915 (W 0.00157005) | 0.262742 ± 0.000601082 (W 0.00226376) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.63855 ± 0.00980869 (W 0.00815959) | 3.40244 ± 0.0170987 (W 0.281254) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.87139 ± 0.001403 (W 0.00475092) | 3.61617 ± 0.237289 (W 0.213593) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 4.12886 ± 0.0229804 (W 0.00801692) | 4.65923 ± 0.00557828 (W 0.0079813) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.35953 ± 0.00792264 (W 0.00695172) | 4.87258 ± 0.00524776 (W 0.00701367) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.095917 ± 0.000250599 (W 0.000333212) | 0.139736 ± 0.0237763 (W 0.024167) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109797 ± 0.000352903 (W 0.000265016) | 0.155295 ± 0.0158088 (W 0.0185707) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.345249 ± 0.000444872 (W 0.00100399) | 0.605012 ± 0.00188026 (W 0.00166623) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.366799 ± 0.000706227 (W 0.00104754) | 0.609301 ± 0.000820332 (W 0.00198699) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.9776 ± 0.139616 (W 0.0228045) | 23.724 ± 0.124912 (W 0.0998495) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.0169 ± 0.0760716 (W 0.0120532) | 22.6117 ± 0.101753 (W 0.0344924) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.663 ± 0.010058 (W 0.00729554) | 11.6864 ± 0.0378165 (W 0.0208454) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.628 ± 0.00863288 (W 0.00427598) | 11.5547 ± 0.0516057 (W 0.0406818) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.337958 ± 0.0388467 (W 0.00160878) | 0.80221 ± 0.00233113 (W 0.00306785) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.343118 ± 0.00150221 (W 0.00199793) | 0.797896 ± 0.000997309 (W 0.00121495) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.292131 ± 0.0029966 (W 0.00132952) | 0.613041 ± 0.00375148 (W 0.00213296) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31966 ± 0.00193918 (W 0.00141948) | 0.31412 ± 0.00246659 (W 0.00261672) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.67768 ± 0.0109448 (W 0.00577241) | 38.9472 ± 9.7004 (W 7.30856) | - | 🔵 colmat 14.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.43923 ± 0.0595447 (W 0.0899625) | 9.78321 ± 0.33259 (W 0.560639) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.09229 ± 0.0227524 (W 0.0176958) | 21.8267 ± 0.145549 (W 0.091202) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.02574 ± 0.0779375 (W 0.0129087) | 8.9761 ± 0.0154526 (W 0.0267305) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.115476 ± 0.000965334 (W 0.00116744) | 1.18575 ± 0.265362 (W 0.268311) | - | 🔵 colmat 10.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.189134 ± 0.000875791 (W 0.000773718) | 0.30212 ± 0.0136284 (W 0.0172937) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.421667 ± 0.00025697 (W 0.00196389) | 0.876963 ± 0.00414349 (W 0.00218925) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.447306 ± 0.000567215 (W 0.00180124) | 0.665915 ± 0.00133877 (W 0.00225192) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.30771 ± 0.0143384 (W 0.0120176) | 11.4686 ± 0.0277787 (W 0.00998577) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.6564 ± 0.481434 (W 0.0345816) | 28.8212 ± 1.93333 (W 0.184122) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.6426 ± 0.0220731 (W 0.0196564) | 32.82 ± 0.028758 (W 0.0264735) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.189 ± 0.107839 (W 0.0705477) | 17.7779 ± 0.0489262 (W 0.0614341) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.260242 ± 0.0011695 (W 0.00132779) | 0.568919 ± 0.00125031 (W 0.00160276) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.417227 ± 0.00253481 (W 0.00195419) | 0.950691 ± 0.0110712 (W 0.008014) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridrect-4t-r2-j10280 --job-id 10280 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T014343Z-p378.1-516-after-gridrect-4t-r2-j10280/`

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
  - 4T: min 2000000 kHz, mean 2942644.721 kHz, median 2970486.5 kHz; max 44.25 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1181 sample(s))  **WARNING: run0-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (66 sample(s) across 3 cell(s); recorded; run kept).**
</details>

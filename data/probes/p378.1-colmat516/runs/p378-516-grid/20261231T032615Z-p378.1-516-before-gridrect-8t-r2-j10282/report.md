# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T03:32:08.749473Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.11%, worst 1259.77% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 40 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.45%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.110126 ± 0.000303244 (W 0.00140492) | 0.213054 ± 0.000828263 (W 0.00108985) | 0.103886 ± 0.00122659 (W 0.000949794) | 🔵 colmat 1.93× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128516 ± 0.000626605 (W 0.000563178) | 0.231153 ± 0.00072751 (W 0.00165834) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.865223 ± 0.00237399 (W 0.00340259) | 1.78212 ± 0.021668 (W 0.0792573) | 4.63683 ± 0.00609412 (W 0.00453112) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 5.36× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.13479 ± 0.00256633 (W 0.00504147) | 1.88653 ± 0.0104081 (W 0.0619371) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.5036 ± 0.0233176 (W 0.00419256) | 3.37892 ± 0.010969 (W 0.0168464) | 1.89367 ± 0.0170555 (W 0.00312762) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.78653 ± 0.00871368 (W 0.00245615) | 3.65867 ± 0.0448266 (W 0.0061875) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.038898 ± 0.00012356 (W 0.000379775) | 0.071888 ± 0.0004995 (W 0.00440179) | 0.257771 ± 0.00110001 (W 0.00220137) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 6.63× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.055808 ± 0.00020664 (W 0.00019698) | 0.089077 ± 0.000911391 (W 0.00456751) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.271651 ± 0.00108786 (W 0.00214848) | 0.524643 ± 0.0017362 (W 0.00351646) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.289451 ± 0.00137483 (W 0.00131513) | 0.489585 ± 0.00907015 (W 0.00785113) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.0977 ± 0.0779575 (W 0.0130331) | 18.1799 ± 0.0122722 (W 0.0354161) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.74342 ± 0.0267523 (W 0.0286194) | 17.2016 ± 0.00514982 (W 0.0340272) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.32636 ± 0.00160323 (W 0.0123542) | 7.99457 ± 0.783805 (W 0.0256053) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.2244 ± 0.00889052 (W 0.0113688) | 6.86414 ± 0.0665698 (W 0.0664359) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.312691 ± 0.00297508 (W 0.00121199) | 0.722977 ± 0.000831324 (W 0.00151544) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31386 ± 0.00105642 (W 0.000999508) | 0.682749 ± 0.0012985 (W 0.00179605) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.157835 ± 0.000910604 (W 0.00135138) | 0.62754 ± 0.00457429 (W 0.0076626) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.186164 ± 0.00377399 (W 0.00142664) | 0.284291 ± 0.00577938 (W 0.00173128) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.01303 ± 0.0260192 (W 0.00505248) | 20.7868 ± 11.5727 (W 0.998201) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.19661 ± 0.0246429 (W 0.0553975) | 7.58067 ± 55.115 (W 0.0829273) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.88345 ± 0.00386329 (W 0.00549114) | 22.1137 ± 0.0307292 (W 0.0503289) | - | 🔵 colmat 11.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.88096 ± 0.0725645 (W 0.0580792) | 7.68738 ± 0.0160716 (W 0.0207929) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.062778 ± 0.000281484 (W 0.000512474) | 0.63429 ± 0.00474959 (W 0.011908) | - | 🔵 colmat 10.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.115496 ± 0.00145609 (W 0.000278988) | 0.235112 ± 0.00857674 (W 0.00344607) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.30913 ± 0.00332802 (W 0.00132521) | 0.792865 ± 0.00899186 (W 0.00403988) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.344009 ± 0.00201418 (W 0.00225389) | 0.547063 ± 0.0111473 (W 0.00605609) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.81051 ± 0.00700665 (W 0.00713547) | 7.15424 ± 0.0647651 (W 0.0216023) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.94779 ± 0.253085 (W 0.0309025) | 104.568 ± 83.1758 (W 2.44966) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.71022 ± 0.0118276 (W 0.00931619) | 27.4719 ± 0.0997583 (W 0.0270692) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.52015 ± 0.119982 (W 0.0620251) | 10.9294 ± 3.32443 (W 0.0405786) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.239423 ± 0.00243107 (W 0.001282) | 0.510784 ± 0.000521568 (W 0.00122923) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.369069 ± 0.00250445 (W 0.00137104) | 0.826024 ± 0.00113583 (W 0.0040233) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.268282 ± 0.00109906 (W 0.00109416) | 0.355058 ± 0.000634271 (W 0.0018203) | 0.260352 ± 0.00267665 (W 0.00124243) | 🔵 colmat 1.32× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.30802 ± 0.000483991 (W 0.00120454) | 0.391467 ± 0.00181475 (W 0.00186498) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.42675 ± 0.0104064 (W 0.00743268) | 4.42706 ± 0.0391176 (W 0.0733629) | 10.6226 ± 0.0207578 (W 0.0105194) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 4.38× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 2.99354 ± 0.00907466 (W 0.00644265) | 4.75781 ± 0.0504431 (W 0.107578) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.5404 ± 0.0155474 (W 0.00587738) | 6.48706 ± 0.014845 (W 0.00970653) | 6.0486 ± 0.01535 (W 0.0116495) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 5.20158 ± 0.0466721 (W 0.00882075) | 7.28152 ± 0.177363 (W 0.0106303) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.086257 ± 0.000576221 (W 0.000379682) | 0.125096 ± 0.000143643 (W 0.00998364) | 0.340019 ± 0.00340987 (W 0.000835566) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.94× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.119656 ± 0.000701522 (W 0.000448344) | 0.159535 ± 0.000724178 (W 0.00299506) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.425907 ± 0.00418728 (W 0.0019464) | 1.11488 ± 0.00604548 (W 0.00352835) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.465565 ± 0.00028589 (W 0.00122438) | 1.12224 ± 0.00193404 (W 0.00187348) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 11.1845 ± 0.565376 (W 0.0128886) | 32.0031 ± 0.197759 (W 0.0983046) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 11.3381 ± 0.33329 (W 0.00856743) | 30.8607 ± 0.100456 (W 0.0601682) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.0899 ± 0.041627 (W 0.00976026) | 13.7076 ± 0.618061 (W 0.0588075) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3943 ± 0.0143898 (W 0.0104886) | 17.747 ± 0.953132 (W 0.0380232) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.358249 ± 0.00780006 (W 0.00210875) | 1.42114 ± 0.0975704 (W 0.0100265) | - | 🔵 colmat 3.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.381988 ± 0.00182874 (W 0.00224238) | 1.49389 ± 0.0217008 (W 0.00819395) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32078 ± 0.00204472 (W 0.00179133) | 0.901982 ± 0.0590279 (W 0.0136062) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.373348 ± 0.000160728 (W 0.00167092) | 0.455265 ± 0.00387387 (W 0.00163045) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.62995 ± 0.023095 (W 0.00999236) | 21.8892 ± 4.37895 (W 3.96883) | - | 🔵 colmat 8.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.673 ± 0.133217 (W 0.0429266) | 9.6577 ± 57.8206 (W 0.328265) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.88336 ± 0.0512406 (W 0.014499) | 39.6051 ± 0.126942 (W 0.129008) | - | 🔵 colmat 6.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.94106 ± 0.0357598 (W 0.0653842) | 15.936 ± 0.0291093 (W 0.0321269) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.115606 ± 0.00232084 (W 0.000843343) | 0.709327 ± 0.0628005 (W 0.100877) | - | 🔵 colmat 6.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.193464 ± 0.00851905 (W 0.00136832) | 0.272211 ± 0.40488 (W 0.0102713) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.482715 ± 0.000308058 (W 0.00171876) | 1.76305 ± 0.129165 (W 0.0150836) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.546293 ± 0.00930196 (W 0.00357318) | 1.20115 ± 0.00188043 (W 0.00238072) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.0159 ± 0.0241414 (W 0.013346) | 14.2504 ± 1.11663 (W 0.0943525) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 14.3294 ± 0.353367 (W 0.087139) | 40.8579 ± 23.3866 (W 0.475829) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 12.1136 ± 0.0710228 (W 0.0322693) | 46.9003 ± 0.106689 (W 2.35968) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.143 ± 0.150566 (W 0.0936488) | 29.3355 ± 2.21643 (W 0.0537763) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.353749 ± 0.0015814 (W 0.00160072) | 1.06873 ± 0.00457634 (W 0.00353907) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.450905 ± 0.00294222 (W 0.00170964) | 1.63107 ± 0.0613577 (W 0.00577607) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086047 ± 0.000372237 (W 0.000950675) | 0.157215 ± 0.000578302 (W 0.00201993) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094617 ± 0.00032187 (W 0.000544396) | 0.167264 ± 0.000695148 (W 0.00112133) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.581032 ± 0.0016341 (W 0.00189978) | 1.09291 ± 0.0122408 (W 0.0530576) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.689018 ± 0.00601396 (W 0.00231093) | 1.25889 ± 0.0230244 (W 0.0563763) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.13024 ± 0.00176852 (W 0.00320419) | 2.42155 ± 0.0347398 (W 0.0123304) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.2829 ± 0.00439728 (W 0.00340431) | 2.54236 ± 0.00123476 (W 0.00925) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034649 ± 0.000176163 (W 0.000301944) | 0.063478 ± 0.000663725 (W 0.00339149) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043009 ± 0.000592818 (W 0.000460476) | 0.070928 ± 0.000510523 (W 0.00300109) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.216823 ± 0.00162453 (W 0.00227133) | 0.31893 ± 0.000667308 (W 0.00161233) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.222943 ± 0.00169104 (W 0.00142377) | 0.301351 ± 0.000584711 (W 0.00174016) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 3.11081 ± 0.0439787 (W 0.00708723) | 10.1403 ± 0.0516286 (W 0.0210083) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.9616 ± 0.272452 (W 0.00421594) | 9.76904 ± 0.0393085 (W 0.0339933) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 3.409 ± 0.018352 (W 0.0581635) | 4.73992 ± 0.0444042 (W 0.00918006) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.36023 ± 0.0398468 (W 0.0447167) | 4.69532 ± 0.272633 (W 0.00512724) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.31028 ± 0.0689213 (W 0.00144697) | 0.543022 ± 0.00615973 (W 0.00378903) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30847 ± 0.0414855 (W 0.00167476) | 0.536113 ± 0.00774005 (W 0.00668592) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.129466 ± 0.000919203 (W 0.000765167) | 0.549013 ± 0.00178942 (W 0.00484119) | - | 🔵 colmat 4.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160714 ± 0.00101006 (W 0.000430081) | 0.199684 ± 0.00287656 (W 0.00362415) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.679038 ± 0.0191335 (W 0.00366439) | 13.0532 ± 1.03153 (W 1.98526) | - | 🔵 colmat 19.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.91906 ± 0.031972 (W 0.238352) | 6.17643 ± 0.293279 (W 0.0397081) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.53796 ± 0.00137955 (W 0.00886342) | 15.8708 ± 0.0752379 (W 0.0235328) | - | 🔵 colmat 10.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.56507 ± 0.0156721 (W 0.0246586) | 4.77647 ± 0.058313 (W 0.00803991) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.043699 ± 0.000224878 (W 0.000665725) | 0.621511 ± 0.00123462 (W 0.104042) | - | 🔵 colmat 14.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.111397 ± 0.000869849 (W 0.000446447) | 0.207904 ± 0.00101253 (W 0.00401587) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.262502 ± 0.00105168 (W 0.00257999) | 0.593131 ± 0.00153513 (W 0.00478698) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.284941 ± 0.00214061 (W 0.00268506) | 0.338909 ± 0.00480221 (W 0.00344913) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 2.95034 ± 0.00966105 (W 0.00383405) | 4.71965 ± 0.00873497 (W 0.0104774) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.24041 ± 0.0225363 (W 0.0945876) | 15.3625 ± 0.423759 (W 0.0367303) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.81445 ± 0.0128297 (W 0.0273479) | 16.8107 ± 0.0481984 (W 0.0366185) | - | 🔵 colmat 4.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.62144 ± 0.0213036 (W 0.0508052) | 6.87685 ± 0.0259955 (W 0.00932497) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.183374 ± 0.00172283 (W 0.000956912) | 0.30303 ± 0.000391268 (W 0.00188365) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.377288 ± 0.00156347 (W 0.0013185) | 0.684958 ± 0.0015801 (W 0.00143229) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.225633 ± 0.00302544 (W 0.00217719) | 0.252122 ± 0.00164101 (W 0.00201999) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.241212 ± 0.00176638 (W 0.00234082) | 0.269852 ± 0.000211842 (W 0.00151765) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.46331 ± 0.00268966 (W 0.0056806) | 1.98766 ± 0.0583974 (W 0.0654193) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.73419 ± 0.00292569 (W 0.0083624) | 2.31304 ± 0.0398676 (W 0.0573482) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.49582 ± 0.00393237 (W 0.0143561) | 4.14402 ± 0.0190408 (W 0.007604) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.79575 ± 0.0112818 (W 0.00812353) | 4.37892 ± 0.0115547 (W 0.0115392) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.060998 ± 0.000215484 (W 0.000245398) | 0.097986 ± 0.000259731 (W 0.00264207) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.078107 ± 0.000563161 (W 0.000227038) | 0.114097 ± 0.00143111 (W 0.00236407) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.31843 ± 0.000763151 (W 0.00282684) | 0.6081 ± 0.000470628 (W 0.00199676) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.34073 ± 0.00182568 (W 0.00157425) | 0.612001 ± 0.0024026 (W 0.00207269) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.6766 ± 0.179505 (W 0.0071597) | 18.9203 ± 0.0483583 (W 0.0646736) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.50149 ± 0.0179109 (W 0.00513543) | 18.3198 ± 0.0330161 (W 0.0238978) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.34528 ± 0.00498424 (W 0.00985514) | 7.83589 ± 2.57875 (W 0.0236216) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.52278 ± 0.0130306 (W 0.00228208) | 8.00082 ± 1.272 (W 0.0207235) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.32324 ± 0.0109433 (W 0.00137335) | 0.808015 ± 0.000953223 (W 0.00181565) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.32719 ± 0.0018127 (W 0.00204149) | 0.804235 ± 0.00208277 (W 0.00188384) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.266221 ± 0.00164353 (W 0.000910568) | 0.63768 ± 0.00302689 (W 0.00414891) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.306251 ± 0.00184588 (W 0.00115576) | 0.3199 ± 0.00367059 (W 0.00253283) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.61348 ± 0.0275071 (W 0.00489159) | 20.3152 ± 2.756 (W 0.137594) | - | 🔵 colmat 12.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.35577 ± 0.0065752 (W 0.109041) | 7.73074 ± 0.595127 (W 0.301674) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 3.98009 ± 0.0157554 (W 0.00832615) | 21.059 ± 0.172994 (W 0.0635013) | - | 🔵 colmat 5.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.54409 ± 0.0329217 (W 0.0649809) | 8.47872 ± 0.0155565 (W 0.0191837) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.088587 ± 0.00101019 (W 0.00132488) | 0.694988 ± 0.00624244 (W 0.008937) | - | 🔵 colmat 7.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.147925 ± 0.0014592 (W 0.000344718) | 0.251882 ± 0.00143291 (W 0.00170304) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.373069 ± 0.00401952 (W 0.00222007) | 0.883792 ± 0.00263732 (W 0.00394732) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.413706 ± 0.000927545 (W 0.00184684) | 0.668808 ± 0.00197948 (W 0.00623299) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.30858 ± 0.00524807 (W 0.00392725) | 7.72607 ± 1.42151 (W 0.010878) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.09371 ± 0.0325094 (W 0.0133817) | 37.7859 ± 11.6707 (W 0.869747) | - | 🔵 colmat 4.67× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 6.83596 ± 0.00629969 (W 0.0141509) | 27.7287 ± 0.0861468 (W 0.0392926) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.20023 ± 0.0175815 (W 0.0132595) | 12.0104 ± 0.672278 (W 0.0260076) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.252352 ± 0.00110585 (W 0.00183937) | 0.572442 ± 0.00104357 (W 0.00154123) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.394008 ± 0.00154287 (W 0.0018346) | 0.95404 ± 0.00646108 (W 0.00630176) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridrect-8t-r2-j10282 --job-id 10282 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T032615Z-p378.1-516-before-gridrect-8t-r2-j10282/`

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
  - 8T: min 2000000 kHz, mean 2928279.082 kHz, median 2970954.0 kHz; max 49.625 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1178 sample(s))  **WARNING: run0-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (93 sample(s) across 3 cell(s); recorded; run kept).**
</details>

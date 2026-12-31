# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T03:14:08.101935Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.10%, worst 104.74% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 42 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.46%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.109126 ± 0.000777528 (W 0.000484627) | 0.212693 ± 0.000497494 (W 0.00176454) | 0.105497 ± 0.000902663 (W 0.000951735) | 🔵 colmat 1.95× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128006 ± 0.000584323 (W 0.000663756) | 0.230412 ± 0.000153819 (W 0.00157185) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.863203 ± 0.00242374 (W 0.00396097) | 1.76201 ± 0.0628786 (W 0.074288) | 4.62662 ± 0.00329279 (W 0.00293745) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 5.36× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.14119 ± 0.00357612 (W 0.00468396) | 1.82703 ± 0.0148017 (W 0.0554566) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.50479 ± 0.0115183 (W 0.00566025) | 3.40888 ± 0.303994 (W 0.0148707) | 1.90647 ± 0.0072098 (W 0.00476671) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 1.79651 ± 0.00669687 (W 0.00408779) | 3.67881 ± 0.198878 (W 0.0115545) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.039038 ± 0.000118027 (W 0.000272342) | 0.070428 ± 0.00116116 (W 0.00183046) | 0.257262 ± 0.0010829 (W 0.0013398) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 6.59× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.056188 ± 0.000452527 (W 0.000229744) | 0.089637 ± 0.0009943 (W 0.00332883) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.269541 ± 0.002197 (W 0.00158458) | 0.525164 ± 0.00166451 (W 0.00668069) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.291601 ± 0.00313133 (W 0.00184681) | 0.485365 ± 0.000324747 (W 0.00200829) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.15664 ± 0.133032 (W 0.00766583) | 18.2058 ± 0.110268 (W 0.0277421) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.70928 ± 0.0460716 (W 0.00286988) | 17.1852 ± 0.0678276 (W 0.04041) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.33239 ± 0.0188926 (W 0.00686669) | 9.75531 ± 1.79692 (W 0.0441538) | - | 🔵 colmat 1.83× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.19104 ± 0.0299357 (W 0.0123881) | 6.7459 ± 0.0985811 (W 0.0583796) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31314 ± 0.000678921 (W 0.00122828) | 0.720767 ± 0.00211022 (W 0.0027592) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31616 ± 0.001048 (W 0.00126464) | 0.681558 ± 0.000821552 (W 0.00562044) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.159835 ± 0.00170098 (W 0.000753704) | 0.63317 ± 0.00571049 (W 0.008411) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.184514 ± 0.00117959 (W 0.000559462) | 0.284691 ± 0.00289554 (W 0.00145101) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.01191 ± 0.0121012 (W 0.00729452) | 20.1974 ± 0.120759 (W 3.34231) | - | 🔵 colmat 19.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.16513 ± 0.066708 (W 0.0922542) | 9.06387 ± 2.90428 (W 0.0901373) | - | 🔵 colmat 2.86× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.88807 ± 0.037221 (W 0.00510716) | 21.9914 ± 0.0781065 (W 0.0644514) | - | 🔵 colmat 11.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.9238 ± 0.0386724 (W 0.0256491) | 7.76136 ± 0.0326343 (W 0.0326913) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.063138 ± 5.03322e-05 (W 0.000518729) | 0.6366 ± 0.00494719 (W 0.101184) | - | 🔵 colmat 10.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.116437 ± 0.00466202 (W 0.000465506) | 0.235343 ± 0.00652841 (W 0.00563367) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.31208 ± 0.0013359 (W 0.00155066) | 0.789895 ± 0.00440343 (W 0.00259414) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.342739 ± 0.000997718 (W 0.00195821) | 0.541523 ± 0.00209154 (W 0.00764317) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.82491 ± 0.0219528 (W 0.0087915) | 7.55176 ± 3.08457 (W 0.029688) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.86643 ± 0.0892298 (W 0.0312207) | 23.8009 ± 0.795439 (W 0.243071) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.70618 ± 0.0179261 (W 0.0218534) | 27.3474 ± 0.0448304 (W 0.0409923) | - | 🔵 colmat 4.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.35882 ± 0.102241 (W 0.0582704) | 11.3958 ± 1.27578 (W 0.0363249) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.238822 ± 0.00212737 (W 0.00143421) | 0.507644 ± 0.00133877 (W 0.00165472) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.373779 ± 0.00328418 (W 0.0020012) | 0.826984 ± 0.00494685 (W 0.00251411) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.268321 ± 0.000940443 (W 0.00119398) | 0.355699 ± 0.00198404 (W 0.00241105) | 0.258232 ± 0.00196767 (W 0.00141948) | 🔵 colmat 1.33× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.30863 ± 0.000510327 (W 0.00126809) | 0.391498 ± 0.00201268 (W 0.00135259) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.4327 ± 0.00630461 (W 0.00889811) | 4.44088 ± 0.0896444 (W 0.209879) | 10.6383 ± 0.00952277 (W 0.00697116) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 4.37× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 2.98978 ± 0.00679044 (W 0.00489439) | 4.78697 ± 0.0474792 (W 0.0902397) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.74063 ± 0.271482 (W 0.00716395) | 6.52634 ± 0.0545198 (W 0.0133303) | 6.02571 ± 0.0267525 (W 0.0209128) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.19562 ± 0.139964 (W 0.00833648) | 7.10376 ± 0.391283 (W 0.00999079) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.086357 ± 0.000180666 (W 0.000472024) | 0.124926 ± 0.00284246 (W 0.00122191) | 0.33837 ± 0.00391127 (W 0.00145845) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.92× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.119717 ± 0.000416185 (W 0.000416232) | 0.158975 ± 0.000745947 (W 0.00979988) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.422907 ± 0.00334883 (W 0.00177678) | 1.11535 ± 0.00292061 (W 0.00205616) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.467036 ± 0.000725169 (W 0.0023318) | 1.12027 ± 0.00117914 (W 0.00167205) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 11.4795 ± 0.510362 (W 0.0395853) | 32.1541 ± 0.0173283 (W 0.0370338) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.7824 ± 0.126298 (W 0.0128304) | 30.7853 ± 0.0987394 (W 0.035431) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0407 ± 0.0344003 (W 0.0164749) | 13.3949 ± 0.648321 (W 0.0347736) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3877 ± 0.0366716 (W 0.010217) | 13.7159 ± 0.263845 (W 0.0174195) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.349939 ± 0.0401457 (W 0.00127972) | 1.46971 ± 0.0438985 (W 0.00824881) | - | 🔵 colmat 4.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.382378 ± 0.00229462 (W 0.00325229) | 1.42264 ± 0.0538131 (W 0.011547) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32243 ± 0.00269678 (W 0.00157465) | 0.857223 ± 0.0520169 (W 0.0057392) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.373309 ± 0.000980442 (W 0.00112718) | 0.454526 ± 0.00640466 (W 0.0017626) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.79658 ± 0.327806 (W 0.00967989) | 26.3314 ± 3.47073 (W 0.279983) | - | 🔵 colmat 9.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.80897 ± 0.0661194 (W 0.0141755) | 9.55704 ± 0.55223 (W 0.164682) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.84739 ± 0.0326671 (W 0.0196249) | 39.7318 ± 0.183896 (W 1.67536) | - | 🔵 colmat 6.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.95978 ± 0.158022 (W 0.0288269) | 17.0232 ± 2.86312 (W 0.0323445) | - | 🔵 colmat 1.90× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.115686 ± 0.00217793 (W 0.000901091) | 0.706168 ± 0.147441 (W 0.108934) | - | 🔵 colmat 6.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.193474 ± 0.000956609 (W 0.000676167) | 0.267851 ± 0.00815164 (W 0.0111529) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.479935 ± 0.00204745 (W 0.00229102) | 1.66078 ± 0.0633937 (W 0.0178933) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.536473 ± 0.00727129 (W 0.00362365) | 1.18999 ± 0.0109898 (W 0.00222932) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.038 ± 0.0339683 (W 0.0179786) | 13.7132 ± 8.05094 (W 0.0346178) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.6706 ± 0.199433 (W 0.0386897) | 49.7718 ± 23.7151 (W 1.98978) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 12.0918 ± 0.0337232 (W 0.0202253) | 46.8113 ± 0.266901 (W 0.138051) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.0173 ± 0.0848558 (W 0.0189854) | 26.8966 ± 1.21112 (W 0.0636601) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.353079 ± 0.000895377 (W 0.00228205) | 1.06569 ± 0.00765435 (W 0.00308726) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.450956 ± 0.00118095 (W 0.002799) | 1.60862 ± 0.0517694 (W 0.0119548) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086437 ± 0.000721318 (W 0.000735384) | 0.157515 ± 0.000886811 (W 0.0019679) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094847 ± 0.000358097 (W 0.000625284) | 0.166415 ± 0.00161525 (W 0.00161001) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.581421 ± 0.00179434 (W 0.00268812) | 1.10396 ± 0.00527447 (W 0.0210637) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.703568 ± 0.00219275 (W 0.00487502) | 1.25769 ± 0.00981952 (W 0.0429028) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.12979 ± 0.00149286 (W 0.00343205) | 2.39494 ± 0.075165 (W 0.0133883) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 1.29121 ± 0.00720329 (W 0.00267627) | 2.54742 ± 0.00183404 (W 0.00521608) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.035059 ± 0.000457384 (W 0.000283382) | 0.063578 ± 0.000722311 (W 0.00417678) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043028 ± 0.000394318 (W 0.000385285) | 0.071618 ± 0.000153948 (W 0.00165999) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.215793 ± 0.000361156 (W 0.00133861) | 0.31635 ± 0.00119215 (W 0.00186393) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.224373 ± 0.00147974 (W 0.00282433) | 0.301051 ± 0.00154237 (W 0.00160867) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 3.14781 ± 0.031307 (W 0.0116737) | 10.153 ± 0.00379448 (W 0.0186557) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.92938 ± 0.287997 (W 0.00702612) | 9.73536 ± 0.0337018 (W 0.0241804) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 3.42782 ± 0.0192749 (W 0.0274958) | 4.74361 ± 0.208929 (W 0.016256) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.34756 ± 0.00542956 (W 0.0130626) | 4.6524 ± 0.0837634 (W 0.00508876) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31134 ± 0.000284312 (W 0.00118399) | 0.546382 ± 0.00286021 (W 0.00122463) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30788 ± 0.000660735 (W 0.00111575) | 0.535033 ± 0.00103184 (W 0.00239327) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.129965 ± 0.000342326 (W 0.00102615) | 0.546602 ± 0.000949 (W 0.00289102) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160095 ± 0.000600111 (W 0.000623923) | 0.200054 ± 0.000985715 (W 0.00464703) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.698178 ± 0.0123219 (W 0.0158976) | 13.0558 ± 0.127832 (W 2.08776) | - | 🔵 colmat 18.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.97952 ± 0.0722175 (W 0.0653094) | 6.66316 ± 0.431847 (W 0.0471963) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.53336 ± 0.00344 (W 0.0129672) | 15.9914 ± 0.0797379 (W 0.0297352) | - | 🔵 colmat 10.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.54979 ± 0.0265856 (W 0.0303584) | 4.75095 ± 0.0153476 (W 0.014648) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.043568 ± 0.000177418 (W 0.000677772) | 0.62558 ± 0.0039932 (W 0.1058) | - | 🔵 colmat 14.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.111447 ± 0.00103234 (W 0.000731205) | 0.210723 ± 0.000735323 (W 0.00394735) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.262021 ± 0.000728526 (W 0.00319715) | 0.592061 ± 0.000841843 (W 0.00638071) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.287561 ± 0.00110977 (W 0.00333751) | 0.33944 ± 0.0046044 (W 0.00829547) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 2.92662 ± 0.0205428 (W 0.0109788) | 4.69202 ± 0.00618821 (W 0.0130092) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.17439 ± 0.0632026 (W 0.419171) | 14.7155 ± 0.338174 (W 0.0468739) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.81788 ± 0.0152643 (W 0.0182114) | 16.814 ± 0.0224005 (W 0.0451368) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.59262 ± 0.0339839 (W 0.029094) | 6.86404 ± 0.61843 (W 0.014717) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.183504 ± 0.000590169 (W 0.00162961) | 0.3025 ± 4.07063e-05 (W 0.00107497) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.376078 ± 0.000442869 (W 0.00182704) | 0.679198 ± 0.00426881 (W 0.00574216) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.222152 ± 0.000467365 (W 0.000951578) | 0.251332 ± 0.00094379 (W 0.00174136) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.239693 ± 0.000625052 (W 0.00131957) | 0.270712 ± 0.000887637 (W 0.00136962) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.45861 ± 0.00322427 (W 0.00524456) | 1.99237 ± 0.0200958 (W 0.057732) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.72769 ± 0.0105576 (W 0.00751616) | 2.29424 ± 0.0470592 (W 0.0503306) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.48976 ± 0.0199482 (W 0.00593991) | 4.12522 ± 0.0284425 (W 0.00831088) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.78354 ± 0.0174939 (W 0.00717845) | 4.38052 ± 0.00679136 (W 0.0074845) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.061208 ± 0.000104083 (W 0.000298948) | 0.097387 ± 0.000326241 (W 0.00188147) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.077937 ± 0.000773652 (W 0.000295586) | 0.114297 ± 0.00163944 (W 0.00183727) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.31781 ± 0.00194116 (W 0.00257943) | 0.603731 ± 0.000832346 (W 0.00106533) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.342849 ± 0.00223943 (W 0.00252415) | 0.61141 ± 0.00184765 (W 0.00232346) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.60951 ± 0.0200345 (W 0.0152443) | 18.9042 ± 0.0143683 (W 0.0458838) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.47986 ± 0.0163727 (W 0.0174652) | 18.2795 ± 0.0462533 (W 0.0331088) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.33999 ± 0.00538008 (W 0.00581452) | 7.84049 ± 0.966848 (W 0.0104604) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.52819 ± 0.0138171 (W 0.00824001) | 8.35461 ± 1.71337 (W 0.0175199) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.31936 ± 0.00157726 (W 0.00155087) | 0.804024 ± 0.00219979 (W 0.00362468) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.32782 ± 0.00283611 (W 0.00251302) | 0.802985 ± 0.00104093 (W 0.00289076) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.269581 ± 0.00152582 (W 0.00125158) | 0.63443 ± 0.00419067 (W 0.00425106) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.306751 ± 0.00119471 (W 0.00133281) | 0.3167 ± 0.00474819 (W 0.00222409) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.62457 ± 0.0967321 (W 0.0092256) | 21.1186 ± 0.690763 (W 0.17507) | - | 🔵 colmat 13.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.38628 ± 0.059103 (W 0.0320789) | 7.60201 ± 0.727304 (W 0.28069) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 3.97139 ± 0.00952315 (W 0.00756818) | 20.983 ± 0.139179 (W 0.0459689) | - | 🔵 colmat 5.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.54889 ± 0.08915 (W 0.0274831) | 8.54202 ± 0.0773998 (W 0.0430981) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.087138 ± 0.000392883 (W 0.000750829) | 0.696558 ± 0.000952943 (W 0.00734992) | - | 🔵 colmat 7.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.148235 ± 5.80259e-05 (W 0.000234868) | 0.250642 ± 0.00947352 (W 0.00278013) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.373828 ± 0.00278583 (W 0.00186091) | 0.881762 ± 0.0016897 (W 0.00319156) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.413137 ± 0.00147353 (W 0.00313286) | 0.667799 ± 0.00280188 (W 0.00628795) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.31025 ± 0.0125911 (W 0.00490547) | 7.72134 ± 0.0812787 (W 0.0201835) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.14512 ± 0.0260606 (W 0.0451871) | 24.4859 ± 1.16205 (W 0.298584) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 6.81083 ± 0.0283672 (W 0.0145977) | 27.7231 ± 0.0459482 (W 0.0286644) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.18785 ± 0.0775031 (W 0.0153276) | 12.3441 ± 2.69261 (W 0.0179732) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.254412 ± 0.00318041 (W 0.00127196) | 0.570042 ± 0.00208349 (W 0.00215444) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.394987 ± 0.00377408 (W 0.00180488) | 0.95464 ± 0.0194073 (W 0.00314793) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridrect-8t-r1-j10282 --job-id 10282 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T030817Z-p378.1-516-before-gridrect-8t-r1-j10282/`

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
  - 8T: min 2000000 kHz, mean 2930271.936 kHz, median 2970832.0 kHz; max 46.875 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1168 sample(s))  **WARNING: run0-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (89 sample(s) across 3 cell(s); recorded; run kept).**
</details>

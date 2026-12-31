# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T03:20:09.280264Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.18%, worst 1577.91% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 41 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.46%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.109867 ± 0.000650608 (W 0.000747259) | 0.212753 ± 0.000137588 (W 0.00167174) | 0.104137 ± 0.000173205 (W 0.00102219) | 🔵 colmat 1.94× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.127686 ± 0.000402616 (W 0.000436177) | 0.231573 ± 0.000960954 (W 0.00189014) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.885912 ± 0.00155283 (W 0.0030108) | 1.69626 ± 0.0386796 (W 0.0661713) | 4.63521 ± 0.00173292 (W 0.00687364) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 5.23× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.16008 ± 0.00261205 (W 0.0019974) | 1.83355 ± 0.0305648 (W 0.0555455) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.55306 ± 0.0535329 (W 0.00483661) | 3.3597 ± 0.0474299 (W 0.0111754) | 1.905 ± 0.0114241 (W 0.00325743) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 1.79297 ± 0.0190229 (W 0.00418038) | 3.67351 ± 0.0820657 (W 0.00840155) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.038869 ± 0.000417429 (W 0.000194256) | 0.069067 ± 0.00112934 (W 0.00271665) | 0.255422 ± 0.00163612 (W 0.00147089) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 6.57× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.056348 ± 0.000284231 (W 0.000310854) | 0.088737 ± 0.000686299 (W 0.00333672) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.270941 ± 0.00129963 (W 0.00130297) | 0.523204 ± 0.00118487 (W 0.00126774) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.289631 ± 0.00183475 (W 0.00108441) | 0.486315 ± 0.00264552 (W 0.00147659) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.05555 ± 0.111834 (W 0.00857258) | 18.146 ± 0.162138 (W 0.0224876) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.74797 ± 0.0514504 (W 0.00571518) | 17.2121 ± 0.0118751 (W 0.0362407) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.31466 ± 0.00903579 (W 0.036618) | 6.97872 ± 1.65235 (W 0.0216175) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.20736 ± 0.0192722 (W 0.00940609) | 6.73456 ± 0.0269667 (W 0.019155) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.3097 ± 0.00224749 (W 0.00143195) | 0.720598 ± 0.00356757 (W 0.00162671) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.312221 ± 0.000115976 (W 0.00125006) | 0.682728 ± 0.00953772 (W 0.00194432) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.155845 ± 0.000769177 (W 0.00110943) | 0.612241 ± 0.000668671 (W 0.00763433) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.181404 ± 0.000874304 (W 0.00096787) | 0.282661 ± 0.00387735 (W 0.00299578) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.00962 ± 0.010182 (W 0.00619322) | 20.2197 ± 13.1407 (W 0.957372) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.18586 ± 0.0372326 (W 0.0214396) | 7.43166 ± 67.6832 (W 0.438223) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.86397 ± 0.00290951 (W 0.00771064) | 22.1331 ± 0.17542 (W 0.0690712) | - | 🔵 colmat 11.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.91805 ± 0.0111712 (W 0.0195926) | 7.72315 ± 0.130447 (W 0.0356465) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.062238 ± 0.000421545 (W 0.000956258) | 0.63583 ± 0.00325178 (W 0.00835559) | - | 🔵 colmat 10.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.114237 ± 0.000567186 (W 0.000386971) | 0.236272 ± 0.00558605 (W 0.00493929) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.31151 ± 0.00482824 (W 0.00137225) | 0.790745 ± 0.00175543 (W 0.00332705) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.34345 ± 0.000442199 (W 0.00199191) | 0.541763 ± 0.000736987 (W 0.00329129) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.82256 ± 0.00861383 (W 0.00407045) | 7.16012 ± 0.024996 (W 0.0143808) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.83405 ± 0.0233407 (W 0.0628555) | 53.5006 ± 51.2083 (W 2.20822) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.69529 ± 0.0115745 (W 0.0144808) | 27.3531 ± 0.0577047 (W 0.0180587) | - | 🔵 colmat 4.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.4779 ± 0.0492997 (W 0.00931453) | 10.8477 ± 1.57359 (W 0.0156287) | - | 🔵 colmat 1.67× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.237442 ± 0.000763374 (W 0.0016438) | 0.510184 ± 0.00112803 (W 0.00225477) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.370238 ± 0.00226124 (W 0.00199439) | 0.827094 ± 0.0030319 (W 0.00365738) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.279502 ± 0.00270947 (W 0.00129551) | 0.348489 ± 0.00306409 (W 0.00194285) | 0.262122 ± 0.0034627 (W 0.00132146) | 🔵 colmat 1.25× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31953 ± 0.00189026 (W 0.00149806) | 0.381578 ± 0.000968624 (W 0.00168685) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.4635 ± 0.00893338 (W 0.00831342) | 4.36332 ± 0.0633246 (W 0.0785366) | 10.6428 ± 0.011231 (W 0.00654245) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 4.32× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 2.99942 ± 0.0113822 (W 0.00607412) | 4.74718 ± 0.0671807 (W 0.078712) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.97808 ± 0.246085 (W 0.029497) | 6.59124 ± 0.530234 (W 0.0260539) | 6.14893 ± 0.129718 (W 0.0124214) | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.37132 ± 0.159099 (W 0.0128991) | 7.00537 ± 0.267457 (W 0.00928692) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.087587 ± 0.000452106 (W 0.000157541) | 0.124586 ± 0.000681567 (W 0.0017763) | 0.339089 ± 0.000925527 (W 0.00137251) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.87× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.120576 ± 0.000516843 (W 0.000329717) | 0.158925 ± 0.000175784 (W 0.00244187) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.425336 ± 0.00140801 (W 0.00249233) | 1.09216 ± 0.0118688 (W 0.000900206) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.466524 ± 0.00239382 (W 0.00229497) | 1.09795 ± 0.0021511 (W 0.00192652) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 11.0708 ± 0.381938 (W 0.0321792) | 32.224 ± 0.176537 (W 0.0507505) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 11.3218 ± 0.298341 (W 0.030556) | 30.8312 ± 0.0152614 (W 0.13948) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0857 ± 0.029323 (W 0.0133459) | 15.064 ± 1.28459 (W 0.0444315) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3966 ± 0.0259514 (W 0.0249872) | 15.4464 ± 1.9731 (W 0.0310076) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.360579 ± 0.00517371 (W 0.00250435) | 1.52082 ± 0.115685 (W 0.0120871) | - | 🔵 colmat 4.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.383807 ± 0.00218792 (W 0.0013874) | 1.50335 ± 0.0120942 (W 0.0039623) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.331649 ± 0.00187764 (W 0.00181667) | 0.888392 ± 0.016144 (W 0.0116933) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.377709 ± 0.0017169 (W 0.00211509) | 0.443386 ± 0.0048742 (W 0.00229609) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.68847 ± 0.156746 (W 0.00886657) | 22.0336 ± 0.080976 (W 0.14649) | - | 🔵 colmat 8.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.79438 ± 0.0733945 (W 0.0161763) | 111.567 ± 61.6537 (W 0.162891) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.01396 ± 0.0239927 (W 0.0122634) | 40.4854 ± 0.14697 (W 1.62253) | - | 🔵 colmat 6.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 9.22379 ± 0.0829483 (W 0.0920646) | 15.8311 ± 0.0557908 (W 0.0248783) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.115167 ± 0.00775759 (W 0.00103794) | 0.683627 ± 0.0199224 (W 0.104573) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.183514 ± 0.00262227 (W 0.000650034) | 0.294211 ± 0.360057 (W 0.0124697) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.480464 ± 0.00152029 (W 0.00231479) | 1.77799 ± 0.0400019 (W 0.0167287) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.535444 ± 0.00799098 (W 0.00205989) | 1.17398 ± 0.0263309 (W 0.00434066) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.0459 ± 0.0225863 (W 0.0178704) | 19.9666 ± 4.29817 (W 0.0582893) | - | 🔵 colmat 1.99× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.454 ± 0.434562 (W 0.063507) | 54.1827 ± 10.8899 (W 1.43879) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 12.0775 ± 0.0441156 (W 0.0255696) | 46.6871 ± 0.1525 (W 1.98218) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.1346 ± 0.093599 (W 0.0521067) | 29.2024 ± 5.02176 (W 0.877165) | - | 🔵 colmat 2.07× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.358949 ± 0.0046133 (W 0.00213253) | 1.0711 ± 0.025691 (W 0.00189571) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.446917 ± 0.022048 (W 0.00251355) | 1.69396 ± 0.156547 (W 0.00817823) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086988 ± 0.000298893 (W 0.000727644) | 0.157754 ± 0.00108832 (W 0.00203479) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094757 ± 0.00024173 (W 0.000732096) | 0.166514 ± 0.000300844 (W 0.00133543) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.582051 ± 0.0028147 (W 0.00303135) | 1.09489 ± 0.0176571 (W 0.0316275) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.690208 ± 0.00712394 (W 0.00420111) | 1.26757 ± 0.0110858 (W 0.037216) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.13337 ± 0.00299274 (W 0.00270421) | 2.36132 ± 0.00180649 (W 0.0121998) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28512 ± 0.00669318 (W 0.00279449) | 2.53484 ± 0.0355297 (W 0.00980086) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034809 ± 0.00018 (W 0.00020511) | 0.062298 ± 0.00159638 (W 0.00317343) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043979 ± 0.000665109 (W 0.000753856) | 0.070668 ± 0.00165756 (W 0.00329494) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.213353 ± 0.00190295 (W 0.0013291) | 0.318759 ± 0.000200001 (W 0.00489043) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.219063 ± 0.00826521 (W 0.00605144) | 0.30195 ± 0.00194929 (W 0.00223629) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1` | 3.09209 ± 0.00794063 (W 0.00732064) | 10.1111 ± 0.018919 (W 0.021281) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.93333 ± 0.0135708 (W 0.00517589) | 9.81186 ± 0.0224084 (W 0.0275369) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.54557 ± 0.019887 (W 0.10529) | 4.94918 ± 0.205371 (W 0.00708231) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.42569 ± 0.0126822 (W 0.0559648) | 4.61307 ± 0.0549225 (W 0.0129197) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.30756 ± 0.0341688 (W 0.00189548) | 0.553173 ± 0.00399403 (W 0.0108514) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30242 ± 0.000595847 (W 0.00123306) | 0.544131 ± 0.00329762 (W 0.00354278) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.126826 ± 0.000797935 (W 0.000864472) | 0.546153 ± 0.00402584 (W 0.00745212) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160685 ± 0.000712905 (W 0.000527207) | 0.202904 ± 0.00302234 (W 0.00418272) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.662339 ± 0.0340518 (W 0.00307622) | 13.0057 ± 0.15288 (W 0.0565163) | - | 🔵 colmat 19.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.95235 ± 0.0371826 (W 0.272374) | 6.90587 ± 5.62941 (W 0.134162) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.47771 ± 0.00530559 (W 0.00746739) | 15.9143 ± 0.255631 (W 0.0257135) | - | 🔵 colmat 10.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.60549 ± 0.0217922 (W 0.0351437) | 4.72577 ± 0.00752895 (W 0.0289033) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.043579 ± 0.000663431 (W 0.000342437) | 0.62387 ± 0.00556187 (W 0.00884775) | - | 🔵 colmat 14.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.111276 ± 0.000907932 (W 0.000666898) | 0.207803 ± 0.00152857 (W 0.0032751) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.257621 ± 0.00236991 (W 0.00244034) | 0.60199 ± 0.00167736 (W 0.00224501) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.282751 ± 0.00066245 (W 0.002658) | 0.339688 ± 0.00287395 (W 0.00432809) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 2.95978 ± 0.0192533 (W 0.00497282) | 4.70375 ± 0.0416375 (W 0.00634667) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.18302 ± 0.0742004 (W 0.463521) | 14.9097 ± 2.48395 (W 0.0438773) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 3.7753 ± 0.0638346 (W 0.035336) | 16.7995 ± 0.0873595 (W 0.0456171) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.64726 ± 0.00244214 (W 0.0390137) | 7.13645 ± 0.27476 (W 0.0246705) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.181254 ± 0.00194251 (W 0.00101948) | 0.30294 ± 0.00100109 (W 0.00205347) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.371458 ± 0.00214594 (W 0.00260019) | 0.694927 ± 0.00877451 (W 0.00295557) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.221113 ± 0.000231805 (W 0.000765879) | 0.244232 ± 0.000689667 (W 0.00140162) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.240492 ± 0.00043715 (W 0.0010712) | 0.262592 ± 0.000470354 (W 0.00158272) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.45536 ± 0.00509678 (W 0.00650983) | 1.96103 ± 0.0307107 (W 0.106948) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.7327 ± 0.00937328 (W 0.0104953) | 2.28568 ± 0.0617703 (W 0.11232) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 3.48549 ± 0.00768523 (W 0.00231024) | 4.04838 ± 0.14891 (W 0.010787) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 3.7832 ± 0.0166361 (W 0.0186292) | 4.32921 ± 0.00629066 (W 0.00922264) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.061168 ± 0.000325935 (W 0.00019291) | 0.098497 ± 0.000915769 (W 0.00182311) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.078177 ± 0.000339029 (W 0.00031083) | 0.116927 ± 0.000996248 (W 0.00104855) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.337 ± 0.00220572 (W 0.00135797) | 0.60784 ± 0.00239461 (W 0.00172288) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.362258 ± 0.000961596 (W 0.00116771) | 0.611971 ± 0.00222361 (W 0.00207277) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.80631 ± 0.141868 (W 0.015097) | 18.8611 ± 0.0909915 (W 0.099405) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.57795 ± 0.0449707 (W 0.00486678) | 18.2563 ± 0.0162371 (W 0.0249806) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.70183 ± 0.0186333 (W 0.00986905) | 7.87111 ± 0.0295795 (W 0.00907702) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.84881 ± 0.0116801 (W 0.00560505) | 7.92222 ± 0.425063 (W 0.0234404) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.325399 ± 0.00257887 (W 0.00166451) | 0.804605 ± 0.00438073 (W 0.00249791) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.3322 ± 0.0162617 (W 0.00124086) | 0.798635 ± 0.000883572 (W 0.00237687) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.267912 ± 0.00270361 (W 0.00145399) | 0.63651 ± 0.00519909 (W 0.00351335) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31461 ± 0.00213048 (W 0.00777486) | 0.31931 ± 0.00212003 (W 0.00219046) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.57145 ± 0.0481269 (W 0.00525482) | 25.2184 ± 10.7987 (W 3.38563) | - | 🔵 colmat 16.05× faster than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.25382 ± 0.0615566 (W 0.0155353) | 11.6153 ± 7.94582 (W 0.412204) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 4.01227 ± 0.0102306 (W 0.0150147) | 21.0278 ± 0.0151828 (W 0.0713603) | - | 🔵 colmat 5.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.43188 ± 0.0828869 (W 0.0479104) | 8.41047 ± 0.0845404 (W 0.0278028) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.086667 ± 0.000541286 (W 0.00118854) | 0.694369 ± 0.00237748 (W 0.11242) | - | 🔵 colmat 8.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.156275 ± 0.00019 (W 0.00039188) | 0.263212 ± 0.00167793 (W 0.00813775) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.399868 ± 0.00441162 (W 0.00182067) | 0.879312 ± 0.00308676 (W 0.0042491) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.444537 ± 0.00091 (W 0.00192666) | 0.667209 ± 0.00406832 (W 0.00550983) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.33464 ± 0.011651 (W 0.00984956) | 7.64118 ± 0.0173606 (W 0.00771453) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.12565 ± 0.0459263 (W 0.125596) | 26.0783 ± 4.51675 (W 0.20513) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 7.21984 ± 0.0227221 (W 0.00815948) | 27.7984 ± 0.0802535 (W 0.0309849) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.40346 ± 0.017812 (W 0.0477066) | 12.4569 ± 0.692403 (W 0.0379626) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.254152 ± 0.000770865 (W 0.00170092) | 0.572102 ± 0.00210502 (W 0.00179525) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.404947 ± 0.000947066 (W 0.00179083) | 0.951071 ± 0.00310677 (W 0.00126386) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridrect-8t-r1-j10282 --job-id 10282 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T031415Z-p378.1-516-after-gridrect-8t-r1-j10282/`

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
  - 8T: min 2000000 kHz, mean 2944042.59 kHz, median 2971599.0 kHz; max 47.875 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1182 sample(s))  **WARNING: run0-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (71 sample(s) across 3 cell(s); recorded; run kept).**
</details>

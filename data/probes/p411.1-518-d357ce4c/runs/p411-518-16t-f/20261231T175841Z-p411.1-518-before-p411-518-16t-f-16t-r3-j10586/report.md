# `p411-518-16t-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T18:06:09.112569Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.88%, worst 30.07% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 13 of 46 engine cells exceed 5% and carry `!`; median within-process relative SD 1.53%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066128 ± 0.00098068 (W 0.00132929) | 0.108747 ± 0.00341566 (W 0.0039112) | 0.180824 ± 0.0014989 (W 0.00179867) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065668 ± 0.00152691 (W 0.00189232) | 0.105427 ± 0.00378831 (W 0.0046994) | 0.287491 ± 0.0013391 (W 0.00196809) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 4.38× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.397627 ± 0.00105415 (W 0.00225662) | 1.25711 ± 0.00723405 (W 0.518387) | 0.95419 ± 0.0142038 (W 0.00317779) | 🔵 colmat 3.16× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 2.40× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.649499 ± 0.00262395 (W 0.00347248) | 1.4126 ± 0.0836321 (W 0.00977606) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.09421 ± 0.00853821 (W 0.00655609) | 9.24709 ± 0.0821818 (W 0.124074) | 4.66991 ± 0.00806985 (W 0.0178823) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 7.15881 ± 0.0553021 (W 0.0868552) | 10.3779 ± 0.378787 (W 0.110914) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n2048/b1` | 13.4778 ± 0.0197902 (W 0.0842284) | 32.2037 ± 0.00850534 (W 2.15743) | 14.6859 ± 0.0813353 (W 0.999563) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` (marginal: spread 0.83 of the difference) |  |
| `lu/n2048/b1 [api-inclusive]` | 30.0691 ± 0.219902 (W 0.376462) | 51.9024 ± 1.71214 (W 1.26012) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n4096/b1` | 72.5079 ± 6.10974 (W 0.579317) | 138.086 ± 3.39105 (W 2.10448) | 65.059 ± 5.51364 (W 2.62769) | 🔵 colmat 1.90× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n4096/b1 [api-inclusive]` | 132.706 ± 1.47728 (W 1.14797) | 217.609 ± 2.74933 (W 3.7739) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.837284 ± 0.00142674 (W 0.0031254) | 2.63576 ± 0.0384323 (W 0.0661039) | 1.88809 ± 0.00383698 (W 0.0132597) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.832 ± 0.0139074 (W 0.00667673) | 2.89611 ± 0.0816021 (W 0.199799) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.2507 ± 0.0539792 (W 0.1222) | 37.3175 ± 0.750978 (W 0.876424) | 2779.22 ± 68.5556 (W 50.1962) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 209.74× faster than `lapack-openblas` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 16.5901 ± 0.0563708 (W 1.27567) | 36.7 ± 1.05581 (W 1.10277) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 20.6156 ± 2.15566 (W 1.63466) | 69.1538 ± 1.25672 (W 0.826723) | 64.1954 ± 0.219784 (W 1.37177) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1024/b1 [api-inclusive]` | 25.2209 ± 4.11883 (W 0.462371) | 70.1207 ± 1.23879 (W 1.20562) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 53.0658 ± 0.895717 (W 1.33371) | 122.664 ± 19.9482 (W 1.77469) | 153.813 ± 9.29222 (W 2.24384) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 53.2215 ± 0.194972 (W 1.80432) | 119.645 ± 2.27368 (W 2.64582) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `1d7d4cc07fd983f59ea1246b919ebb716de8638e`
- toolkit commit: `6184315c529b7661fc01479972c6ab5035bcf428`
- measured binary SHA-256: `6ec57c8cfcd38ce4702356e6a1065c049c0969ab5741a9515b619556f59efa9d`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/harness/scripts/record_run.py evo2-zen5-16c-smt-off p411-518-16t-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/512/f64/f/16 --cells target/lu/1024/f64/f/16 --cells target/lu/2048/f64/f/16 --cells target/lu/4096/f64/f/16 --cells target/full_piv_lu/1024/f64/f/16 --cells target/eigh/1024/f64/f/16 --cells target/svd_values/1024/f64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p411.1-518-before-p411-518-16t-f-16t-r3-j10586 --job-id 10586 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p411-518-16t-f/20261231T175841Z-p411.1-518-before-p411-518-16t-f-16t-r3-j10586/`

**What was measured**

The `colmat-rs#518 evo2 measurement, F order: guards householder_apply/qr f64 1024x64, lu f64 n=512,1024,2048,4096, family large full_piv_lu/eigh/svd_values f64 n=1024; 16T; before 460d103b vs after d357ce4c` workload, declared in `benchmarks/suites/p411-518-16t-f.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2931987.195 kHz, median 2973677.0 kHz; max 48.625 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 960 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (41 sample(s) across 3 cell(s); recorded; run kept).**
</details>

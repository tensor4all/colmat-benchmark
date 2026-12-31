# `p411-518-16t-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T17:57:31.643881Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.77%, worst 26.59% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 13 of 46 engine cells exceed 5% and carry `!`; median within-process relative SD 1.56%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066547 ± 0.000612226 (W 0.000686361) | 0.110867 ± 0.00186137 (W 0.00448358) | 0.183014 ± 0.00260473 (W 0.00342595) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-openblas` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065068 ± 0.00232646 (W 0.00168948) | 0.110686 ± 0.00144559 (W 0.00352715) | 0.287931 ± 0.000802081 (W 0.0025409) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 4.43× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.398148 ± 0.00307303 (W 0.00356955) | 1.27418 ± 0.00673504 (W 0.0172226) | 0.9398 ± 0.144031 (W 0.00456437) | 🔵 colmat 3.20× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.647219 ± 0.00400632 (W 0.00616864) | 1.38169 ± 0.00637095 (W 0.0142087) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.09985 ± 0.0069818 (W 0.0137796) | 9.19139 ± 0.0725918 (W 0.109933) | 4.64579 ± 0.0228817 (W 0.0163513) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 7.17487 ± 0.0145472 (W 0.0109937) | 10.1788 ± 0.0504769 (W 0.124123) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 13.5634 ± 0.0706052 (W 0.055071) | 31.8439 ± 0.0229657 (W 0.464978) | 14.6289 ± 0.108297 (W 0.148722) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `lu/n2048/b1 [api-inclusive]` | 30.1952 ± 0.54496 (W 0.363173) | 52.0148 ± 0.326094 (W 2.15533) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n4096/b1` | 72.5458 ± 2.74622 (W 1.09174) | 132.043 ± 4.53283 (W 2.14271) | 65.601 ± 4.83417 (W 2.52477) | 🔵 colmat 1.82× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n4096/b1 [api-inclusive]` | 131.358 ± 0.649662 (W 1.38027) | 219.19 ± 4.04822 (W 1.71406) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.842534 ± 0.00474093 (W 0.0854472) | 2.73194 ± 0.101407 (W 0.0396621) | 1.91044 ± 0.00841816 (W 0.0106092) | 🔵 colmat 3.24× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.82728 ± 0.000540031 (W 0.00518579) | 2.85692 ± 0.0475799 (W 0.107471) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.32 ± 0.491079 (W 0.052615) | 37.3918 ± 0.203217 (W 1.00386) | 2731.51 ± 22.8757 (W 22.1846) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 205.07× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 17.0409 ± 0.442386 (W 0.435936) | 36.8656 ± 0.261848 (W 2.26999) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 20.3539 ± 0.634451 (W 1.19355) | 69.1073 ± 0.401812 (W 1.66159) | 67.0427 ± 2.8344 (W 4.19313) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n1024/b1 [api-inclusive]` | 24.7671 ± 1.7682 (W 0.943366) | 70.5011 ± 0.649941 (W 1.06553) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 52.995 ± 0.485244 (W 1.11357) | 121.644 ± 7.54569 (W 2.73784) | 156.875 ± 5.61846 (W 1.58178) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 53.0495 ± 0.825174 (W 1.21106) | 120.668 ± 2.99454 (W 1.94987) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/harness/scripts/record_run.py evo2-zen5-16c-smt-off p411-518-16t-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/512/f64/f/16 --cells target/lu/1024/f64/f/16 --cells target/lu/2048/f64/f/16 --cells target/lu/4096/f64/f/16 --cells target/full_piv_lu/1024/f64/f/16 --cells target/eigh/1024/f64/f/16 --cells target/svd_values/1024/f64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p411.1-518-before-p411-518-16t-f-16t-r2-j10586 --job-id 10586 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p411-518-16t-f/20261231T174939Z-p411.1-518-before-p411-518-16t-f-16t-r2-j10586/`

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
  - 16T: min 2000000 kHz, mean 2944607.725 kHz, median 2974755.0 kHz; max 48 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 953 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (31 sample(s) across 3 cell(s); recorded; run kept).**
</details>

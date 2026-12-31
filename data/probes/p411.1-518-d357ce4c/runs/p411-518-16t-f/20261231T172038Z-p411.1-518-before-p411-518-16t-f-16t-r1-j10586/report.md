# `p411-518-16t-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T17:29:39.662046Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.76%, worst 10.68% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 8 of 46 engine cells exceed 5% and carry `!`; median within-process relative SD 1.46%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.065638 ± 0.00307337 (W 0.000937257) | 0.108976 ± 0.00378732 (W 0.00257893) | 0.179515 ± 0.00252317 (W 0.00351506) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065597 ± 0.000363029 (W 0.000787065) | 0.108697 ± 0.00265304 (W 0.00402637) | 0.287481 ± 0.00032187 (W 0.00202785) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 4.38× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.399048 ± 0.00244537 (W 0.00209604) | 1.2553 ± 0.0082104 (W 0.0113001) | 0.94594 ± 0.00861779 (W 0.00527052) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.64918 ± 0.00141726 (W 0.00275435) | 1.39099 ± 0.0127395 (W 0.00681213) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.08932 ± 0.00284056 (W 0.0318182) | 9.16825 ± 0.187912 (W 0.107265) | 4.65931 ± 0.0164342 (W 0.0164192) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 7.18999 ± 0.0364726 (W 0.0127941) | 10.2375 ± 0.185309 (W 0.191675) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 13.4263 ± 0.0100001 (W 0.081532) | 31.5105 ± 0.119544 (W 1.92952) | 14.4418 ± 0.164612 (W 0.0672662) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `lu/n2048/b1 [api-inclusive]` | 30.4534 ± 0.23737 (W 0.701569) | 52.1183 ± 0.895353 (W 1.92414) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n4096/b1` | 71.1856 ± 1.28982 (W 1.84558) | 131.801 ± 7.22728 (W 1.74871) | 64.1036 ± 1.71007 (W 2.77261) | 🔵 colmat 1.85× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n4096/b1 [api-inclusive]` | 133.978 ± 3.55029 (W 1.28813) | 217.252 ± 4.52946 (W 6.20975) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.840904 ± 0.00154049 (W 0.00570346) | 2.60539 ± 0.0291993 (W 0.0331553) | 1.90526 ± 0.0711349 (W 0.23194) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.83361 ± 0.0129558 (W 0.00707707) | 2.89557 ± 0.0880056 (W 0.0624615) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.2043 ± 0.210645 (W 0.0656997) | 37.1504 ± 0.220051 (W 1.01734) | 2825.76 ± 76.3531 (W 17.756) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 214.00× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 16.5436 ± 0.206228 (W 0.0533305) | 36.5403 ± 0.321932 (W 1.35049) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 20.3609 ± 0.0638815 (W 0.121765) | 69.1641 ± 0.480955 (W 1.07354) | 65.0389 ± 1.03383 (W 1.20374) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-openblas` |  |
| `eigh/n1024/b1 [api-inclusive]` | 24.3534 ± 0.0665695 (W 0.901175) | 70.0686 ± 0.413743 (W 1.98323) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 53.4343 ± 0.28207 (W 0.866691) | 122.849 ± 0.988595 (W 2.8762) | 156.123 ± 0.691879 (W 2.72637) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-openblas` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 54.0443 ± 2.68008 (W 1.27404) | 120.697 ± 1.39678 (W 2.31981) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- command: `/home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/harness/scripts/record_run.py evo2-zen5-16c-smt-off p411-518-16t-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/512/f64/f/16 --cells target/lu/1024/f64/f/16 --cells target/lu/2048/f64/f/16 --cells target/lu/4096/f64/f/16 --cells target/full_piv_lu/1024/f64/f/16 --cells target/eigh/1024/f64/f/16 --cells target/svd_values/1024/f64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p411.1-518-before-p411-518-16t-f-16t-r1-j10586 --job-id 10586 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p411-518-16t-f/20261231T172038Z-p411.1-518-before-p411-518-16t-f-16t-r1-j10586/`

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
  - 16T: min 2000000 kHz, mean 2941227.123 kHz, median 2974923.5 kHz; max 47.125 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 971 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (38 sample(s) across 3 cell(s); recorded; run kept).**
</details>

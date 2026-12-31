# `p411-518-16t-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T17:48:29.277173Z`
- colmat (fork, measured) commit: `d357ce4c559c5191a20a45b8664731811d0ea179`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.45%, worst 25.18% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 7 of 46 engine cells exceed 5% and carry `!`; median within-process relative SD 1.76%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066638 ± 0.00072037 (W 0.00108035) | 0.114066 ± 0.00529666 (W 0.00396476) | 0.182365 ± 0.00388821 (W 0.00372006) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065758 ± 0.00142423 (W 0.0013332) | 0.113156 ± 0.00774844 (W 0.00275028) | 0.286261 ± 0.000669054 (W 0.00331448) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 4.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.388107 ± 0.00272325 (W 0.00234293) | 1.26776 ± 0.00150387 (W 0.010143) | 0.94112 ± 0.00850927 (W 0.00300556) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.61608 ± 0.00661949 (W 0.00268086) | 1.3896 ± 0.0270587 (W 0.0144177) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.14401 ± 0.0745596 (W 0.00542764) | 10.0327 ± 0.418533 (W 1.07416) | 4.7035 ± 0.0266192 (W 0.0401867) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 6.96059 ± 0.17068 (W 0.0382505) | 10.3398 ± 0.0928188 (W 0.211373) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 13.3214 ± 0.501347 (W 0.64159) | 31.9478 ± 0.440251 (W 1.30928) | 14.6491 ± 0.613844 (W 0.108076) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` (marginal: spread 0.84 of the difference) | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 30.543 ± 0.202025 (W 1.30422) | 51.7041 ± 0.325834 (W 1.21653) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n4096/b1` | 71.9408 ± 0.417518 (W 0.878058) | 141.518 ± 17.822 (W 19.1391) | 66.0695 ± 1.668 (W 1.73894) | 🔵 colmat 1.97× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n4096/b1 [api-inclusive]` | 132.45 ± 1.70279 (W 2.2716) | 213.049 ± 5.19376 (W 7.41755) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.745596 ± 0.0101091 (W 0.00442968) | 2.60953 ± 0.0557762 (W 0.0701825) | 1.90793 ± 0.00927382 (W 0.0123878) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.66108 ± 0.00761497 (W 0.0110923) | 2.87168 ± 0.0423996 (W 0.0644152) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.4283 ± 0.0462894 (W 0.0215411) | 37.0716 ± 0.38914 (W 1.01234) | 2736.72 ± 95.9679 (W 38.1705) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 203.80× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 15.7444 ± 0.042107 (W 0.0341371) | 36.761 ± 0.244384 (W 1.40905) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 19.7854 ± 0.0178431 (W 0.124593) | 69.2837 ± 1.74174 (W 1.99374) | 64.9024 ± 0.429312 (W 1.46425) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-openblas` |  |
| `eigh/n1024/b1 [api-inclusive]` | 23.9293 ± 0.113807 (W 0.198585) | 71.489 ± 1.53251 (W 1.40393) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 53.7552 ± 0.74636 (W 1.14553) | 123.366 ± 2.70515 (W 1.99889) | 160.931 ± 3.66605 (W 1.72073) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.99× faster than `lapack-openblas` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 53.2239 ± 0.341192 (W 1.32962) | 124.758 ± 1.49224 (W 3.27258) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `ea09bbafb179043b981571ed3a622a0bf120f53ece82f8b44221419e326cc6f5`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/harness/scripts/record_run.py evo2-zen5-16c-smt-off p411-518-16t-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/512/f64/f/16 --cells target/lu/1024/f64/f/16 --cells target/lu/2048/f64/f/16 --cells target/lu/4096/f64/f/16 --cells target/full_piv_lu/1024/f64/f/16 --cells target/eigh/1024/f64/f/16 --cells target/svd_values/1024/f64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p411.1-518-after-p411-518-16t-f-16t-r2-j10586 --job-id 10586 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p411-518-16t-f/20261231T174002Z-p411.1-518-after-p411-518-16t-f-16t-r2-j10586/`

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
  - 16T: min 2000000 kHz, mean 2929810.027 kHz, median 2973924.0 kHz; max 48.125 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 966 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (48 sample(s) across 3 cell(s); recorded; run kept).**
</details>

# `p17-518-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T14:21:19.200031Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.51%, worst 23.60% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 5 of 21 engine cells exceed 5% and carry `!`; median within-process relative SD 1.96%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.069378 ± 0.0014799 (W 0.0016691) | 0.107837 ± 0.00156836 (W 0.00408713) | 0.184464 ± 0.000803953 (W 0.00219792) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-openblas` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.067418 ± 0.00199705 (W 0.00131857) | 0.111796 ± 0.014448 (W 0.00451612) | 0.286761 ± 0.000160416 (W 0.00352513) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 4.25× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.406107 ± 0.00492951 (W 0.00304808) | 1.24682 ± 0.00487546 (W 0.0103956) | 0.93647 ± 0.0128172 (W 0.00496713) | 🔵 colmat 3.07× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.658199 ± 0.0024088 (W 0.00248793) | 1.38519 ± 0.142081 (W 0.154004) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 13.4324 ± 0.792368 (W 0.976837) | 31.5962 ± 0.768025 (W 1.81496) | 14.4682 ± 0.0160907 (W 0.925469) | 🔵 colmat 2.35× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 31.0531 ± 0.257525 (W 0.616369) | 52.647 ± 0.626947 (W 0.577899) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n4096/b1` | 70.7582 ± 0.606995 (W 1.8736) | 124.645 ± 1.9111 (W 2.44354) | 63.8985 ± 0.25354 (W 2.69631) | 🔵 colmat 1.76× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-openblas` |  |
| `lu/n4096/b1 [api-inclusive]` | 131.51 ± 2.21324 (W 1.48519) | 210.687 ± 5.73056 (W 30.8098) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `1d7d4cc07fd983f59ea1246b919ebb716de8638e`
- toolkit commit: `6184315c529b7661fc01479972c6ab5035bcf428`
- measured binary SHA-256: `7be57eb354cd56f1f7a1926c9efa4ec166da79c7357b91c0aad85da38a05eacf`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/p1.7-518-fix/harness/scripts/record_run.py evo2-zen5-16c-smt-off p17-518-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w8/p1.7-518-fix/colmat-before --upstream /home/shinaoka/projects/workers/evo-w8/p1.7-518-fix/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/2048/f64/f/16 --cells target/lu/4096/f64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p1.7-518-fix-before-f-16t-r1-j10558 --job-id 10558 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p17-518-f/20261231T141555Z-p1.7-518-fix-before-f-16t-r1-j10558/`

**What was measured**

The `colmat-rs#518 evo2 fix measurement, F (column-major) order: householder_apply f64 1024x64, qr f64 1024x64, lu f64 2048 and 4096; 16T; before 460d103b vs fix 0b391d6c` workload, declared in `benchmarks/suites/p17-518-f.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 16T: min 2000000 kHz, mean 2871675.567 kHz, median 2972667.0 kHz; max 47.625 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 556 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (40 sample(s) across 3 cell(s); recorded; run kept).**
</details>

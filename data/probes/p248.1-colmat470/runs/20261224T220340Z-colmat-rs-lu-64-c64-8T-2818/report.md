# `colmat-470-executable` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T22:04:19.776968Z`
- colmat (fork, measured) commit: `215534a4077397ba5ca1b25543471d3fd36f7cac`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: none (this run measured no vendor library)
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
Each process retains 5 chronological calls; 4 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.17%, worst 2.61% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 0 of 8 engine cells exceed 5% and carry `!`; median within-process relative SD 0.73%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, factor-guards

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | vs `faer` | notes |
|---|---|---|---|---|
| `lu/n64/b1` | 0.036949 ± 2.51661e-05 (W 0.000264376) | 0.032004 ± 0.000204512 (W 0.000106493) | 🔴 colmat 1.15× slower than `faer` |  |
| `lu/n64/b1 [api-inclusive]` | 0.0381085 ± 0.000203167 (W 0.000234828) | 0.030629 ± 0.000221717 (W 0.000431489) | 🔴 colmat 1.24× slower than `faer` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, factor-guards

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | vs `faer` | notes |
|---|---|---|---|---|
| `lu/n64/b1` | 0.030254 ± 7.07107e-05 (W 0.000167022) | 0.026599 ± 0.000145917 (W 0.000152954) | 🔴 colmat 1.14× slower than `faer` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034674 ± 0.000183189 (W 0.000295257) | 0.029914 ± 0.000328773 (W 0.00114159) | 🔴 colmat 1.16× slower than `faer` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `ef20b39845384c5ff82a5c3d46ed845a23946e8f`
- toolkit commit: `ec01be2a6729722109f117e8b645999f044fb1a8`
- measured binary SHA-256: `bc675719694d8b0da1a29a6f362f65a2e78afa16391c10d74bda80844e749bd5`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-470-executable --checkout /home/shinaoka/work/p248.1-colmat470/colmat-rs --upstream /home/shinaoka/work/p248.1-colmat470/upstream --regimes factor-guards --families lu --shapes 64 --dtypes c64 --threads 8 --engines colmat,faer --reps 5 --aa 4 --prime-ms 250 --label colmat-rs-lu-64-c64-8T-2818 --job-id 2818 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-470-executable/20261224T220340Z-colmat-rs-lu-64-c64-8T-2818/`

**What was measured**

The `colmat-rs #470 acceptance executable grid` workload, declared in `benchmarks/suites/colmat-470-executable.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 5 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2302519.484 kHz, median 2000000.0 kHz; max 35 °C; observer `8-15`; min_freq_khz 2850000 (4 cell(s), 8 sample(s))  **WARNING: run0-factor-guards-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-factor-guards-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-factor-guards-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run3-factor-guards-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (8 sample(s) across 4 cell(s); recorded; run kept).**
</details>

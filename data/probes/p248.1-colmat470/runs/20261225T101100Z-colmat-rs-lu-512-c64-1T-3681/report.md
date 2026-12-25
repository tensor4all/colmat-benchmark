# `colmat-470-executable` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-25T10:11:44.977044Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.67%, worst 2.17% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 0 of 8 engine cells exceed 5% and carry `!`; median within-process relative SD 0.13%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, factor-guards

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | vs `faer` | notes |
|---|---|---|---|---|
| `lu/n512/b1` | 5.38762 ± 0.0108065 (W 0.00421176) | 17.3045 ± 0.0720196 (W 0.0388688) | 🔵 colmat 3.21× faster than `faer` |  |
| `lu/n512/b1 [api-inclusive]` | 6.97875 ± 0.0530033 (W 0.0102769) | 8.95331 ± 0.0149084 (W 0.0144456) | 🔵 colmat 1.28× faster than `faer` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, factor-guards

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | vs `faer` | notes |
|---|---|---|---|---|
| `lu/n512/b1` | 5.2199 ± 0.064165 (W 0.00680827) | 5.59588 ± 0.0222047 (W 0.00681834) | 🔵 colmat 1.07× faster than `faer` |  |
| `lu/n512/b1 [api-inclusive]` | 6.68858 ± 0.0148678 (W 0.00738958) | 7.17606 ± 0.0114074 (W 0.00991764) | 🔵 colmat 1.07× faster than `faer` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `d1e52f8bcd42a60ed7b0d1bf47a91739b15f6912`
- toolkit commit: `ec01be2a6729722109f117e8b645999f044fb1a8`
- measured binary SHA-256: `3b034d5f29ca9becd3d1d2fb3db5c7f485d91ed72da114987aa4a04557fc105c`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-470-executable --checkout /home/shinaoka/work/p248.1-colmat470/colmat-rs --upstream /home/shinaoka/work/p248.1-colmat470/upstream --regimes factor-guards --families lu --shapes 512 --dtypes c64 --threads 1 --engines colmat,faer --reps 5 --aa 4 --prime-ms 250 --label colmat-rs-lu-512-c64-1T-3681 --job-id 3681 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-470-executable/20261225T101100Z-colmat-rs-lu-512-c64-1T-3681/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 5 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2962184 kHz, mean 2971805.115 kHz, median 2970270.5 kHz; max 34 °C; observer `8-15`; min_freq_khz 2850000 (4 cell(s), 52 sample(s))
</details>

# `p411-518-8t-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T18:37:07.751072Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.56%, worst 7.03% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 2 of 20 engine cells exceed 5% and carry `!`; median within-process relative SD 0.49%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.64036 ± 0.0215504 (W 0.00629197) | 6.04084 ± 0.0690641 (W 0.0566511) | 3.11422 ± 0.017569 (W 0.0142118) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 5.84227 ± 0.108699 (W 0.0152591) | 6.35705 ± 0.0533396 (W 0.0759702) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 14.6289 ± 0.0603121 (W 0.0686154) | 24.9887 ± 0.97241 (W 0.101394) | 14.675 ± 0.0629196 (W 0.014618) | 🔵 colmat 1.71× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 30.1906 ± 0.26836 (W 0.184683) | 45.8277 ± 0.51798 (W 0.368171) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n4096/b1` | 97.4614 ± 0.643392 (W 0.210274) | 136.823 ± 0.650781 (W 0.725292) | 96.4913 ± 2.94051 (W 0.0996482) | 🔵 colmat 1.40× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n4096/b1 [api-inclusive]` | 156.113 ± 1.61403 (W 0.784805) | 216.365 ± 0.800376 (W 8.93017) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.64933 ± 0.00103443 (W 0.00170498) | 1.76858 ± 0.0365705 (W 0.0388407) | 0.838384 ± 0.00600853 (W 0.00407869) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.44688 ± 0.0130564 (W 0.00160045) | 1.83014 ± 0.0179837 (W 0.0423891) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/harness/scripts/record_run.py evo2-zen5-16c-smt-off p411-518-8t-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/upstream-faer --cells target/lu/512/f64/f/8 --cells target/lu/1024/f64/f/8 --cells target/lu/2048/f64/f/8 --cells target/lu/4096/f64/f/8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p411.1-518-after-p411-518-8t-f-8t-r2-j10627 --job-id 10627 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p411-518-8t-f/20261231T183326Z-p411.1-518-after-p411-518-8t-f-8t-r2-j10627/`

**What was measured**

The `colmat-rs#518 evo2 measurement, F order: lu f64 n=512,1024,2048,4096; 8T; before 460d103b vs after d357ce4c` workload, declared in `benchmarks/suites/p411-518-8t-f.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 8T: min 2000000 kHz, mean 2919414.52 kHz, median 2973085.0 kHz; max 47.625 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 635 sample(s))  **WARNING: run0-target-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (31 sample(s) across 3 cell(s); recorded; run kept).**
</details>

# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `12` logical CPUs, L3 `24 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-12-30T21:34:58.743164Z`
- colmat (fork, measured) commit: `460d103b6dafff60850a99233decaecf7a1550cf`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.34, linked shared, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.34 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=128; mapped=/home/shinaoka/projects/workers/.archive/evo-w12-evo-w12-2026-12-29-14/mm/env/lib/libopenblasp-r0.3.34.so`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.45%, worst 4.39% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 0 of 9 engine cells exceed 5% and carry `!`; median within-process relative SD 0.53%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, declared, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.06906 ± 0.000172541 (W 0.00025128) | 0.128159 ± 0.00184431 (W 0.000765594) | 0.079639 ± 0.000188247 (W 0.00030521) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.08025 ± 0.000535688 (W 0.000189687) | 0.141063 ± 0.00108499 (W 0.000959337) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, declared, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.108443 ± 0.000979119 (W 0.000917819) | 0.352339 ± 0.00455476 (W 0.00402248) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.119213 ± 0.00287141 (W 0.000379994) | 0.166983 ± 0.00107897 (W 0.00199343) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`.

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
- measured binary SHA-256: `3322ef4eeb6a5c5d8363fb2d456fba03176609ea01068ed1b74309f472254fd7`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 100.0% including SMT siblings, 1 attempts
- command: `/home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/rehearse_record.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 4 --families lu --shapes 1024x64 --dtypes f64 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridrect-4t-rehearse-r1-jmanual --job-id manual --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261230T213358Z-p378.1-516-before-gridrect-4t-rehearse-r1-jmanual/`

**What was measured**

The `colmat-rs#516 lu/full_piv_lu/solve 4T/8T declared grid, order f and c, four native dtypes, ABBA 3 rounds` workload, declared in `benchmarks/suites/p378-516-grid.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked shared; openblas 0.3.34; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.34 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=128; mapped=/home/shinaoka/projects/workers/.archive/evo-w12-evo-w12-2026-12-29-14/mm/env/lib/libopenblasp-r0.3.34.so`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `12`
- L3: `24 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `shinaoka-EVO-X1Pro`
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **declared**, process allowed `0-3` (4 CPUs, per NUMA node 4, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(b) declared set** - the wrapper pinned each row to the profile's list; the site did not allocate it, and the set is a claim this harness enforced and read back.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 4905481 kHz, mean 5047814.854 kHz, median 5008008.5 kHz; max 86 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 24 sample(s))
</details>

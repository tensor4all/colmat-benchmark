# `p17-518-rehearse-c` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `12` logical CPUs, L3 `24 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-12-31T14:04:11.808051Z`
- colmat (fork, measured) commit: `460d103b6dafff60850a99233decaecf7a1550cf`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=12`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.97%, worst 4.57% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 0 of 8 engine cells exceed 5% and carry `!`; median within-process relative SD 1.15%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, target

Threads: `4T` (CPU 4-7, declared, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.102551 ± 0.00106303 (W 0.00106027) | 0.095208 ± 0.000306736 (W 0.000287877) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.101189 ± 0.0023145 (W 0.000866156) | 0.09679 ± 0.00118016 (W 0.000983798) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, target

Threads: `4T` (CPU 4-7, declared, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.456492 ± 0.00259849 (W 0.00591525) | 1.90809 ± 0.0106352 (W 0.0353097) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.625327 ± 0.00791413 (W 0.00302453) | 0.875484 ± 0.00875852 (W 0.0181425) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`.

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
- measured binary SHA-256: `c4c2b249b7668d9a0e2fa8a50eb9631ca088a5237c8bd28c007eac905d20424f`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 100.0% including SMT siblings, 4 attempts
- command: `/home/shinaoka/projects/workers/evo-w8/p1.7-518-fix/rehearse_record.py evo2-zen5-16c-smt-off p17-518-rehearse-c --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w8/p1.7-518-fix/colmat-before --upstream /home/shinaoka/projects/workers/evo-w8/p1.7-518-fix/upstream-faer --cells target/householder_apply/1024x64/f64/c/4 --cells target/qr/1024x64/f64/c/4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p1.7-518-rehearsal-before-c-4t --job-id manual --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=c`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p17-518-rehearse-c/20261231T140311Z-p1.7-518-rehearsal-before-c-4t/`

**What was measured**

The `colmat-rs#518 evo2 fix rehearsal, C (row-major) order: householder_apply f64 1024x64, qr f64 1024x64; 4T; before 460d103b` workload, declared in `benchmarks/suites/p17-518-rehearse-c.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=12`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `12`
- L3: `24 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `shinaoka-EVO-X1Pro`
- CPU sets: 4T -> `4-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **declared**, process allowed `4-7` (4 CPUs, per NUMA node 4, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(b) declared set** - the wrapper pinned each row to the profile's list; the site did not allocate it, and the set is a claim this harness enforced and read back.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 1974534 kHz, mean 3279395.037 kHz, median 3301360.0 kHz; max 50.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 27 sample(s))  **WARNING: run1-target-4t.freq.csv: the measured CPUs fell to 2088020 kHz, below the profile's min_freq_khz 2850000; run2-target-4t.freq.csv: the measured CPUs fell to 1974534 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (2 sample(s) across 2 cell(s); recorded; run kept).**
</details>

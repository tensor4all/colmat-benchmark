# `p17-518-rehearse-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `12` logical CPUs, L3 `24 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-12-31T14:03:10.016743Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 104.44%, worst 1173.49% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 19 of 21 engine cells exceed 5% and carry `!`; median within-process relative SD 17.11%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `4T` (CPU 4-7, declared, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.139911 ± 0.775097 (W 0.0365869) | 0.148808 ± 0.000617944 (W 0.0429504) | 0.196587 ± 0.00283095 (W 0.00289377) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.141844 ± 0.0299419 (W 1.41808) | 0.168213 ± 0.0225494 (W 1.31954) | 0.274332 ± 0.0134752 (W 2.23247) | · | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `4T` (CPU 4-7, declared, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.428029 ± 2.89333 (W 2.74266) | 4.85614 ± 3.724 (W 7.5621) | 4.94315 ± 2.65436 (W 2.69336) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 5.69293 ± 21.2189 (W 2.73332) | 4.90387 ± 7.30223 (W 2.62167) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `4T` (CPU 4-7, declared, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 38.8205 ± 99.4072 (W 0.179204) | 48.1069 ± 67.6916 (W 0.434514) | 44.3519 ± 7.11223 (W 0.139392) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 56.8078 ± 258.489 (W 0.419272) | 70.6035 ± 71.1678 (W 0.523397) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n4096/b1` | 283.198 ± 46.4258 (W 6.80798) | 316.752 ± 376.222 (W 1.74329) | 307.025 ± 43.906 (W 0.337194) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n4096/b1 [api-inclusive]` | 345.464 ± 73.2875 (W 0.974177) | 407.493 ± 244.878 (W 2.13913) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- command: `/home/shinaoka/projects/workers/evo-w8/p1.7-518-fix/rehearse_record.py evo2-zen5-16c-smt-off p17-518-rehearse-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w8/p1.7-518-fix/colmat-before --upstream /home/shinaoka/projects/workers/evo-w8/p1.7-518-fix/upstream-faer --cells target/householder_apply/1024x64/f64/f/4 --cells target/qr/1024x64/f64/f/4 --cells target/lu/2048/f64/f/4 --cells target/lu/4096/f64/f/4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p1.7-518-rehearsal-before-f-4t --job-id manual --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p17-518-rehearse-f/20261231T135538Z-p1.7-518-rehearsal-before-f-4t/`

**What was measured**

The `colmat-rs#518 evo2 fix rehearsal, F (column-major) order: householder_apply f64 1024x64, qr f64 1024x64, lu f64 2048 and 4096; 4T; before 460d103b` workload, declared in `benchmarks/suites/p17-518-rehearse-f.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 4T: min 621622 kHz, mean 3243598.554 kHz, median 3296939.0 kHz; max 99.125 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 843 sample(s))  **WARNING: run0-target-4t.freq.csv: the measured CPUs fell to 621622 kHz, below the profile's min_freq_khz 2850000; run1-target-4t.freq.csv: the measured CPUs fell to 621622 kHz, below the profile's min_freq_khz 2850000; run2-target-4t.freq.csv: the measured CPUs fell to 621622 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (35 sample(s) across 3 cell(s); recorded; run kept).**
</details>

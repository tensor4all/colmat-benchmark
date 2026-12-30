# `p371-518-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T08:32:52.984468Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.79%, worst 18.42% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 3 of 37 engine cells exceed 5% and carry `!`; median within-process relative SD 0.99%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066468 ± 0.000885005 (W 0.00104943) | 0.110597 ± 0.00179576 (W 0.003921) | 0.181094 ± 0.00271356 (W 0.00282104) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-openblas` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.067578 ± 0.000822091 (W 0.000720819) | 0.108737 ± 0.00230003 (W 0.00289646) | 0.284671 ± 0.000283608 (W 0.00260635) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 4.21× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.408307 ± 0.000841695 (W 0.00171953) | 1.22234 ± 0.0246752 (W 0.0104327) | 0.93649 ± 0.00286212 (W 0.00234478) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.657039 ± 0.00117251 (W 0.00400877) | 1.37033 ± 0.101372 (W 0.00830154) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/64x1024/b1` | 0.045318 ± 0.000741242 (W 0.000761346) | 0.094907 ± 0.00174506 (W 0.00526108) | 0.255882 ± 0.00103273 (W 0.00135922) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 5.65× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.077598 ± 0.000357562 (W 0.00141556) | 0.134026 ± 0.00451084 (W 0.00577793) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n64/b1` | 0.130716 ± 0.00155618 (W 0.000562646) | 0.32932 ± 0.000975664 (W 0.00178637) | 0.233853 ± 0.00220422 (W 0.00133628) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.141656 ± 0.0010578 (W 0.000662415) | 0.33086 ± 0.0015403 (W 0.00182517) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.33133 ± 0.000820073 (W 0.00222746) | 0.428277 ± 0.00210083 (W 0.00495323) | 0.387148 ± 0.00336371 (W 0.00404728) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.406477 ± 0.000745408 (W 0.00387604) | 0.504844 ± 0.00384058 (W 0.00504761) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n512/b1` | 21.728 ± 0.322377 (W 0.756489) | 39.3568 ± 0.612397 (W 0.953701) | 44.3551 ± 4.61305 (W 2.58264) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 21.7544 ± 0.196812 (W 0.155149) | 39.8164 ± 0.660461 (W 0.643548) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-tiny

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x64/b1` | 0.00319 ± 4.58258e-05 (W 7.0214e-05) | 0.00665 ± 0.000111505 (W 0.000462223) | 0.00579 ± 1.73205e-05 (W 2.40832e-05) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-tiny

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00216 ± 2.08167e-05 (W 4.84768e-05) | 0.00327 ± 0 (W 2.90551e-05) | 0.00454 ± 2e-05 (W 3.52023e-05) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `1d7d4cc07fd983f59ea1246b919ebb716de8638e`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `eb9f45957bda5fbd9f0a4479a8991101d8cd79165c6e4bceb06ac4a8b122dad3`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off p371-518-f --vendor openblas --checkout /home/shinaoka/work/p371.1-colmat518/extern/colmat-before --upstream /home/shinaoka/work/p371.1-colmat518/extern/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/1024x64/c64/f/16 --cells target/lu/64x1024/f64/f/16 --cells target/svd_values/512/c64/f/16 --cells target/eigh/64/f64/f/16 --cells gemm-tiny/gemm/64x64x64/f64/f/16 --cells gemm-tiny/gemm/32x32x32/c64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p371.1-518-before-f-16t-r1-j10083 --job-id 10083 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p371-518-f/20261230T082044Z-p371.1-518-before-f-16t-r1-j10083/`

**What was measured**

The `colmat-rs#518 evo2 quiet-host probe, F (column-major) order: 13 shapes across householder_apply, qr, qr_factor, lu, svd_values, eigh, gemm; 4T and 16T; before 460d103b vs after 335fb5f7` workload, declared in `benchmarks/suites/p371-518-f.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2940428.581 kHz, median 2969960.5 kHz; max 36.85 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 147 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tiny-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tiny-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tiny-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (12 sample(s) across 6 cell(s); recorded; run kept).**
</details>

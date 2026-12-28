# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T15:14:26.342733Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `aocl` 5.2.0, linked shared, kernel `blis=zen5, flame=avx512`, openmp threading, config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.80%, worst 3.70% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 0 of 36 engine cells exceed 5% and carry `!`; median within-process relative SD 0.19%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 11.4897 ± 0.108484 (W 0.0151451) | 42.3435 ± 0.202014 (W 0.104416) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 15.4418 ± 0.0930089 (W 0.0493077) | 41.6557 ± 0.066851 (W 0.0557453) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 35.4447 ± 0.0942056 (W 0.0821023) | 103.502 ± 0.627828 (W 0.219504) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 46.8647 ± 0.281791 (W 0.184021) | 102.377 ± 2.10348 (W 0.142083) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 12.2607 ± 0.0504195 (W 0.0160588) | 34.4794 ± 0.118684 (W 0.0482918) | 2496.46 ± 10.1279 (W 124.295) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 203.61× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 14.2023 ± 0.0858843 (W 0.0194125) | 33.1397 ± 0.0335822 (W 0.0540339) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 38.6103 ± 0.0909176 (W 0.0583539) | 85.3598 ± 0.243831 (W 0.0745281) | 8888.57 ± 42.5793 (W 7.17035) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 230.21× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 42.3361 ± 0.181418 (W 0.0735588) | 82.4259 ± 0.0931817 (W 0.208337) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 25.7752 ± 0.0475655 (W 0.0491205) | 59.8763 ± 0.563098 (W 0.0502523) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 33.9623 ± 0.157908 (W 0.0271353) | 62.0286 ± 1.00088 (W 0.585248) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 119.051 ± 0.28609 (W 0.998165) | 178.239 ± 0.519631 (W 0.396571) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 122.572 ± 0.193265 (W 0.641655) | 194.636 ± 1.92193 (W 2.03141) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 26.697 ± 0.0598455 (W 0.012399) | 52.6797 ± 0.36472 (W 0.0648436) | 7589.25 ± 34.3084 (W 4.2051) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 284.27× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 31.8526 ± 0.107012 (W 0.085447) | 51.8025 ± 0.267222 (W 0.133021) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 109.243 ± 0.133711 (W 0.161306) | 159.724 ± 0.247349 (W 0.411734) | 25724.3 ± 58.8411 (W 13.5152) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 235.48× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 118.907 ± 0.635735 (W 0.761779) | 174.788 ± 0.826887 (W 0.603285) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `06905cbfb8cbace247b71dbe9541ba58997b2c1e`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `657219a9141d94d4d2b40f1ea8f02451185526016483f8e703d3d39a93bfbb00`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-large-aocl-t8-a --regimes linalg-large --families full_piv_lu`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T145801Z-p276.2-large-aocl-t8-a/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.2.0; kernel dispatched to `blis=zen5, flame=avx512`; openmp threading; config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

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
  - 8T: min 2000000 kHz, mean 2936933.973 kHz, median 2978497.5 kHz; max 46.375 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 4056 sample(s))  **WARNING: run0-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (48 sample(s) across 3 cell(s); recorded; run kept).**
</details>

# `p371-518-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T07:50:52.041575Z`
- colmat (fork, measured) commit: `335fb5f76621695821f6636966025356c9e9d679`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.02%, worst 22.22% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 2 of 37 engine cells exceed 5% and carry `!`; median within-process relative SD 0.46%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.102967 ± 0.00030153 (W 0.00100021) | 0.098607 ± 0.000828191 (W 0.000604318) | 0.172295 ± 0.00123012 (W 0.00192672) | · | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.103737 ± 0.00118935 (W 0.000810566) | 0.101137 ± 0.00263652 (W 0.000922616) | 0.248883 ± 0.00459526 (W 0.00200294) | · | 🔵 colmat 2.40× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.392417 ± 0.00391714 (W 0.00125868) | 0.60983 ± 0.0025276 (W 0.00111584) | 0.903231 ± 0.0107912 (W 0.00406023) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.585302 ± 0.00316557 (W 0.00255187) | 0.839763 ± 0.0221244 (W 0.0130455) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/64x1024/b1` | 0.058499 ± 0.000344123 (W 0.000310028) | 0.084038 ± 0.0107102 (W 0.0144399) | 0.274321 ± 0.000833889 (W 0.00122418) | 🔵 colmat 1.44× faster than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 4.69× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.072838 ± 0.00029023 (W 0.0003111) | 0.099737 ± 0.00165601 (W 0.0105479) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n64/b1` | 0.115266 ± 0.000147309 (W 0.000199635) | 0.31894 ± 7.57188e-05 (W 0.00091911) | 0.226743 ± 0.00125129 (W 0.00090837) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.123006 ± 0.000787485 (W 0.000359277) | 0.3209 ± 0.0022935 (W 0.00131331) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.270182 ± 0.000250593 (W 0.00158002) | 0.356849 ± 0.000912268 (W 0.0020617) | 0.295271 ± 0.00151135 (W 0.00116493) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.309401 ± 0.000859649 (W 0.00114461) | 0.390068 ± 0.0018876 (W 0.001581) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n512/b1` | 20.7392 ± 0.040753 (W 0.0495849) | 38.9525 ± 0.0241827 (W 0.0423093) | 39.9715 ± 0.192117 (W 0.0566059) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` |  |
| `svd_values/n512/b1 [api-inclusive]` | 20.891 ± 0.105826 (W 0.0829019) | 39.0516 ± 0.0318594 (W 0.0369427) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-tiny

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x64/b1` | 0.00248 ± 1.73205e-05 (W 2.50998e-05) | 0.011209 ± 3.06649e-05 (W 0.00059535) | 0.00574 ± 9.45163e-05 (W 3.22831e-05) | 🔵 colmat 4.52× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-tiny

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 2.08167e-05 (W 2.07364e-05) | 0.00326 ± 1.73205e-05 (W 2.18449e-05) | 0.00451 ± 6.08276e-06 (W 1.54337e-05) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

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
- measured binary SHA-256: `34a5483112177c21f2b7aa96f9676392af0c753ce6081befa303508bb2d9784e`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off p371-518-f --vendor openblas --checkout /home/shinaoka/work/p371.1-colmat518/extern/colmat-after --upstream /home/shinaoka/work/p371.1-colmat518/extern/upstream-faer --cells target/householder_apply/1024x64/f64/f/4 --cells target/qr/1024x64/f64/f/4 --cells target/lu/1024x64/c64/f/4 --cells target/lu/64x1024/f64/f/4 --cells target/svd_values/512/c64/f/4 --cells target/eigh/64/f64/f/4 --cells gemm-tiny/gemm/64x64x64/f64/f/4 --cells gemm-tiny/gemm/32x32x32/c64/f/4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p371.1-518-after-f-4t-r2-j10082 --job-id 10082 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p371-518-f/20261230T074448Z-p371.1-518-after-f-4t-r2-j10082/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2956000.061 kHz, median 2966979.0 kHz; max 34 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 142 sample(s))  **WARNING: run2-target-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tiny-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (3 sample(s) across 2 cell(s); recorded; run kept).**
</details>

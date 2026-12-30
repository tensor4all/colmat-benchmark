# `p371-518-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T08:09:21.853075Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.70%, worst 11.27% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 5 of 37 engine cells exceed 5% and carry `!`; median within-process relative SD 0.56%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.100047 ± 0.00109412 (W 0.000841261) | 0.099576 ± 0.00253185 (W 0.000797278) | 0.172595 ± 0.00741549 (W 0.0027069) | · | 🔵 colmat 1.73× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.103647 ± 0.000206108 (W 0.00111092) | 0.103237 ± 0.00162273 (W 0.00129189) | 0.248003 ± 0.000456812 (W 0.00283132) | · | 🔵 colmat 2.39× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.398097 ± 0.000311929 (W 0.00100966) | 0.61232 ± 0.00140622 (W 0.00660059) | 0.887453 ± 0.0101622 (W 0.0025942) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.587551 ± 0.000493322 (W 0.00316161) | 0.828204 ± 0.0191829 (W 0.0212453) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/64x1024/b1` | 0.059018 ± 0.000169214 (W 0.00019773) | 0.084227 ± 0.00307012 (W 0.0132456) | 0.275221 ± 0.000303985 (W 0.00102378) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 4.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.072218 ± 0.00026704 (W 0.000294469) | 0.111056 ± 0.00634608 (W 0.0112176) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n64/b1` | 0.115336 ± 0.000395563 (W 0.000479924) | 0.31755 ± 4.72582e-05 (W 0.00104784) | 0.226843 ± 0.00020108 (W 0.00113548) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.122426 ± 0.000308432 (W 0.00162906) | 0.31797 ± 0.000467582 (W 0.00110846) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.271591 ± 0.00096917 (W 0.00139021) | 0.355159 ± 0.000747494 (W 0.0020619) | 0.294851 ± 0.00127026 (W 0.00153866) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31076 ± 0.0011169 (W 0.00184075) | 0.390048 ± 0.00151269 (W 0.00137666) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n512/b1` | 21.095 ± 0.119629 (W 0.0948608) | 38.1197 ± 0.128787 (W 0.0451883) | 39.8157 ± 0.0621517 (W 0.0382465) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` |  |
| `svd_values/n512/b1 [api-inclusive]` | 21.3357 ± 0.269336 (W 0.0894553) | 38.304 ± 0.299069 (W 0.119255) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-tiny

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x64/b1` | 0.00253 ± 3.21455e-05 (W 0.000639711) | 0.01088 ± 0.000538934 (W 0.000789105) | 0.00571 ± 1.52753e-05 (W 2.78604e-05) | 🔵 colmat 4.30× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-tiny

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00171 ± 9.50438e-05 (W 3.80289e-05) | 0.00324 ± 6.35085e-06 (W 3.84864e-05) | 0.00451 ± 3.05505e-05 (W 1.49064e-05) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off p371-518-f --vendor openblas --checkout /home/shinaoka/work/p371.1-colmat518/extern/colmat-before --upstream /home/shinaoka/work/p371.1-colmat518/extern/upstream-faer --cells target/householder_apply/1024x64/f64/f/4 --cells target/qr/1024x64/f64/f/4 --cells target/lu/1024x64/c64/f/4 --cells target/lu/64x1024/f64/f/4 --cells target/svd_values/512/c64/f/4 --cells target/eigh/64/f64/f/4 --cells gemm-tiny/gemm/64x64x64/f64/f/4 --cells gemm-tiny/gemm/32x32x32/c64/f/4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p371.1-518-before-f-4t-r3-j10082 --job-id 10082 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p371-518-f/20261230T080317Z-p371.1-518-before-f-4t-r3-j10082/`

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
  - 4T: min 2000000 kHz, mean 2956970.79 kHz, median 2969367.0 kHz; max 33 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 145 sample(s))  **WARNING: run0-gemm-tiny-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tiny-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tiny-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (4 sample(s) across 3 cell(s); recorded; run kept).**
</details>

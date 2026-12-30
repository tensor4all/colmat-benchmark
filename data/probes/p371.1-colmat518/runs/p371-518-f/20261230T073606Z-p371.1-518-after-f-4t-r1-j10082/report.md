# `p371-518-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T07:42:10.461786Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.04%, worst 8.94% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 2 of 37 engine cells exceed 5% and carry `!`; median within-process relative SD 0.55%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.104056 ± 0.000988094 (W 0.00176617) | 0.102747 ± 0.00119899 (W 0.00115446) | 0.170995 ± 0.00238629 (W 0.00194542) | · | 🔵 colmat 1.64× faster than `lapack-openblas` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.102237 ± 0.00182239 (W 0.000632092) | 0.102877 ± 0.00136016 (W 0.00154976) | 0.245783 ± 0.00113402 (W 0.00315667) | · | 🔵 colmat 2.40× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.393538 ± 0.00254582 (W 0.00169548) | 0.61129 ± 0.00320996 (W 0.00616677) | 0.888282 ± 0.00130187 (W 0.00322114) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.582842 ± 0.0062401 (W 0.00283248) | 0.832664 ± 0.00995426 (W 0.0168869) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/64x1024/b1` | 0.058649 ± 0.000195679 (W 0.000201788) | 0.088558 ± 0.00405114 (W 0.0118366) | 0.276551 ± 0.00247444 (W 0.00122014) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 4.72× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.072348 ± 0.000377492 (W 0.000225974) | 0.099527 ± 0.002596 (W 0.0105701) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n64/b1` | 0.115656 ± 0.00034641 (W 0.00032682) | 0.31934 ± 0.00038223 (W 0.000966365) | 0.227023 ± 0.000467483 (W 0.00124438) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.122276 ± 0.000366606 (W 0.00186119) | 0.3203 ± 0.000306888 (W 0.0012232) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.270691 ± 0.000363639 (W 0.00169044) | 0.355939 ± 0.0003617 (W 0.00186609) | 0.29534 ± 0.00131955 (W 0.00162134) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31098 ± 0.000995205 (W 0.0015127) | 0.392377 ± 0.00268413 (W 0.00222739) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, target

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n512/b1` | 20.7546 ± 0.159391 (W 0.0784387) | 38.8759 ± 0.209301 (W 0.102651) | 40.135 ± 0.180862 (W 0.0527598) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` |  |
| `svd_values/n512/b1 [api-inclusive]` | 20.7649 ± 0.0915069 (W 0.0855613) | 38.9748 ± 0.290166 (W 0.0793733) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-tiny

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x64/b1` | 0.00251 ± 1e-05 (W 0.00068432) | 0.01087 ± 8.11193e-05 (W 0.000759713) | 0.005759 ± 7.02163e-05 (W 2.04744e-05) | 🔵 colmat 4.33× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-tiny

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00165 ± 1.95021e-05 (W 2.30217e-05) | 0.00327 ± 1.52753e-05 (W 2.58882e-05) | 0.00453 ± 1.1547e-05 (W 2.29608e-05) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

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
- command: `scripts/record_run.py evo2-zen5-16c-smt-off p371-518-f --vendor openblas --checkout /home/shinaoka/work/p371.1-colmat518/extern/colmat-after --upstream /home/shinaoka/work/p371.1-colmat518/extern/upstream-faer --cells target/householder_apply/1024x64/f64/f/4 --cells target/qr/1024x64/f64/f/4 --cells target/lu/1024x64/c64/f/4 --cells target/lu/64x1024/f64/f/4 --cells target/svd_values/512/c64/f/4 --cells target/eigh/64/f64/f/4 --cells gemm-tiny/gemm/64x64x64/f64/f/4 --cells gemm-tiny/gemm/32x32x32/c64/f/4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p371.1-518-after-f-4t-r1-j10082 --job-id 10082 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p371-518-f/20261230T073606Z-p371.1-518-after-f-4t-r1-j10082/`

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
  - 4T: min 2000000 kHz, mean 2953994.352 kHz, median 2966500.0 kHz; max 35 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 143 sample(s))  **WARNING: run1-gemm-tiny-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tiny-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (3 sample(s) across 2 cell(s); recorded; run kept).**
</details>

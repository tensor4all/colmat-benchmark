# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T04:56:46.218294Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.49%, worst 1.37% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 0 of 24 engine cells exceed 5% and carry `!`; median within-process relative SD 0.13%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.14137 ± 0.00957792 (W 0.00751615) | 3.1536 ± 0.0100403 (W 0.00661336) | 3.77699 ± 0.0209248 (W 0.00605845) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 11.31 ± 0.0514992 (W 0.0278994) | 11.3937 ± 0.016915 (W 0.0268453) | 12.4186 ± 0.0307457 (W 0.011214) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.14636 ± 0.00113551 (W 0.00843097) | 3.15175 ± 0.0046628 (W 0.00766917) | 3.77359 ± 0.00663537 (W 0.00600759) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 11.2844 ± 0.0215185 (W 0.0270076) | 11.397 ± 0.0830027 (W 0.021288) | 12.3949 ± 0.0251473 (W 0.0158259) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0488 ± 0.0148961 (W 0.00772166) | 12.0491 ± 0.0305879 (W 0.00598613) | 15.3157 ± 0.0885943 (W 0.0295224) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 40.7317 ± 0.200049 (W 0.0189479) | 40.7097 ± 0.0243612 (W 0.0163022) | 50.1701 ± 0.136516 (W 0.0215243) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.034 ± 0.0175187 (W 0.0118907) | 12.0578 ± 0.00861714 (W 0.0112228) | 15.1768 ± 0.013476 (W 0.0193048) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 40.8009 ± 0.136828 (W 0.0348135) | 40.7764 ± 0.125006 (W 0.0090332) | 50.1304 ± 0.197046 (W 0.0341963) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `8237bb8201f196ad799a0f0598a8930057ef8da7`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `ec1416d50b41316013f26631e8a968b3168640222d4c97c61238dd23517d9e26`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-large --dtypes f64,c64 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-large-openblas-8t --job-id 10963 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20270102T045449Z-p281.6-before-colmat-kernels-large-openblas-8t/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2620691.975 kHz, median 2964089.0 kHz; max 50.625 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 348 sample(s))  **WARNING: run0-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (146 sample(s) across 3 cell(s); recorded; run kept).**
</details>

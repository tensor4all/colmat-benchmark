# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T05:16:37.239248Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.28%, worst 49.36% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 8 of 24 engine cells exceed 5% and carry `!`; median within-process relative SD 1.46%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.33406 ± 0.00387236 (W 0.00730053) | 2.60121 ± 0.0970358 (W 0.181301) | 3.55459 ± 0.061097 (W 0.0292647) | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.70 of the difference) | 🔵 colmat 1.52× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 6.58048 ± 0.0773632 (W 0.118828) | 6.60439 ± 0.0405517 (W 0.183826) | 9.90913 ± 0.301354 (W 0.155241) | · | 🔵 colmat 1.51× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.33234 ± 0.0705611 (W 0.0121674) | 2.78839 ± 0.11127 (W 0.159438) | 3.69951 ± 0.199551 (W 0.0346344) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 6.5889 ± 0.0805172 (W 0.0654744) | 6.663 ± 0.0221027 (W 0.148171) | 10.0231 ± 0.288356 (W 0.0758132) | · | 🔵 colmat 1.52× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.1212 ± 0.0491146 (W 0.0485253) | 7.16543 ± 0.277225 (W 0.0489545) | 8.41149 ± 2.34233 (W 0.012497) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 22.3409 ± 0.220921 (W 0.451711) | 22.6584 ± 0.19655 (W 0.193525) | 22.3479 ± 0.345744 (W 0.626002) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.12053 ± 0.0149656 (W 0.0263656) | 7.12994 ± 0.0386295 (W 0.0593299) | 8.19602 ± 0.0418039 (W 0.088191) | · | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 22.6508 ± 0.121899 (W 0.426484) | 22.6207 ± 0.180368 (W 0.334976) | 21.9718 ± 0.573876 (W 0.830234) | · | · |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `eb5509c3976afe7b48d8090cf6605e40765cc2b8`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `5a3db6dbe780ab263fb86e5957edcb29df63b2726deb8927f035080a068e7c13`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-large --dtypes f64,c64 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-large-aocl-16t --job-id 10967 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20270102T051350Z-p281.6-before-colmat-kernels-large-aocl-16t/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2923183.981 kHz, median 2971436.5 kHz; max 52.75 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 294 sample(s))  **WARNING: run0-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (13 sample(s) across 3 cell(s); recorded; run kept).**
</details>

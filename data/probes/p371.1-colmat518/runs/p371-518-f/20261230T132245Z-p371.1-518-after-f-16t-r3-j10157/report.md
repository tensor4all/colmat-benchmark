# `p371-518-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T13:33:36.429867Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.82%, worst 72.36% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 6 of 37 engine cells exceed 5% and carry `!`; median within-process relative SD 1.04%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.071557 ± 0.00197894 (W 0.000767518) | 0.107037 ± 0.0013249 (W 0.00496195) | 0.183824 ± 0.000652865 (W 0.00390703) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.073098 ± 0.000816823 (W 0.000659128) | 0.109207 ± 0.000655665 (W 0.00401671) | 0.283282 ± 0.00345 (W 0.00283695) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 3.88× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.387988 ± 0.00383789 (W 0.00233718) | 1.23753 ± 0.0247695 (W 0.0138466) | 0.942334 ± 0.0110704 (W 0.0470768) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.6106 ± 0.00302434 (W 0.00226252) | 1.3686 ± 0.0868994 (W 0.0123925) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/64x1024/b1` | 0.045969 ± 0.000343851 (W 0.000590674) | 0.099356 ± 0.00167355 (W 0.00838692) | 0.255702 ± 0.000332315 (W 0.00159532) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 5.56× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.076977 ± 0.000837676 (W 0.000844806) | 0.134225 ± 0.0049905 (W 0.00655277) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n64/b1` | 0.126726 ± 0.000430465 (W 0.000355992) | 0.329719 ± 0.0011533 (W 0.00189058) | 0.235382 ± 0.000460326 (W 0.0017634) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-openblas` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.128425 ± 0.00160008 (W 0.00068747) | 0.330939 ± 0.00203866 (W 0.00147609) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.263432 ± 0.109635 (W 0.00178329) | 0.431916 ± 0.00400649 (W 0.00393583) | 0.389377 ± 0.00338403 (W 0.00742848) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.30312 ± 0.000114544 (W 0.00139754) | 0.515385 ± 0.00300702 (W 0.00385718) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n512/b1` | 21.5943 ± 0.0448349 (W 0.0979317) | 39.0799 ± 0.602463 (W 1.15869) | 44.2606 ± 0.296241 (W 2.02361) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `svd_values/n512/b1 [api-inclusive]` | 21.5822 ± 0.166959 (W 0.540607) | 40.4819 ± 0.232998 (W 1.01647) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-tiny

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x64/b1` | 0.00309 ± 6.02771e-05 (W 6.2946e-05) | 0.00631 ± 0.000355106 (W 0.000613311) | 0.00579 ± 6.1101e-05 (W 2.36685e-05) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-tiny

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00213 ± 7.0946e-05 (W 5.54076e-05) | 0.00327 ± 2.47049e-05 (W 2.76442e-05) | 0.00452 ± 2.88675e-05 (W 2.30217e-05) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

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
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/p371.1-colmat518/harness/scripts/record_run.py evo2-zen5-16c-smt-off p371-518-f --vendor openblas --checkout /home/shinaoka/work/p371.1-colmat518/extern/colmat-after --upstream /home/shinaoka/work/p371.1-colmat518/extern/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/1024x64/c64/f/16 --cells target/lu/64x1024/f64/f/16 --cells target/svd_values/512/c64/f/16 --cells target/eigh/64/f64/f/16 --cells gemm-tiny/gemm/64x64x64/f64/f/16 --cells gemm-tiny/gemm/32x32x32/c64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p371.1-518-after-f-16t-r3-j10157 --job-id 10157 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p371-518-f/20261230T132245Z-p371.1-518-after-f-16t-r3-j10157/`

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
  - 16T: min 2000000 kHz, mean 2924670.224 kHz, median 2970196.5 kHz; max 33.5 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 150 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tiny-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tiny-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tiny-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (15 sample(s) across 6 cell(s); recorded; run kept).**
</details>

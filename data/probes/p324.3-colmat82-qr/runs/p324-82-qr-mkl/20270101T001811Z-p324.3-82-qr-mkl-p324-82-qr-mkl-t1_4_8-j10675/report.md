# `p324-82-qr-mkl` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-01T00:21:40.483582Z`
- colmat (fork, measured) commit: `1e5771e63b0e86a581743ff19c12836ff6454781`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `mkl` 2026.2, linked shared, kernel not reported by the vendor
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
Each process retains 5 chronological calls; 6 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 0.66%, worst 1.88% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 0 of 6 engine cells exceed 5% and carry `!`; median within-process relative SD 0.17%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `4T` (CPU 0-3, allocated, verified in the measured process), `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 4T | lapack-mkl 4T | vs `lapack-mkl` 4T | notes 4T | colmat 8T | lapack-mkl 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/4096x256/b1` | 10.2707 ± 0.00948286 (W 0.00580116) | 18.6735 ± 0.0287349 (W 0.0172923) | 🔵 colmat 1.82× faster than `lapack-mkl` |  | 4.81814 ± 0.0115438 (W 0.00618152) | 6.70414 ± 0.049326 (W 0.0412429) | 🔵 colmat 1.39× faster than `lapack-mkl` |  | 3.92802 ± 0.00899525 (W 0.00731559) | 3.81878 ± 0.0102181 (W 0.0166098) | · |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `69f26d08c64947c4faadda122f41af7881ad0bbc`
- toolkit commit: `6184315c529b7661fc01479972c6ab5035bcf428`
- measured binary SHA-256: `abc74112b906d0c737b9c23783206a2c44bd0f7e7795e2f3347193710e914497`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `~/projects/workers/evo-w12/p324.3-colmat82-qr/harness/scripts/record_run.py evo2-zen5-16c-smt-off p324-82-qr-mkl --vendor mkl --checkout ~/projects/workers/evo-w12/p324.3-colmat82-qr/colmat --upstream ~/projects/workers/evo-w12/p324.3-colmat82-qr/upstream-faer --engines colmat,lapack-mkl --threads 1,4,8 --reps 5 --aa 6 --prime-ms 250 --label p324.3-82-qr-mkl-p324-82-qr-mkl-t1_4_8-j10675 --job-id 10675 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p324-82-qr-mkl/20270101T001811Z-p324.3-82-qr-mkl-p324-82-qr-mkl-t1_4_8-j10675/`

**What was measured**

The `colmat-rs#82 qr_factor MKL arm: 4096x256, f64, F order, 1/4/8T` workload, declared in `benchmarks/suites/p324-82-qr-mkl.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2026.2; kernel not reported by the vendor

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 1T -> `0`, 4T -> `0-3`, 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 7 cell(s) reported); matches the declaration
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 7 cell(s) reported); matches the declaration
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 7 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 1T: min 2959559 kHz, mean 2968960.467 kHz, median 2968081.0 kHz; max 34.5 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 30 sample(s))
  - 4T: min 2957353 kHz, mean 2970175.083 kHz, median 2970851.5 kHz; max 34.5 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 24 sample(s))
  - 8T: min 2956377 kHz, mean 2976247.635 kHz, median 2976442.0 kHz; max 34.5 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 24 sample(s))
</details>

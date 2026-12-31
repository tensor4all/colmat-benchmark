# `p411-518-16t-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T19:04:45.131665Z`
- colmat (fork, measured) commit: `d357ce4c559c5191a20a45b8664731811d0ea179`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 3.01%, worst 52.24% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 13 of 46 engine cells exceed 5% and carry `!`; median within-process relative SD 1.53%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066828 ± 0.00226725 (W 0.000439511) | 0.108527 ± 0.00460779 (W 0.00391268) | 0.182265 ± 0.00173701 (W 0.00313727) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065238 ± 0.00292838 (W 0.00109926) | 0.108077 ± 0.00220421 (W 0.0035315) | 0.289311 ± 0.00195357 (W 0.0018484) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 4.43× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.394368 ± 0.00620038 (W 0.00175846) | 1.24576 ± 0.0321407 (W 0.00534888) | 0.944771 ± 0.00989477 (W 0.00443076) | 🔵 colmat 3.16× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.61351 ± 0.00280563 (W 0.00399992) | 1.52064 ± 0.116451 (W 0.0227753) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.04329 ± 0.0516346 (W 0.00657028) | 9.31991 ± 0.142963 (W 0.153641) | 4.68463 ± 0.356865 (W 0.0159667) | 🔵 colmat 3.06× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1024/b1 [api-inclusive]` | 6.96896 ± 0.0599671 (W 0.0234795) | 10.2769 ± 0.0845775 (W 0.0772364) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 13.2795 ± 0.303653 (W 0.111993) | 31.6095 ± 1.10005 (W 1.41621) | 14.5029 ± 0.10056 (W 0.106574) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 30.8597 ± 0.120842 (W 0.304154) | 52.5361 ± 0.387676 (W 1.95936) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n4096/b1` | 72.7573 ± 0.900753 (W 1.83346) | 126.566 ± 5.6036 (W 1.6336) | 64.7722 ± 2.14951 (W 1.50402) | 🔵 colmat 1.74× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n4096/b1 [api-inclusive]` | 131.541 ± 2.75002 (W 0.516767) | 217.608 ± 5.02756 (W 2.90462) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.744757 ± 0.218226 (W 0.00439458) | 2.66377 ± 0.0468302 (W 0.0599361) | 1.9022 ± 0.00343296 (W 0.0120269) | 🔵 colmat 3.58× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.64494 ± 0.00610392 (W 0.00740399) | 2.87316 ± 0.0217262 (W 0.0786246) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.5555 ± 0.0835737 (W 0.0212568) | 37.1101 ± 0.140303 (W 1.00026) | 2745.23 ± 63.3947 (W 27.9068) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 202.52× faster than `lapack-openblas` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 15.8246 ± 0.0365959 (W 0.157508) | 36.9131 ± 0.114732 (W 1.38607) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 19.8231 ± 0.203595 (W 0.232228) | 68.8644 ± 0.289143 (W 0.777883) | 64.212 ± 0.783375 (W 1.26907) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-openblas` |  |
| `eigh/n1024/b1 [api-inclusive]` | 23.8632 ± 0.149876 (W 0.478736) | 70.9085 ± 1.29018 (W 1.0225) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 53.4102 ± 0.742243 (W 0.804531) | 124.275 ± 6.37355 (W 2.99237) | 152.346 ± 11.479 (W 7.88595) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 53.4432 ± 1.09899 (W 0.564674) | 129.324 ± 18.2487 (W 2.58131) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `1d7d4cc07fd983f59ea1246b919ebb716de8638e`
- toolkit commit: `6184315c529b7661fc01479972c6ab5035bcf428`
- measured binary SHA-256: `ea09bbafb179043b981571ed3a622a0bf120f53ece82f8b44221419e326cc6f5`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/harness/scripts/record_run.py evo2-zen5-16c-smt-off p411-518-16t-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/512/f64/f/16 --cells target/lu/1024/f64/f/16 --cells target/lu/2048/f64/f/16 --cells target/lu/4096/f64/f/16 --cells target/full_piv_lu/1024/f64/f/16 --cells target/eigh/1024/f64/f/16 --cells target/svd_values/1024/f64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p411.1-518-after-p411-518-16t-f-16t-r3-j10634 --job-id 10634 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p411-518-16t-f/20261231T185719Z-p411.1-518-after-p411-518-16t-f-16t-r3-j10634/`

**What was measured**

The `colmat-rs#518 evo2 measurement, F order: guards householder_apply/qr f64 1024x64, lu f64 n=512,1024,2048,4096, family large full_piv_lu/eigh/svd_values f64 n=1024; 16T; before 460d103b vs after d357ce4c` workload, declared in `benchmarks/suites/p411-518-16t-f.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2935806.216 kHz, median 2971516.0 kHz; max 46 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 965 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (42 sample(s) across 3 cell(s); recorded; run kept).**
</details>

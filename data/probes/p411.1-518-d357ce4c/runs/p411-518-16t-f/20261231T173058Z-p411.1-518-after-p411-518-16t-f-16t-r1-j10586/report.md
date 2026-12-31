# `p411-518-16t-f` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T17:38:52.578649Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.90%, worst 36.38% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 11 of 46 engine cells exceed 5% and carry `!`; median within-process relative SD 1.52%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066258 ± 0.000199249 (W 0.00156597) | 0.110396 ± 0.00288776 (W 0.00416316) | 0.180404 ± 0.00188106 (W 0.00307895) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-openblas` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065938 ± 0.000570468 (W 0.00139479) | 0.109547 ± 0.0016824 (W 0.00457655) | 0.288221 ± 0.00805094 (W 0.00322154) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 4.37× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.386887 ± 0.0018177 (W 0.00138816) | 1.23994 ± 0.0269556 (W 0.0145431) | 0.94331 ± 0.0210824 (W 0.00322855) | 🔵 colmat 3.20× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.61426 ± 0.00233626 (W 0.00346216) | 1.54181 ± 0.289809 (W 0.033552) | - | 🔵 colmat 2.51× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.13367 ± 0.0611636 (W 0.0087463) | 9.2959 ± 0.0854111 (W 0.0792825) | 4.64996 ± 0.0198033 (W 0.0213282) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 6.95944 ± 0.0457527 (W 0.0290178) | 10.2021 ± 0.643941 (W 0.199953) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n2048/b1` | 13.3917 ± 0.69726 (W 0.08812) | 31.2309 ± 0.473407 (W 1.37476) | 14.5754 ± 0.097619 (W 0.3324) | 🔵 colmat 2.33× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 30.1242 ± 0.227995 (W 0.579284) | 52.6375 ± 0.605885 (W 1.38297) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n4096/b1` | 73.1479 ± 7.17227 (W 1.55315) | 130.512 ± 10.1738 (W 2.03119) | 64.8824 ± 2.47421 (W 1.75058) | 🔵 colmat 1.78× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n4096/b1 [api-inclusive]` | 131.645 ± 1.10007 (W 1.1308) | 221.405 ± 1.40684 (W 0.630793) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.750807 ± 0.0269476 (W 0.0545017) | 2.70326 ± 0.0646409 (W 0.0597167) | 1.89735 ± 0.0128101 (W 0.0115278) | 🔵 colmat 3.60× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.65207 ± 0.00768945 (W 0.00400638) | 2.88671 ± 0.0760318 (W 0.0854547) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.528 ± 0.057198 (W 0.0152362) | 36.8635 ± 0.198228 (W 1.11307) | 2757.26 ± 93.6063 (W 11.4118) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 203.82× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 15.8019 ± 0.0375513 (W 0.221026) | 36.7699 ± 0.243745 (W 0.977417) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 19.7678 ± 0.117256 (W 0.171944) | 68.8054 ± 0.20015 (W 0.68267) | 64.2232 ± 0.322584 (W 1.80079) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-openblas` |  |
| `eigh/n1024/b1 [api-inclusive]` | 23.7481 ± 0.0783921 (W 1.14389) | 70.6966 ± 0.283493 (W 1.54597) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, target

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 53.5947 ± 0.203748 (W 0.88121) | 119.184 ± 2.49146 (W 2.25318) | 157.904 ± 15.2406 (W 1.42804) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 2.95× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 53.4463 ± 0.624939 (W 1.55152) | 119.246 ± 2.18802 (W 2.09476) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/harness/scripts/record_run.py evo2-zen5-16c-smt-off p411-518-16t-f --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p411.1-518-d357ce4c/upstream-faer --cells target/householder_apply/1024x64/f64/f/16 --cells target/qr/1024x64/f64/f/16 --cells target/lu/512/f64/f/16 --cells target/lu/1024/f64/f/16 --cells target/lu/2048/f64/f/16 --cells target/lu/4096/f64/f/16 --cells target/full_piv_lu/1024/f64/f/16 --cells target/eigh/1024/f64/f/16 --cells target/svd_values/1024/f64/f/16 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p411.1-518-after-p411-518-16t-f-16t-r1-j10586 --job-id 10586 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p411-518-16t-f/20261231T173058Z-p411.1-518-after-p411-518-16t-f-16t-r1-j10586/`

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
  - 16T: min 2000000 kHz, mean 2945824.543 kHz, median 2974201.0 kHz; max 48.125 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 969 sample(s))  **WARNING: run0-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-target-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (32 sample(s) across 3 cell(s); recorded; run kept).**
</details>

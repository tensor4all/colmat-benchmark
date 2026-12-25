<!-- generated from data/results/ohtaka-fat/faer-kernels-ohtaka-fat-c64/20261215T181144Z-p31-fat1-c64-mkl/report.md by scripts/publish_report.py; the report below is the source of truth -->

> Our harness did not pin the vendor workers for these rows. Vendor thread placement: none pinned (MKL `lapack-mkl`, harness `9c6aac8b0cab`); thread counts: `16T, 32T, 64T, 112T` (`omp_set_num_threads`, verified via `mkl_get_max_threads`); vendor dynamic thread adjustment is unchanged (`OMP_DYNAMIC` and `MKL_DYNAMIC` not overridden).

# `faer-kernels-ohtaka-fat-c64` on `ohtaka-fat`

## Summary

- hardware: `Intel Xeon Platinum 8280`, `112` logical CPUs, L3 `39424K`, profile `ohtaka-fat`, host `c18fat6`
- timestamp: `2026-12-15T19:38:22.661070Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `mkl` 2025.2, linked shared, kernel not reported by the vendor
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `ohtaka-fat` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

Verification was narrowed (`verification.grid`): only the shapes n = 2048, 2048x2048x2048 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every verified cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 0.90%, worst 155.41% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 15 of 80 engine cells exceed 5% and carry `!`; median within-process relative SD 1.03%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 62.3817 ± 0.0686919 (W 0.0977033) | 69.2575 ± 29.7957 (W 33.4643) | · | `!` between-start range over 5%; `p` position effect over 5% | 36.2152 ± 0.0122471 (W 0.151507) | 94.2131 ± 17.1208 (W 17.451) | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 26.2986 ± 0.138621 (W 0.115961) | 118.372 ± 130.081 (W 54.7534) | · | `!` between-start range over 5%; `p` position effect over 5% | 20.3823 ± 0.15514 (W 0.163859) | 19.8193 ± 1.37662 (W 1.05088) | · | `!` between-start range over 5% |
| `gemm/8192x8192x8192/b1` | 4678.97 ± 16.9725 (W 78.8802) | 3045.65 ± 3.1628 (W 23.438) | 🔴 colmat 1.54× slower than `lapack-mkl` |  | 2445.66 ± 65.7455 (W 82.4077) | 1698.98 ± 17.8423 (W 70.3781) | 🔴 colmat 1.44× slower than `lapack-mkl` |  | 1786.82 ± 3.72777 (W 31.7814) | 1246.06 ± 49.5543 (W 159.641) | 🔴 colmat 1.43× slower than `lapack-mkl` | `!` between-start range over 5% | 1218.68 ± 58.7994 (W 81.0971) | 1395.54 ± 593.178 (W 571.259) | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 57.8692 ± 0.135795 (W 0.217373) | 49.0941 ± 2.6238 (W 0.564534) | 🔴 colmat 1.18× slower than `lapack-mkl` | `!` between-start range over 5% | 61.0994 ± 0.361559 (W 0.300136) | 40.6793 ± 1.24936 (W 0.378492) | 🔴 colmat 1.50× slower than `lapack-mkl` |  | 58.1413 ± 0.130327 (W 0.472876) | 36.733 ± 0.0986824 (W 0.403615) | 🔴 colmat 1.58× slower than `lapack-mkl` |  | 65.037 ± 0.158338 (W 0.39705) | 27.7365 ± 0.0305675 (W 8.1669) | 🔴 colmat 2.34× slower than `lapack-mkl` |  |
| `lu/n2048/b1 [api-inclusive]` | 97.2439 ± 0.00176282 (W 0.144191) | - | - | `*` one row has no measurement here | 102.025 ± 0.0774091 (W 0.333528) | - | - | `*` one row has no measurement here | 97.3573 ± 0.149872 (W 0.238361) | - | - | `*` one row has no measurement here | 104.41 ± 0.169173 (W 0.357584) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 2104.15 ± 2.68101 (W 21.4315) | 1364.8 ± 16.966 (W 27.7546) | 🔴 colmat 1.54× slower than `lapack-mkl` |  | 2130.93 ± 28.1568 (W 26.6575) | 867.931 ± 18.957 (W 5.94112) | 🔴 colmat 2.46× slower than `lapack-mkl` |  | 2070.81 ± 24.6474 (W 46.9391) | 811.977 ± 6.74371 (W 16.6633) | 🔴 colmat 2.55× slower than `lapack-mkl` |  | 2125.23 ± 0.853191 (W 25.5579) | 565.767 ± 11.8778 (W 25.8063) | 🔴 colmat 3.76× slower than `lapack-mkl` |  |
| `lu/n8192/b1 [api-inclusive]` | 2713.89 ± 2.39081 (W 4.73283) | - | - | `*` one row has no measurement here | 2722.74 ± 13.8039 (W 124.065) | - | - | `*` one row has no measurement here | 2704.96 ± 0.0282263 (W 2.69351) | - | - | `*` one row has no measurement here | 2745.25 ± 24.5278 (W 114.332) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 38.5274 ± 0.122054 (W 0.172303) | 27.6493 ± 1.19172 (W 2.75123) | 🔴 colmat 1.39× slower than `lapack-mkl` | `!` between-start range over 5% | 26.239 ± 0.0100466 (W 0.13062) | 27.3135 ± 6.05764 (W 1.14071) | · | `!` between-start range over 5%; `p` position effect over 5% | 23.1098 ± 0.213108 (W 0.042336) | 8.30827 ± 0.223232 (W 0.149263) | 🔴 colmat 2.78× slower than `lapack-mkl` |  | 25.3076 ± 0.377377 (W 1.02869) | 8.01507 ± 0.0740122 (W 0.220653) | 🔴 colmat 3.16× slower than `lapack-mkl` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 54.5933 ± 0.0623131 (W 0.134548) | - | - | `*` one row has no measurement here | 46.8613 ± 0.187704 (W 0.0650328) | - | - | `*` one row has no measurement here | 41.7625 ± 0.115886 (W 0.0750326) | - | - | `*` one row has no measurement here | 46.8872 ± 0.127004 (W 0.111504) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 1747.26 ± 4.27938 (W 12.5033) | 742.984 ± 1.22971 (W 5.91757) | 🔴 colmat 2.35× slower than `lapack-mkl` |  | 1020.3 ± 31.4589 (W 17.3456) | 513.583 ± 23.707 (W 9.57143) | 🔴 colmat 1.99× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 902.211 ± 8.79977 (W 1.82187) | 471.247 ± 23.8423 (W 8.65063) | 🔴 colmat 1.91× slower than `lapack-mkl` | `!` between-start range over 5% | 1018.02 ± 27.2267 (W 19.2385) | 385.704 ± 93.7359 (W 11.0335) | 🔴 colmat 2.64× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 1920.12 ± 3.27236 (W 2.14175) | - | - | `*` one row has no measurement here | 1333.31 ± 8.99859 (W 6.82399) | - | - | `*` one row has no measurement here | 1185.93 ± 4.33252 (W 0.822316) | - | - | `*` one row has no measurement here | 1275.76 ± 29.6811 (W 1.68466) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `16T` (CPU 0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18, declared, verified in the measured process), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38, declared, verified in the measured process), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82, declared, verified in the measured process), `112T` (CPU 0-111, declared, verified in the measured process)

| case | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 72.9802 ± 0.0134732 (W 0.0636234) | 96.1212 ± 0.00265519 (W 1.15275) | 🔵 colmat 1.32× faster than `lapack-mkl` |  | 81.2741 ± 0.0511747 (W 0.242019) | 77.5561 ± 4.43391 (W 73.9586) | · | `!` between-start range over 5% | 85.7524 ± 0.0826976 (W 0.198364) | 85.0106 ± 0.859584 (W 2.63036) | · |  | 110.094 ± 0.603512 (W 0.505523) | 83.8071 ± 0.243605 (W 4.47481) | 🔴 colmat 1.31× slower than `lapack-mkl` |  |
| `qr_factor/n8192/b1` | 3554.65 ± 83.9523 (W 12.0026) | 2864.37 ± 1.48897 (W 11.5113) | 🔴 colmat 1.24× slower than `lapack-mkl` |  | 2165.43 ± 34.5071 (W 110.572) | 1825.39 ± 16.2613 (W 37.0815) | 🔴 colmat 1.19× slower than `lapack-mkl` |  | 2047.62 ± 2.3718 (W 315.757) | 1389.65 ± 7.2379 (W 41.2974) | 🔴 colmat 1.47× slower than `lapack-mkl` |  | 2202.35 ± 35.2174 (W 393.166) | 1530.67 ± 278.68 (W 168.778) | 🔴 colmat 1.44× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `9c6aac8b0cab73b228510d4d7badf8891a34298c`
- toolkit commit: `750bc005739061161983de3b7e34116793398b7c`
- measured binary SHA-256: `971c6ff553cc0a2d36b7b1ec691f809297825c4f973570ca7505b2cf66810029`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-fat faer-kernels-ohtaka-fat-c64 --vendor mkl --checkout /home/k0156/k015600/work/p3.1-5job/fat-1/extern/colmat --upstream /home/k0156/k015600/work/p3.1-5job/fat-1/extern/upstream-faer --label p31-fat1-c64-mkl --reps 5 --aa 2 --prime-ms 250`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-fat`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-fat/faer-kernels-ohtaka-fat-c64/20261215T181144Z-p31-fat1-c64-mkl/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-fat-c64.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2025.2; kernel not reported by the vendor

**Hardware**

- CPU: `Intel Xeon Platinum 8280`
- logical CPUs: `112`
- L3: `39424K`
- L3 domains: `39424 KiB per socket: 4 domains of 28 CPUs, one per NUMA node, node k = CPUs = k mod 4`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18fat6`
- CPU sets: 16T -> `0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,18`, 32T -> `0,4,8,12,16,20,24,28,32,36,40,1,5,9,13,17,21,25,29,33,37,41,2,6,10,14,18,22,26,30,34,38`, 64T -> `0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,70,74,78,82`, 112T -> `0-111`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **declared**, process allowed `0-2,4-6,8-10,12-14,16-18,20` (16 CPUs, per NUMA node 6/5/5/0, 6 cell(s) reported); matches the declaration
  - 32T: **declared**, process allowed `0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-41` (32 CPUs, per NUMA node 11/11/10/0, 6 cell(s) reported); matches the declaration
  - 64T: **declared**, process allowed `0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44-46,48-50,52-54,56-58,60-62,64-66,68-70,72-74,76-78,80-82,84` (64 CPUs, per NUMA node 22/21/21/0, 6 cell(s) reported); matches the declaration
  - 112T: **declared**, process allowed `0-111` (112 CPUs, per NUMA node 28/28/28/28, 6 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(b) declared set** - the wrapper pinned each row to the profile's list; the site did not allocate it, and the set is a claim this harness enforced and read back.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 999158 kHz, mean 3187137.745 kHz, median 3699998.0 kHz; max 83 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (4 cell(s), 1554 sample(s))
  - 32T: min 999012 kHz, mean 2918969.227 kHz, median 3420584.0 kHz; max 83 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (4 cell(s), 890 sample(s))
  - 64T: min 998942 kHz, mean 2475289.953 kHz, median 2854941.0 kHz; max 85 °C; observer `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; no frequency floor declared (4 cell(s), 553 sample(s))
  - 112T: min 998862 kHz, mean 2268923.409 kHz, median 2773384.0 kHz; max 82 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); no frequency floor declared (4 cell(s), 361 sample(s))
</details>

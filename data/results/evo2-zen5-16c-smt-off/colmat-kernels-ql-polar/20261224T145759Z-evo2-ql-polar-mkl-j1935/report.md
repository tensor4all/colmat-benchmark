# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T15:08:31.853842Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Each process retains 5 chronological calls; 3 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.87%, worst 723.75% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 107 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.55%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.258542 ± 0.000922515 (W 0.00471391) | 1.08123 ± 0.0024433 (W 0.0101876) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.278511 ± 0.00225035 (W 0.00161625) | 0.96236 ± 0.0132444 (W 0.00973436) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.652719 ± 0.00616224 (W 0.00452721) | 3.85458 ± 0.0398596 (W 0.0322716) | - | 🔵 colmat 5.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.06154 ± 0.0014083 (W 0.00416197) | 3.31512 ± 0.0965857 (W 0.169967) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.3248 ± 0.0169073 (W 0.0107502) | 18.9285 ± 0.439518 (W 2.5956) | - | 🔵 colmat 8.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.74684 ± 10.795 (W 0.018528) | 14.0142 ± 2.08633 (W 20.6556) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.069248 ± 0.000433474 (W 0.000610344) | 0.326269 ± 0.00373086 (W 0.00389938) | - | 🔵 colmat 4.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.058798 ± 0.000262869 (W 0.00037272) | 0.291991 ± 0.021929 (W 0.00466355) | - | 🔵 colmat 4.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.28138 ± 0.00492049 (W 0.0113933) | 17.0599 ± 1.01474 (W 4.99301) | - | 🔵 colmat 7.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 3.18336 ± 0.0209648 (W 0.0122033) | 9.99714 ± 1.13407 (W 8.54204) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.62983 ± 0.012045 (W 0.00904123) | 3.10856 ± 0.0123172 (W 0.0726532) | - | 🔵 colmat 4.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.742077 ± 0.0029966 (W 0.00429882) | 1.35282 ± 0.0261684 (W 0.0144856) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.380028 ± 0.00490739 (W 0.0100032) | 1.89478 ± 0.0252854 (W 0.0202398) | - | 🔵 colmat 4.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.517393 ± 0.00722834 (W 0.00509345) | 1.34697 ± 0.0494602 (W 0.0197358) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 1.27345 ± 0.00111683 (W 0.00725668) | 8.07847 ± 0.486249 (W 3.06956) | - | 🔵 colmat 6.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 1.86766 ± 0.00982024 (W 0.00996822) | 4.3591 ± 0.0487219 (W 0.0914804) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.253322 ± 0.002453 (W 0.00230722) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.695448 ± 0.000227156 (W 0.00240471) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 2.33247 ± 0.0111474 (W 0.00577511) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.066858 ± 0.00128679 (W 0.00135532) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.43847 ± 0.0217766 (W 0.0108397) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.718227 ± 0.0127345 (W 0.0145625) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.436657 ± 0.00348936 (W 0.00456964) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.35399 ± 0.00593262 (W 0.00708367) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.177304 ± 0.00326253 (W 0.00157323) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.585882 ± 0.0155167 (W 0.00139701) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 1.8521 ± 0.0114302 (W 0.00540814) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.036649 ± 0.000645058 (W 9.1815e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.738677 ± 0.00417177 (W 0.00364749) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.124766 ± 0.00266635 (W 0.000900302) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.226723 ± 0.00459874 (W 0.0020464) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.624321 ± 0.00178782 (W 0.00234132) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.251902 ± 0.00355501 (W 0.000676262) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 0.63434 ± 0.00471636 (W 0.00138913) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 2.10089 ± 0.00370207 (W 0.00408012) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.084227 ± 0.000226584 (W 0.0010374) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.807594 ± 0.00812537 (W 0.00216025) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.128886 ± 0.00225859 (W 0.00124154) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.238803 ± 0.00199504 (W 0.00196104) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.663369 ± 0.00308365 (W 0.00340873) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.32988 ± 0.00402418 (W 0.00226276) | 8.75127 ± 0.11507 (W 0.0737349) | - | 🔵 colmat 26.53× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.39024 ± 0.234469 (W 0.00942536) | 66.6455 ± 0.244627 (W 0.208094) | - | 🔵 colmat 47.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n512/b1` | 4.5424 ± 2.80325 (W 0.0201839) | 664.965 ± 327.561 (W 41.3887) | - | 🔵 colmat 146.39× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.060998 ± 0.000418848 (W 0.00130602) | 1.14591 ± 0.0025496 (W 0.00187224) | - | 🔵 colmat 18.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.99795 ± 0.0129163 (W 0.0118764) | 435.642 ± 35.4522 (W 50.1013) | - | 🔵 colmat 145.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/1024x64/b1` | 0.64962 ± 0.00398662 (W 0.00312969) | 25.1699 ± 0.0341527 (W 0.0505372) | - | 🔵 colmat 38.75× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.672769 ± 0.00830878 (W 0.00416481) | 20.9873 ± 0.0139634 (W 0.0530466) | - | 🔵 colmat 31.20× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 2.12501 ± 0.0322905 (W 0.01104) | 172.516 ± 0.884459 (W 1.72452) | - | 🔵 colmat 81.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.48152 ± 0.359068 (W 0.196955) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n128/b1 [cond=well]` | 1.91071 ± 0.497815 (W 0.0965174) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=ill]` | 5.2957 ± 3.48606 (W 0.00810868) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 7.12021 ± 1.66504 (W 0.0124308) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=ill]` | 23.145 ± 0.820734 (W 0.0887946) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 29.0739 ± 1.21325 (W 0.495243) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.31624 ± 0.0153931 (W 0.0159302) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=well]` | 0.441466 ± 0.0056779 (W 0.00210837) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 8.55775 ± 0.383738 (W 0.011163) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 10.0861 ± 0.0180392 (W 0.0219865) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.937231 ± 0.00440061 (W 0.00329717) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.08181 ± 0.00447258 (W 0.00419111) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.93689 ± 0.00349255 (W 0.00633698) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.37826 ± 0.00476469 (W 0.00498533) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 6.84711 ± 0.00623342 (W 0.0147984) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 8.76871 ± 0.0663341 (W 0.0151746) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.13779 ± 0.0902417 (W 0.00844858) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n128/b1 [cond=well]` | 2.19722 ± 0.0147867 (W 0.0124449) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 7.97464 ± 0.0837537 (W 0.0964541) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 8.07407 ± 0.0297999 (W 0.022516) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 38.1153 ± 0.319112 (W 0.712478) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 38.4378 ± 0.296985 (W 0.0781571) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.492355 ± 0.00408264 (W 0.00284912) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.498045 ± 0.00610305 (W 0.00157266) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 11.2393 ± 0.606889 (W 0.0181846) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 11.4054 ± 0.673647 (W 0.0287748) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.09234 ± 0.013195 (W 0.0111261) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.11137 ± 0.0144861 (W 0.00557927) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.58305 ± 0.00807528 (W 0.0122101) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.638 ± 0.00533759 (W 0.0105285) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 9.64868 ± 0.235198 (W 0.012882) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 9.85175 ± 0.246849 (W 0.0343295) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.192614 ± 0.00172541 (W 0.00105359) | 0.859843 ± 0.0044058 (W 0.00809002) | 0.220063 ± 0.00669523 (W 0.00484138) | 🔵 colmat 4.46× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.279611 ± 0.000257385 (W 0.00229233) | 0.96723 ± 0.0110559 (W 0.00754819) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.611531 ± 0.00317245 (W 0.00414505) | 2.60033 ± 0.0437218 (W 0.0613648) | 0.704498 ± 0.00633383 (W 0.0150693) | 🔵 colmat 4.25× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.01778 ± 0.00279087 (W 0.00586529) | 3.06528 ± 0.567571 (W 1.60033) | - | 🔵 colmat 3.01× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.94334 ± 0.00669806 (W 0.00312716) | 8.71462 ± 0.322327 (W 0.353849) | 2.92256 ± 0.0331259 (W 0.0108915) | 🔵 colmat 4.48× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 3.48645 ± 0.0150495 (W 0.00873922) | 12.0269 ± 3.1512 (W 5.62516) | - | 🔵 colmat 3.45× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.050949 ± 0.000211266 (W 0.000467466) | 0.284121 ± 0.00494197 (W 0.0027892) | 0.063008 ± 0.000217945 (W 0.000462093) | 🔵 colmat 5.58× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.057328 ± 0.00116693 (W 0.000910021) | 0.296911 ± 0.00180602 (W 0.00558366) | - | 🔵 colmat 5.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 1.95989 ± 0.0347467 (W 0.00771781) | 6.73294 ± 0.125279 (W 0.128501) | 2.55653 ± 0.112674 (W 0.0230905) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 2.97119 ± 0.0148574 (W 0.00780368) | 7.3169 ± 0.0464787 (W 0.406593) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.457255 ± 0.0040581 (W 0.00276936) | 1.27812 ± 0.0099685 (W 0.00966534) | 0.596801 ± 0.0218468 (W 0.00674266) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.692728 ± 0.00354324 (W 0.00463789) | 1.36594 ± 0.0142532 (W 0.0131413) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.332 ± 0.000420634 (W 0.00257028) | 1.24792 ± 0.00762282 (W 0.0140282) | 0.31869 ± 0.00544214 (W 0.0022496) | 🔵 colmat 3.76× faster than `faer` | · |  |
| `qr/256x128/b1 [api-inclusive]` | 0.507215 ± 0.00134537 (W 0.0039852) | 1.32957 ± 0.0118532 (W 0.00776488) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 1.1408 ± 0.0273287 (W 0.00254298) | 7.22788 ± 3.69107 (W 8.04474) | 1.25272 ± 0.0218948 (W 0.00895773) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.10× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/512x256/b1 [api-inclusive]` | 1.75792 ± 0.0105188 (W 0.00433521) | 4.44587 ± 0.202084 (W 0.0882566) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.254962 ± 0.00114503 (W 0.00203655) | - | 0.737347 ± 0.0226245 (W 0.00556328) | - | 🔵 colmat 2.89× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n256/b1` | 0.632011 ± 0.00225309 (W 0.00295215) | - | 2.63656 ± 0.00906019 (W 0.0107966) | - | 🔵 colmat 4.17× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n512/b1` | 2.11911 ± 0.0075885 (W 0.00347883) | - | 12.6067 ± 0.281121 (W 0.466219) | - | 🔵 colmat 5.95× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.084047 ± 0.00154182 (W 0.00127167) | - | 0.258622 ± 0.00515938 (W 0.00358282) | - | 🔵 colmat 3.08× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.46335 ± 0.0134047 (W 0.00317985) | - | 6.22764 ± 0.237881 (W 0.0142612) | - | 🔵 colmat 2.53× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/1024x64/b1` | 0.65283 ± 0.00396473 (W 0.0034044) | - | 1.05897 ± 0.0026704 (W 0.00568731) | - | 🔵 colmat 1.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.376878 ± 0.00246017 (W 0.00173745) | - | 1.07697 ± 0.0236293 (W 0.00838041) | - | 🔵 colmat 2.86× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.30983 ± 0.00469673 (W 0.00194692) | - | 4.28629 ± 0.0462823 (W 0.0150055) | - | 🔵 colmat 3.27× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.364709 ± 0.00339534 (W 0.00238168) | - | 0.987409 ± 0.102304 (W 0.00650639) | - | 🔵 colmat 2.71× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n256/b1` | 0.752597 ± 0.016058 (W 0.0046185) | - | 3.1235 ± 0.0545217 (W 0.0160858) | - | 🔵 colmat 4.15× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n512/b1` | 2.61099 ± 0.0882861 (W 0.0101265) | - | 10.8203 ± 0.303519 (W 0.0431791) | - | 🔵 colmat 4.14× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n64/b1` | 0.115297 ± 0.000812139 (W 0.00130599) | - | 0.274012 ± 0.000252864 (W 0.00595066) | - | 🔵 colmat 2.38× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.896462 ± 0.0231137 (W 0.00393249) | - | 4.46937 ± 0.0621904 (W 0.114607) | - | 🔵 colmat 4.99× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.133676 ± 0.000708454 (W 0.00158764) | - | 0.504254 ± 0.00966379 (W 0.00431779) | - | 🔵 colmat 3.77× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.261872 ± 0.00269854 (W 0.00279752) | - | 1.20616 ± 0.110866 (W 0.012461) | - | 🔵 colmat 4.61× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/512x256/b1` | 0.784666 ± 0.00893201 (W 0.00469781) | - | 3.80889 ± 0.44156 (W 0.0163999) | - | 🔵 colmat 4.85× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.366849 ± 0.00365916 (W 0.0013145) | - | 0.724807 ± 0.0110419 (W 0.00683284) | - | 🔵 colmat 1.98× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.790595 ± 0.00363856 (W 0.00283046) | - | 2.54287 ± 1.09666 (W 0.041175) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n512/b1` | 2.74524 ± 0.00966865 (W 0.014111) | - | 14.6411 ± 0.189424 (W 0.111723) | - | 🔵 colmat 5.33× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.117046 ± 0.00116072 (W 0.00142493) | - | 0.259902 ± 0.00203505 (W 0.00418858) | - | 🔵 colmat 2.22× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.05691 ± 0.0034 (W 0.00662827) | - | 4.23864 ± 0.0762865 (W 0.027174) | - | 🔵 colmat 4.01× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.151265 ± 0.00178763 (W 0.00103005) | - | 0.567513 ± 0.0120382 (W 0.00375733) | - | 🔵 colmat 3.75× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.277922 ± 0.000415079 (W 0.0014875) | - | 0.893052 ± 0.0092526 (W 0.0147373) | - | 🔵 colmat 3.21× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.842614 ± 0.00475501 (W 0.00855022) | - | 3.58214 ± 0.0671013 (W 0.0755695) | - | 🔵 colmat 4.25× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.30979 ± 0.0051819 (W 0.00226859) | 0.30707 ± 0.0019455 (W 0.0019904) | 0.32054 ± 0.000500033 (W 0.00104013) | · | · |  |
| `qp3/n256/b1` | 1.32613 ± 0.0147892 (W 0.00504828) | 1.62565 ± 0.0205271 (W 0.0346639) | 1.78836 ± 0.172498 (W 0.00776513) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5% |
| `qp3/n512/b1` | 4.30444 ± 0.0422299 (W 0.0119251) | 5.33084 ± 0.0233031 (W 0.0130357) | 13.3321 ± 0.467622 (W 0.12544) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qp3/n64/b1` | 0.042439 ± 0.000158336 (W 0.000111684) | 0.073807 ± 0.000745525 (W 0.00178713) | 0.053809 ± 0.000226937 (W 0.000229472) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.68891 ± 0.04956 (W 0.00946945) | 3.49326 ± 0.0242278 (W 0.0946918) | 7.51631 ± 0.0619736 (W 0.0108824) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` |  |
| `qp3/1024x64/b1` | 0.566042 ± 0.00276215 (W 0.00382199) | 0.66321 ± 0.00492739 (W 0.00492651) | 0.612871 ± 0.00298224 (W 0.00157418) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` |  |
| `qp3/256x128/b1` | 0.644589 ± 0.00128553 (W 0.00560929) | 0.577072 ± 0.00315225 (W 0.00350675) | 0.575722 ± 0.00261748 (W 0.00378683) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` |  |
| `qp3/512x256/b1` | 1.9218 ± 0.040342 (W 0.0101339) | 2.45473 ± 0.00770308 (W 0.0138493) | 3.80159 ± 0.0260526 (W 0.00710037) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.49475 ± 0.0407564 (W 0.00745918) | - | 1.77287 ± 3.66862 (W 0.00844845) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n128/b1 [cond=well]` | 1.90354 ± 0.183113 (W 0.00599159) | - | 2.25856 ± 2.1771 (W 0.328419) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=ill]` | 5.29845 ± 22.1339 (W 0.0155171) | - | 8.27012 ± 4.90765 (W 0.0315698) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 7.17335 ± 13.3666 (W 0.0297195) | - | 9.92659 ± 3.41209 (W 0.0244726) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=ill]` | 19.8443 ± 0.172226 (W 0.0612039) | - | 39.9104 ± 0.176579 (W 0.0967602) | - | 🔵 colmat 2.01× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 26.1463 ± 0.00644216 (W 0.0153529) | - | 46.8835 ± 0.35766 (W 0.979126) | - | 🔵 colmat 1.79× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.311431 ± 0.0141074 (W 0.00188464) | - | 0.486755 ± 0.167285 (W 0.00339018) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=well]` | 0.435107 ± 0.00447524 (W 0.00331572) | - | 0.613561 ± 0.0177977 (W 0.00310159) | - | 🔵 colmat 1.41× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 8.09163 ± 0.0385528 (W 0.0136711) | - | 13.8406 ± 0.132002 (W 0.0294489) | - | 🔵 colmat 1.71× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 9.71732 ± 0.0287295 (W 0.0201079) | - | 15.3585 ± 0.355811 (W 0.0388994) | - | 🔵 colmat 1.58× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.904092 ± 0.00273575 (W 0.00318536) | - | 1.59146 ± 0.0271397 (W 0.00448388) | - | 🔵 colmat 1.76× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.04058 ± 0.00144977 (W 0.00331815) | - | 1.74534 ± 0.0271683 (W 0.00718753) | - | 🔵 colmat 1.68× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.9163 ± 0.00254134 (W 0.00724246) | - | 2.558 ± 0.0275722 (W 0.0422173) | - | 🔵 colmat 1.33× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.3591 ± 0.000583466 (W 0.00505664) | - | 3.00499 ± 0.0163635 (W 0.00633733) | - | 🔵 colmat 1.27× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 6.62316 ± 0.0260886 (W 0.01389) | - | 11.8808 ± 0.243138 (W 0.0444994) | - | 🔵 colmat 1.79× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 8.54815 ± 0.0085576 (W 0.0143692) | - | 13.3185 ± 0.177321 (W 0.0131041) | - | 🔵 colmat 1.56× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.15094 ± 0.0303753 (W 0.00485697) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.20737 ± 0.0223081 (W 0.00628213) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 7.73088 ± 0.157416 (W 0.0249188) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 7.87121 ± 0.0539433 (W 0.0223039) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 40.9102 ± 0.0982132 (W 0.253194) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 41.5663 ± 0.114337 (W 0.134053) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.490414 ± 0.00413282 (W 0.00306447) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.496684 ± 0.00230323 (W 0.00287513) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 12.465 ± 1.00411 (W 0.0274927) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 11.6126 ± 0.249869 (W 0.135844) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.05564 ± 0.00410771 (W 0.00284622) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.06416 ± 0.00460961 (W 0.0031254) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.58448 ± 0.0105717 (W 0.0174439) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.63629 ± 0.000660196 (W 0.0119401) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 11.3484 ± 0.622388 (W 0.0165699) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 10.3462 ± 0.0686438 (W 0.0220602) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.498564 ± 0.00367525 (W 0.00275417) | 1.40921 ± 0.0229157 (W 0.0119268) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.61986 ± 0.00219662 (W 0.0891847) | 1.33615 ± 0.0169316 (W 0.0103444) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.33509 ± 0.00408418 (W 0.00339289) | 5.42049 ± 0.0867979 (W 0.0727535) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.06039 ± 0.0129125 (W 0.00764539) | 4.69021 ± 4.73353 (W 0.502474) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.56099 ± 0.0394224 (W 0.00588051) | 22.057 ± 5.97804 (W 0.2987) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.27996 ± 0.110042 (W 0.0277453) | 18.6157 ± 4.74853 (W 6.25366) | - | 🔵 colmat 2.56× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.116906 ± 0.000777196 (W 0.00106092) | 0.424096 ± 0.00567264 (W 0.00932039) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.137806 ± 0.00143048 (W 0.00155908) | 0.392407 ± 0.00293298 (W 0.00718085) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.47238 ± 0.00245255 (W 0.0134431) | 25.347 ± 0.277628 (W 0.456553) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 6.27937 ± 0.0247852 (W 0.00760503) | 15.3564 ± 3.83396 (W 5.75685) | - | 🔵 colmat 2.45× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.98229 ± 0.00597683 (W 0.00648142) | 3.44872 ± 0.0113985 (W 0.0792586) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.36313 ± 0.00100849 (W 0.00804627) | 1.94451 ± 0.125358 (W 0.037904) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.723847 ± 0.000590289 (W 0.00488545) | 2.38858 ± 0.015369 (W 0.0149227) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.990091 ± 0.00318351 (W 0.00632526) | 1.77441 ± 0.0583975 (W 0.0192634) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 2.46555 ± 0.0363751 (W 0.00732562) | 12.5824 ± 3.02824 (W 0.34264) | - | 🔵 colmat 5.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 3.51664 ± 0.00136473 (W 0.00843308) | 7.48053 ± 0.678732 (W 4.0534) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.492785 ± 0.00253208 (W 0.00301442) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.3016 ± 0.0111787 (W 0.00323908) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 4.3768 ± 0.0767742 (W 0.00925602) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.122826 ± 0.00187027 (W 0.00197828) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.30589 ± 0.0158258 (W 0.00815745) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.06147 ± 0.00771713 (W 0.00204213) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.731757 ± 0.00389061 (W 0.00228504) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.39419 ± 0.00570718 (W 0.00749434) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.399838 ± 0.0013709 (W 0.00465827) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.13529 ± 0.0103482 (W 0.0038786) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 3.69603 ± 0.0102735 (W 0.0564018) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.099517 ± 0.00104588 (W 9.95992e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.53091 ± 0.00822434 (W 0.00278404) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.294721 ± 0.00861592 (W 0.00118914) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/256x128/b1` | 0.431487 ± 0.00390174 (W 0.0033682) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.25597 ± 0.00340014 (W 0.00382345) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.428507 ± 0.0137019 (W 0.00315709) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n256/b1` | 1.23896 ± 0.00390774 (W 0.00352872) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 4.07719 ± 0.00501027 (W 0.00813327) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.142755 ± 0.00161026 (W 0.00100152) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.62938 ± 0.0134759 (W 0.00454783) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.272952 ± 0.00317047 (W 0.00284606) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.459816 ± 0.000688791 (W 0.00313334) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.36164 ± 0.00475114 (W 0.00259509) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.588802 ± 0.0119489 (W 0.0121419) | 11.9456 ± 13.8383 (W 10.7923) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n256/b1` | 2.00867 ± 0.0285707 (W 0.00451656) | 75.9391 ± 0.80525 (W 0.174098) | - | 🔵 colmat 37.81× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 6.81702 ± 0.0258797 (W 0.0167187) | 709.396 ± 57.3696 (W 101.324) | - | 🔵 colmat 104.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.126576 ± 0.00139256 (W 0.00045938) | 1.23783 ± 0.0025837 (W 0.00213975) | - | 🔵 colmat 9.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 4.56792 ± 0.0460718 (W 0.00903071) | 500.608 ± 34.5432 (W 65.9986) | - | 🔵 colmat 109.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/1024x64/b1` | 0.906492 ± 0.00364692 (W 0.00346892) | 27.8681 ± 0.738761 (W 1.41143) | - | 🔵 colmat 30.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/256x128/b1` | 1.00061 ± 0.0073355 (W 0.00980113) | 22.478 ± 0.059695 (W 0.112764) | - | 🔵 colmat 22.46× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 3.10057 ± 0.0384273 (W 0.0434396) | 211.73 ± 25.7129 (W 10.5128) | - | 🔵 colmat 68.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.11746 ± 0.00826315 (W 0.00722185) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 2.69642 ± 0.00442181 (W 0.00805332) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 8.03417 ± 0.240599 (W 0.013508) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 10.049 ± 0.125202 (W 0.0241552) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 33.0453 ± 0.727097 (W 0.208766) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 38.9922 ± 0.480956 (W 0.0887102) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.496725 ± 0.0021129 (W 0.00247157) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.615111 ± 0.00141539 (W 0.00197273) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.4785 ± 0.742976 (W 0.0419264) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 16.7478 ± 0.445653 (W 0.0536117) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.57236 ± 0.00325173 (W 0.00604299) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.71636 ± 0.015327 (W 0.00632356) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 3.07855 ± 0.0250222 (W 0.00935642) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 3.51921 ± 0.0179141 (W 0.0130737) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.176 ± 0.039445 (W 0.0268281) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 13.2695 ± 0.0691345 (W 0.0299819) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.80878 ± 0.0113494 (W 0.017046) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.87682 ± 0.00615645 (W 0.0136644) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.3415 ± 0.0709073 (W 0.0305676) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.6632 ± 0.0389983 (W 0.065412) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 63.1647 ± 0.609345 (W 0.206108) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 64.2839 ± 0.781288 (W 0.793674) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.18957 ± 0.00850234 (W 0.00572339) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.21682 ± 0.00681882 (W 0.00367079) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 20.9082 ± 2.63686 (W 0.114423) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 21.2136 ± 1.09828 (W 0.062288) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.30584 ± 0.0160096 (W 0.00388347) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.31784 ± 0.0262521 (W 0.00730294) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 4.53349 ± 0.0178871 (W 0.0162277) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 4.60793 ± 0.00965365 (W 0.065054) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 17.5956 ± 0.0807212 (W 0.049204) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 17.9493 ± 0.159524 (W 0.0509267) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.419097 ± 0.00292037 (W 0.00193998) | 1.10967 ± 0.00274452 (W 0.0113) | 0.478315 ± 0.0288161 (W 0.00699293) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.618311 ± 0.00305601 (W 0.00277279) | 1.31685 ± 0.0045162 (W 0.013606) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.20524 ± 0.00222522 (W 0.00429102) | 3.55982 ± 0.0457037 (W 0.0971109) | 1.58789 ± 0.0374346 (W 0.00757431) | 🔵 colmat 2.95× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.00857 ± 0.346844 (W 0.0138643) | 4.58293 ± 0.586925 (W 2.45991) | - | 🔵 colmat 2.28× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 3.98443 ± 0.130366 (W 0.00813041) | 14.1229 ± 1.08882 (W 6.92497) | 7.94338 ± 0.202229 (W 0.121899) | 🔵 colmat 3.54× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 1.99× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n512/b1 [api-inclusive]` | 6.99932 ± 0.0695618 (W 0.0246289) | 23.9916 ± 39.7371 (W 14.4693) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.102246 ± 0.000727173 (W 0.000837292) | 0.348219 ± 0.00690906 (W 0.00511656) | 0.166274 ± 0.00225356 (W 0.00183652) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.141435 ± 0.000246395 (W 0.00199526) | 0.387018 ± 0.00599618 (W 0.0091734) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 3.78913 ± 0.0143419 (W 0.00760525) | 10.5867 ± 0.125514 (W 0.40331) | 7.55525 ± 0.0777372 (W 0.104372) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 5.9965 ± 0.189965 (W 0.749303) | 12.941 ± 1.19277 (W 1.49701) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.801675 ± 0.00437991 (W 0.00267143) | 1.7598 ± 0.0430049 (W 0.020023) | 1.23656 ± 0.0188398 (W 0.00843577) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.31675 ± 0.00200305 (W 0.0037321) | 1.95203 ± 0.0131659 (W 0.024362) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.642442 ± 0.00178526 (W 0.00244245) | 1.59866 ± 0.0608925 (W 0.0121285) | 0.901084 ± 0.0173235 (W 0.00832283) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/256x128/b1 [api-inclusive]` | 0.9703 ± 0.00359136 (W 0.00809131) | 1.76926 ± 0.024977 (W 0.00937456) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.10975 ± 0.0163382 (W 0.00481714) | 5.81328 ± 5.60717 (W 0.456374) | 3.6387 ± 0.0391992 (W 0.0339808) | · | 🔵 colmat 1.72× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/512x256/b1 [api-inclusive]` | 3.37553 ± 0.01736 (W 0.0123444) | 6.64918 ± 0.731132 (W 0.0663665) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.427807 ± 0.00298262 (W 0.00156245) | - | 0.861263 ± 0.00409874 (W 0.00418493) | - | 🔵 colmat 2.01× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.23842 ± 0.00253843 (W 0.00531991) | - | 3.98774 ± 1.1669 (W 0.0170382) | - | 🔵 colmat 3.22× faster than `lapack-mkl` (marginal: spread 0.74 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n512/b1` | 4.07458 ± 0.0122392 (W 0.00590575) | - | 18.5705 ± 0.415117 (W 0.144035) | - | 🔵 colmat 4.56× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.143386 ± 0.0010101 (W 0.000882358) | - | 0.240093 ± 0.00269909 (W 0.00302356) | - | 🔵 colmat 1.67× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.27898 ± 0.0603962 (W 0.302033) | - | 12.3047 ± 0.867273 (W 0.0209517) | - | 🔵 colmat 2.88× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/1024x64/b1` | 1.05755 ± 0.00220746 (W 0.00254808) | - | 2.51961 ± 0.00755462 (W 0.0044158) | - | 🔵 colmat 2.38× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.716288 ± 0.00437621 (W 0.0018667) | - | 1.57947 ± 0.00744838 (W 0.00388211) | - | 🔵 colmat 2.21× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.32381 ± 0.00840786 (W 0.00367729) | - | 6.8441 ± 0.017754 (W 0.0120372) | - | 🔵 colmat 2.95× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.482795 ± 0.00150139 (W 0.00256551) | - | 0.95559 ± 0.0124107 (W 0.00638758) | - | 🔵 colmat 1.98× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.34009 ± 0.00420948 (W 0.00457896) | - | 3.88641 ± 0.069236 (W 0.0070881) | - | 🔵 colmat 2.90× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n512/b1` | 4.6282 ± 0.153021 (W 0.0116737) | - | 17.4111 ± 0.64496 (W 0.0244933) | - | 🔵 colmat 3.76× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n64/b1` | 0.168605 ± 0.00172934 (W 0.00275353) | - | 0.247072 ± 0.00832933 (W 0.00294943) | - | 🔵 colmat 1.47× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.79742 ± 0.0563947 (W 0.0180039) | - | 6.90271 ± 0.305072 (W 0.0149753) | - | 🔵 colmat 3.84× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/1024x64/b1` | 0.281972 ± 0.00175104 (W 0.00742769) | - | 0.793995 ± 0.112765 (W 0.00444029) | - | 🔵 colmat 2.82× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/256x128/b1` | 0.470196 ± 0.000979013 (W 0.00432764) | - | 1.21925 ± 0.00952441 (W 0.00375574) | - | 🔵 colmat 2.59× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.48982 ± 0.0102722 (W 0.00355998) | - | 5.03994 ± 0.0953761 (W 0.0221458) | - | 🔵 colmat 3.38× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.503314 ± 0.000917026 (W 0.00177472) | - | 0.974599 ± 0.0176725 (W 0.00658922) | - | 🔵 colmat 1.94× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.36867 ± 0.00706298 (W 0.00381385) | - | 5.27918 ± 0.160904 (W 0.0193766) | - | 🔵 colmat 3.86× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n512/b1` | 4.81927 ± 0.075456 (W 0.00870267) | - | 26.5591 ± 0.506919 (W 1.25674) | - | 🔵 colmat 5.51× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.166605 ± 0.00217601 (W 0.00174823) | - | 0.250452 ± 0.00691702 (W 0.00212282) | - | 🔵 colmat 1.50× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.91546 ± 0.0251269 (W 0.0168899) | - | 8.7531 ± 0.497967 (W 0.0277324) | - | 🔵 colmat 4.57× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/1024x64/b1` | 0.294621 ± 0.00246763 (W 0.00271857) | - | 1.18344 ± 0.00492229 (W 0.00362492) | - | 🔵 colmat 4.02× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.485865 ± 0.0102613 (W 0.00155833) | - | 1.40963 ± 0.00941088 (W 0.00368239) | - | 🔵 colmat 2.90× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.47132 ± 0.0382977 (W 0.0240002) | - | 6.67458 ± 0.623767 (W 0.0194122) | - | 🔵 colmat 4.54× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.572242 ± 0.00347261 (W 0.00443485) | 0.579262 ± 0.00242366 (W 0.0050322) | 1.43183 ± 0.0112253 (W 0.00682675) | · | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `qp3/n256/b1` | 1.93359 ± 0.0229115 (W 0.00951803) | 3.01577 ± 0.0320866 (W 0.190269) | 6.38694 ± 0.024628 (W 0.012179) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-mkl` |  |
| `qp3/n512/b1` | 6.54749 ± 0.414686 (W 0.115882) | 8.69494 ± 0.486993 (W 0.0509116) | 34.8016 ± 0.340674 (W 0.0602306) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 5.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qp3/n64/b1` | 0.111377 ± 0.000220303 (W 0.000835356) | 0.117276 ± 0.000682068 (W 0.0022618) | 0.132706 ± 0.000413884 (W 0.000239729) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 4.31532 ± 0.589934 (W 0.0956078) | 5.89398 ± 0.0529108 (W 0.0237029) | 21.5336 ± 0.0686213 (W 0.0151611) | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.66 of the difference) | 🔵 colmat 4.99× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qp3/1024x64/b1` | 0.779636 ± 0.00745236 (W 0.00364319) | 1.30041 ± 0.0067038 (W 0.0116038) | 2.20151 ± 0.00106845 (W 0.00421098) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` |  |
| `qp3/256x128/b1` | 0.936821 ± 0.00625485 (W 0.0055867) | 1.17113 ± 0.0062199 (W 0.00579954) | 2.25637 ± 0.0126161 (W 0.0033319) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `qp3/512x256/b1` | 2.8875 ± 0.0317744 (W 0.015344) | 4.12369 ± 0.033837 (W 0.0146164) | 12.0917 ± 2.02118 (W 1.72738) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 4.19× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.11686 ± 0.00818032 (W 0.00472405) | - | 3.17063 ± 0.0561397 (W 0.0148528) | - | 🔵 colmat 1.50× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 2.70938 ± 0.002061 (W 0.00466527) | - | 3.62165 ± 0.0525394 (W 0.010953) | - | 🔵 colmat 1.34× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 8.06616 ± 0.124492 (W 0.0936545) | - | 13.5787 ± 0.277412 (W 0.0386404) | - | 🔵 colmat 1.68× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 9.92673 ± 0.0447217 (W 0.0121556) | - | 15.3147 ± 0.292776 (W 0.0485229) | - | 🔵 colmat 1.54× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 31.3312 ± 6.31842 (W 0.609085) | - | 67.3444 ± 5.53067 (W 1.47829) | - | 🔵 colmat 2.15× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 36.9281 ± 0.359911 (W 0.563293) | - | 75.1318 ± 8.43033 (W 0.112041) | - | 🔵 colmat 2.03× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.497274 ± 0.00410567 (W 0.0029611) | - | 0.702359 ± 0.00408061 (W 0.00195832) | - | 🔵 colmat 1.41× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.613961 ± 0.00116748 (W 0.00209879) | - | 0.832804 ± 0.00585268 (W 0.00797993) | - | 🔵 colmat 1.36× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 13.5651 ± 0.890407 (W 0.528836) | - | 24.4361 ± 0.256431 (W 0.0888984) | - | 🔵 colmat 1.80× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 15.0869 ± 0.0954284 (W 0.0443483) | - | 26.0256 ± 0.302137 (W 0.118852) | - | 🔵 colmat 1.73× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.58276 ± 0.00484994 (W 0.00726541) | - | 3.4186 ± 0.0459596 (W 0.0144813) | - | 🔵 colmat 2.16× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.70267 ± 0.00650577 (W 0.00767127) | - | 3.53306 ± 0.0578163 (W 0.0360806) | - | 🔵 colmat 2.08× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 3.06147 ± 0.123516 (W 0.0065149) | - | 4.46788 ± 0.109025 (W 0.00371584) | - | 🔵 colmat 1.46× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/256x128/b1 [cond=well]` | 3.48127 ± 0.01129 (W 0.00860902) | - | 4.8149 ± 0.127202 (W 0.013417) | - | 🔵 colmat 1.38× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.1123 ± 0.257115 (W 0.0233336) | - | 19.6566 ± 0.23172 (W 0.0579657) | - | 🔵 colmat 1.77× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.5608 ± 0.0217865 (W 0.0304095) | - | 21.584 ± 0.099449 (W 0.101244) | - | 🔵 colmat 1.72× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.7882 ± 0.0155442 (W 0.0215342) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.85229 ± 0.023295 (W 0.010609) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.2826 ± 0.144338 (W 0.291158) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.3687 ± 0.144415 (W 0.235186) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 63.6396 ± 0.0949162 (W 0.0893125) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 64.8488 ± 0.236064 (W 1.02733) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.18889 ± 0.00798273 (W 0.00367026) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.21539 ± 0.00479476 (W 0.00612758) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 18.7019 ± 0.320253 (W 0.0231285) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 19.1018 ± 1.44325 (W 0.138722) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.31062 ± 0.193812 (W 0.00890559) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.28746 ± 0.0377681 (W 0.00578523) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 4.65616 ± 0.0527125 (W 0.0467653) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 4.72833 ± 0.0685636 (W 0.00808648) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 16.8085 ± 0.387803 (W 0.259824) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 17.0712 ± 0.353131 (W 0.029369) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `9195095374351ab8e59557f14838cf0ddbc9f60d`
- toolkit commit: `ec01be2a6729722109f117e8b645999f044fb1a8`
- measured binary SHA-256: `94e90535b8acf32859c60af51f3a96443cd99d5d0818d53ff9b2d6b17f59326a`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/extern/upstream-faer --label evo2-ql-polar-mkl-j1935 --reps 5 --aa 3 --prime-ms 250 --threads 16 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T145759Z-evo2-ql-polar-mkl-j1935/`

**What was measured**

The `colmat QL/RQ, LQ, column-pivoted QR and polar (SVD, QDWH), with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-ql-polar.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2026.2; kernel not reported by the vendor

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
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2957903.606 kHz, median 2970551.5 kHz; max 51 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 536 sample(s))  **WARNING: run0-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (28 sample(s) across 6 cell(s); recorded; run kept).**
</details>

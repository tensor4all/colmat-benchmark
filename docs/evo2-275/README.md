# evo2 measurements for `tensor4all/colmat-benchmark#275`

Recording of already-completed quiet-host measurements on `evo2` (read-only extraction; no new measurements run) for:

1. `tensor4all/colmat-rs#281` — packed `f64` SYRK vs fallback on AMD Zen 5 (**complete**, Slurm job `113`).
2. `tensor4all/colmat-rs#372` — small-`n` thin SVD acceptance (**partial**, Slurm verification jobs `123`, `132` and timing jobs `139`, `144`, `150`; see missing items below).

This record does **not** close `tensor4all/colmat-benchmark#275`; missing cells are listed at the end for follow-up measurement (`p36.1`).

## Host & Environment

| Property | Value |
|---|---|
| Host | `evo2` (`EVO-X2`, AMD RYZEN AI MAX+ 395, Zen 5, kernel `7.0.0-44-generic`) |
| CPUs / SMT | 16 physical / 16 logical (`online=0-15`, `smt/active=0`), 2 × 32 MiB L3 domains (`0-7`, `8-15`) |
| Power state (pre & post, every job) | `scaling_governor=performance`, `cpufreq/boost=0` (whole-host and per-CPU `0-15`), `scaling_max_freq=3000000 kHz`, `epp=performance` |
| Compiler | `rustc 1.100.0 (0ef1bc386 2026-11-09)` |
| Part 1 (`#281`) commit | `colmat` `78f817680b38e766797b83f6cd6df2480baa9738` (`0.36.0`); `campaign-toolkit` `e0d8cb7d2822848bd1bb1e2a63df70a33977d3d9` |
| Part 2 (`#372`) commits | baseline `colmat` `dcd9412424196932a2511bb8d32fae99714a1988` (`0.34.0`) vs candidate `colmat` `b2b8eefe3e0a5007264f548f2d9338c6a62780b8` (`0.34.0`); upstream `faer-v0.24.4` (`0539947ffb757a739d7e703a7d2fa0c792a909c1`); harness `colmat-benchmark` `dcd49e529eede6a37f0f1a3220a6e38390b4593d` |
| Vendor / external libraries | OpenBLAS `0.3.32` (static, `DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`); PureBLAS `0.1.2` on Julia `1.13.4` |
| `campaign-toolkit` | `e0d8cb7d2822848bd1bb1e2a63df70a33977d3d9` (jobs `113`, `139`, `144`, `146`, `147`); `f26acb88a129d005265a31a6b6e292ee7b471523` (job `150`) |
| Slurm accounting note | `sacct` is disabled on `evo2`; job states, exit codes, and timestamps below come from `scontrol show job <id>` cross-checked against each job's output files and Slurm stdout logs. |

## Slurm Job Inventory & Disposition of Jobs 146 / 147

| Job ID | JobName | `scontrol` State | ExitCode | Start → End (JST) | RunTime | Surviving Rows / Artifacts | Disposition |
|---:|---|---|---|---|---|---|---|
| `113` | `syrk-281` | `COMPLETED` | `0:0` | `2026-12-14 09:41:30` → `09:48:42` | `00:07:12` | 24 cells (`summary.csv`), 1,980 samples (`samples.csv`), `check-{1,4}t.txt`, `meta.json`, `quiet.json` | **Recorded** (`syrk-281-j113-cells.csv`) |
| `123` | `svd372-ver2` | `FAILED` | `1:0` | `2026-12-14 10:01:48` → `10:07:18` | `00:05:30` | Step 1/3 complete: 145/145 ABI/LAPACKE/non-finite/recon/orth checks PASS on both commits + 10/10 `lapacke::svd` unit tests; failed only at step 2/3 (`fbench` build check later completed in job `132`) | **Verification recorded** |
| `132` | `svd372-ver3` | `COMPLETED` | `0:0` | `2026-12-14 10:13:38` → `10:28:33` | `00:14:55` | `fbench verify` OpenBLAS & MKL at 1/4/8T (688 `ok`, 144 `skipped`, 0 fail per file; `all comparisons within tolerance`) + PureBLAS `0.1.2` precompile | **Verification recorded** |
| `139` | `svd372-mid1` | `COMPLETED` | `0:0` | `2026-12-14 15:05:00` → `15:21:00` | `00:16:00` | 18 CSVs (9 base + 9 cand), 1,656 rows/arm (1,476 `ok`, 180 `skipped`) = **492 paired cells** (984 arm-cells), `linalg-mid` `n=128,256`, 1/4/8T, `meta.json`, `quiet.json` | **Recorded** (`svd-372-openblas-*.csv`) |
| `144` | `svd372-mid2-pb` | `COMPLETED` | `0:0` | `2026-12-14 15:39:18` → `15:54:00` | `00:14:42` | 18 CSVs (9 base + 9 cand), 828 rows/arm (738 `ok`, 90 `skipped`) = **246 paired cells** (492 arm-cells), `linalg-mid` `n=512`, 1/4/8T + PureBLAS 1T **25 arm-cells** (`n=32,64,96,128,256` × 5 arms, 825 samples), `meta.json`, `quiet.json` | **Recorded** (`svd-372-openblas-*.csv`, `svd-372-pureblas-1t-*.csv`) |
| `146` | `svd372-sm32` | `FAILED` | `3:0` | `2026-12-14 16:17:31` → `16:25:51` | `00:08:20` | **0 CSV rows survive** (`/bench-ram/146` deleted and `--dest` copy skipped by `bench_ram.sh`); stdout log confirms inner `run_svd372_cell.py` (`linalg-small`, `n=32`) exited 0 (`TIMINGS PASSED`) | **Superseded by Job `150`** |
| `147` | `svd372-sm64-96` | `FAILED` | `3:0` | `2026-12-14 16:31:17` → `16:46:10` | `00:14:53` | **0 CSV rows survive** (`/bench-ram/147` deleted and `--dest` copy skipped by `bench_ram.sh`); stdout log confirms inner `run_svd372_cell.py` (`linalg-small`, `n=64,96`) exited 0 (`TIMINGS PASSED`) | **Missing (re-measure in `p36.1`)** |
| `150` | `ctk149-sm32` | `COMPLETED` | `0:0` | `2026-12-14 17:45:43` → `17:54:03` | `00:08:20` | 18 CSVs (9 base + 9 cand), 828 rows/arm (738 `ok`, 90 `skipped`) = **246 paired cells** (492 arm-cells), `linalg-small` `n=32`, 1/4/8T (re-measurement of job `146` with identical `BIN_BASE`/`BIN_CAND` under `campaign-toolkit` `f26acb88`), `meta.json`, `quiet.json` | **Recorded** (`svd-372-openblas-*.csv`) |

### Why Jobs 146 and 147 have `JobState=FAILED` (`ExitCode=3:0`) and 0 surviving rows

In both job `146` (`linalg-small`, `n=32`) and job `147` (`linalg-small`, `n=64,96`), the inner timing driver `run_svd372_cell.py` exited `0` and printed `ALL SVD #372 CELL ... TIMINGS PASSED` with all 18 sub-runs passing the active-core frequency check (`active_peak_min_khz >= 2950631`). However, `campaign-toolkit/scripts/bench_ram.sh` (`e0d8cb7d`) saw `systemctl --user is-active kache.service returned inactive` during post-job service restoration (`RESTORED_OK=0` → `ACCEPTED=0`), exited `3`, skipped `copy-back` to `--dest`, and deleted `/bench-ram/{146,147}` in `_cleanup_stage`. Because 0 CSV rows survive on `evo2` from `146` or `147`, neither job contributes rows directly: job `146`'s `n=32` cell is recorded from its clean re-measurement job `150` (`/home/shinaoka/work/campaign-toolkit-149/svd372-ob-small32-pr150-j150`, `ExitCode=0:0`, identical binaries), while job `147`'s `n=64,96` OpenBLAS `fbench` cells are listed as missing for follow-up `p36.1`.

## Frequency Notes (2,850,000 kHz floor preserved unchanged)

- **Job `113` (`syrk-281`)**: all 24 cells stayed above `2,850,000 kHz` (`freq_min_khz` in `2944803..2963781 kHz` = `2944.803..2963.781 MHz`, max temp `41.375 °C`).
- **Job `144` (PureBLAS 1T)**: all 5 sizes stayed above `2,850,000 kHz` (`freq_min_khz` in `2965220..2971587 kHz` = `2965.220..2971.587 MHz`, max temp `41.0 °C`).
- **Jobs `150`, `139`, `144` (OpenBLAS `fbench`)**: every sub-run across all three jobs kept `active_peak_min_khz >= 2909080 kHz` (`active_core_ok=true`). Some multi-threaded (4T/8T) sub-runs recorded `all_cpus_min_khz < 2850000 kHz` on idle/non-active cores in the pinned CPU set:
  - Job `150` (`n=32`): 12/12 4T and 8T sub-runs recorded `all_cpus_min_khz=2000000` (`2000.000 MHz`), while `active_peak_min_khz` stayed in `2945973..2971921 kHz`.
  - Job `139` (`n=128,256`): 6/12 4T and 8T sub-runs (`base/run0-8t`, `base/run1-4t`, `cand/run1-8t`, `base/run1-8t`, `base/run2-4t`, `cand/run2-8t`) recorded `all_cpus_min_khz=2000000` (`2000.000 MHz`), while `active_peak_min_khz` stayed in `2946463..2957744 kHz`.
  - Job `144` (`n=512`): 1/12 4T/8T sub-runs (`cand/run0-linalg-mid-8t`) recorded `all_cpus_min_khz=2836993` (`2836.993 MHz`, `cpu0_min_khz=2846133`), while `active_peak_min_khz=2909080` (`2909.080 MHz`).
- All such cells are recorded verbatim and flagged (`freq_all_cpus_below_2850_khz=True`) without dropping cells or changing the `2,850,000 kHz` threshold.

## Part 1: `colmat-rs#281` — Packed `f64` SYRK vs Fallback (Slurm Job `113`)

- Full per-cell table: [`syrk-281-j113-cells.csv`](syrk-281-j113-cells.csv) (24 cells, 1 row per cell).
- Protocol: `procs=3`, `reps_per_proc=11` (`33` timed reps/cell), `warmup_per_proc=3`, identical `colmat` commit `78f817680b38e766797b83f6cd6df2480baa9738`.
- Production dispatch unchanged (`check-1t.txt`, `check-4t.txt`): `avx2=true fma=true avx512f=true cpu_admitted()=false haswell()=false public_syrk_lower_block()=false`.
- Route & correctness checks (`check-1t.txt`, `check-4t.txt`):
  - `syrk` 64 cases (`n2 in {1,5,7,13,61,97,250,1003}` incl. partial `8x6` tiles, `k in {1,5,32,64}`): `max_rel_err=3.38e-16`, strict upper NaN sentinel bit-unchanged, `4-way == 1-way` bits, `control packed_calls=0`.
  - `factor` (`n in {512, 1000, 1001, 1024, 2048}`, `bs in {32, 64}`, 1T & 4T): `packed_calls` equals expected count on every cell (`control/prod_calls=0`), `control == production` bitwise, `max|L_packed-L_prod|/max|L|=0.00e0`, `strict_upper_unchanged=true`, residuals `2.75e-16` (`n=512, bs=64`) to `3.79e-16` (`n=2048, bs=32`).
- Measured single-core FMA peak (`peak.txt`, `affinity=0`): `ymm_fma_gflops=47.52 / 47.59`, `zmm_fma_gflops=95.11 / 95.10`.
- **Result**: packed 8×6 AVX2/FMA SYRK is consistently **1.45×–1.65× slower** on trailing `update` and **1.31×–1.52× slower** on full Cholesky `factor` than the existing Zen 5 AVX-512 fallback (`ratio_median = packed / base > 1` on all 24 cells).

| job_id | colmat | T | cell | control median [min..max] (ms) | packed median [min..max] (ms) | production median (ms) | ratio median [min..max] | freq min / mean (MHz) | reps |
|---:|---|---:|---|---:|---:|---:|---:|---:|---:|
| `113` | `78f817680b38` | 1 | `syrk_281/update/f64/n=512/bs=32/1T` | `0.6966` [`0.6852`..`0.6973`] | `1.0389` [`1.0303`..`1.0424`] | — | `1.4949` [`1.4913`..`1.5037`] | `2960.158` / `2968.4708` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/update/f64/n=512/bs=64/1T` | `0.5843` [`0.5802`..`0.5892`] | `0.9396` [`0.9368`..`0.9445`] | — | `1.6079` [`1.603`..`1.6145`] | `2962.399` / `2970.256` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/update/f64/n=1024/bs=32/1T` | `5.369` [`5.3565`..`5.3804`] | `8.0357` [`8.0166`..`8.0503`] | — | `1.4967` [`1.49`..`1.5029`] | `2958.055` / `2966.0426` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/update/f64/n=1024/bs=64/1T` | `4.5628` [`4.5372`..`4.5666`] | `7.5012` [`7.4989`..`7.5056`] | — | `1.645` [`1.6426`..`1.6528`] | `2963.781` / `2974.3668` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/update/f64/n=2048/bs=32/1T` | `43.1375` [`42.9868`..`43.1376`] | `63.4798` [`63.3925`..`63.8037`] | — | `1.4747` [`1.4716`..`1.4791`] | `2959.742` / `2969.1571` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/update/f64/n=2048/bs=64/1T` | `39.0939` [`38.7979`..`39.497`] | `61.4743` [`61.3577`..`61.766`] | — | `1.5695` [`1.5564`..`1.592`] | `2959.690` / `2970.5656` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/update/f64/n=512/bs=32/4T` | `0.2207` [`0.2196`..`0.2213`] | `0.3298` [`0.3295`..`0.3299`] | — | `1.4941` [`1.4906`..`1.5007`] | `2954.713` / `2967.0807` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/update/f64/n=512/bs=64/4T` | `0.1802` [`0.1797`..`0.1806`] | `0.2802` [`0.2789`..`0.2868`] | — | `1.5514` [`1.5473`..`1.5964`] | `2956.373` / `2969.403` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/update/f64/n=1024/bs=32/4T` | `1.5531` [`1.55`..`1.5531`] | `2.2701` [`2.2619`..`2.2746`] | — | `1.4645` [`1.4563`..`1.4646`] | `2955.490` / `2969.2538` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/update/f64/n=1024/bs=64/4T` | `1.3394` [`1.3285`..`1.3451`] | `2.1234` [`2.1225`..`2.1321`] | — | `1.5847` [`1.5786`..`1.605`] | `2949.920` / `2971.7758` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/update/f64/n=2048/bs=32/4T` | `11.5328` [`11.5292`..`11.6138`] | `16.7894` [`16.756`..`16.8103`] | — | `1.4534` [`1.4474`..`1.4558`] | `2945.071` / `2966.2607` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/update/f64/n=2048/bs=64/4T` | `10.5872` [`10.4914`..`10.7887`] | `16.1706` [`16.1234`..`16.2412`] | — | `1.5229` [`1.4988`..`1.5481`] | `2956.913` / `2971.3561` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/factor/f64/n=512/bs=32/1T` | `0.9034` [`0.9023`..`0.9052`] | `1.258` [`1.2571`..`1.26`] | `0.904` | `1.3936` [`1.385`..`1.3937`] | `2961.533` / `2966.9592` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/factor/f64/n=512/bs=64/1T` | `0.8465` [`0.8453`..`0.8467`] | `1.1994` [`1.1982`..`1.2027`] | `0.8462` | `1.4184` [`1.4153`..`1.4213`] | `2961.993` / `2965.2694` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/factor/f64/n=1024/bs=32/1T` | `6.2412` [`6.2398`..`6.2499`] | `8.9387` [`8.9318`..`8.9516`] | `6.2461` | `1.4321` [`1.4311`..`1.433`] | `2960.967` / `2968.9751` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/factor/f64/n=1024/bs=64/1T` | `5.6704` [`5.6704`..`5.6931`] | `8.6471` [`8.6365`..`8.6663`] | `5.6725` | `1.5225` [`1.522`..`1.5252`] | `2957.723` / `2968.9235` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/factor/f64/n=2048/bs=32/1T` | `47.294` [`47.0657`..`47.619`] | `67.3063` [`67.2045`..`67.6225`] | `46.9944` | `1.4355` [`1.4322`..`1.4409`] | `2957.883` / `2966.9905` | 33 (3×11) |
| `113` | `78f817680b38` | 1 | `syrk_281/factor/f64/n=2048/bs=64/1T` | `44.6576` [`44.1826`..`44.8312`] | `66.3635` [`66.3364`..`66.44`] | `44.4874` | `1.4911` [`1.4905`..`1.5086`] | `2960.770` / `2968.7528` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/factor/f64/n=512/bs=32/4T` | `0.3363` [`0.3353`..`0.3414`] | `0.4432` [`0.4427`..`0.4523`] | `0.3356` | `1.3209` [`1.316`..`1.325`] | `2960.218` / `2963.9467` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/factor/f64/n=512/bs=64/4T` | `0.3352` [`0.3344`..`0.3357`] | `0.4408` [`0.4379`..`0.4463`] | `0.3364` | `1.3086` [`1.302`..`1.3265`] | `2951.365` / `2962.8756` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/factor/f64/n=1024/bs=32/4T` | `1.8985` [`1.8965`..`1.9071`] | `2.6081` [`2.5995`..`2.6295`] | `1.9045` | `1.3688` [`1.3671`..`1.3807`] | `2953.917` / `2971.2199` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/factor/f64/n=1024/bs=64/4T` | `1.7674` [`1.726`..`1.7689`] | `2.5348` [`2.5256`..`2.5388`] | `1.7711` | `1.4312` [`1.4301`..`1.4609`] | `2944.886` / `2973.0378` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/factor/f64/n=2048/bs=32/4T` | `12.7876` [`12.7865`..`12.8214`] | `17.9262` [`17.9139`..`17.9264`] | `12.6713` | `1.4137` [`1.4123`..`1.4159`] | `2944.803` / `2968.23` | 33 (3×11) |
| `113` | `78f817680b38` | 4 | `syrk_281/factor/f64/n=2048/bs=64/4T` | `12.0055` [`11.9613`..`12.3536`] | `17.6574` [`17.5305`..`17.7067`] | `11.9024` | `1.4729` [`1.4658`..`1.4933`] | `2949.803` / `2967.9673` | 33 (3×11) |

## Part 2: `colmat-rs#372` — Small-`n` Thin SVD Acceptance

### Verification (Slurm Jobs `123`, `132`)

- **Job `123` (`svd372-ver2`, step 1/3)**: `abi-check` passed `145/145` cases (`0` failures) on both `dcd94124` and `b2b8eefe` covering `f64`/`c64`, thin & full SVD, LP64 (`dgesdd_`/`zgesdd_`) & ILP64 (`dgesdd_64_`/`zgesdd_64_`), row-major LAPACKE (`dgesdd`/`dgesdd64_`/`zgesdd`/`zgesdd64_`), square (`32..256`) and rectangular (`64x32`, `32x64`) shapes, reconstruction and orthogonality checks, plus `10/10` `colmat-blas` `lapacke::svd::tests` passing. Non-finite (`NaN`, `+Inf`, `-Inf`) native and ABI `INFO` behaviour is byte-for-byte **identical** between `dcd94124` and `b2b8eefe`.
- **Job `132` (`svd372-ver3`, `ExitCode=0:0`)**: `fbench verify` passed on both OpenBLAS and MKL builds at `1T`, `4T`, and `8T` (`688 ok`, `144 skipped`, `0 fail` per file, `all comparisons within tolerance`).

### PureBLAS 1T Thin SVD (`f64`, Slurm Job `144`)

- Full per-cell files: [`svd-372-pureblas-1t-cells.csv`](svd-372-pureblas-1t-cells.csv) (25 arm-cells, 1 row per cell) and [`svd-372-pureblas-1t-summary.csv`](svd-372-pureblas-1t-summary.csv) (verbatim copy of Job `144` `pureblas-1t/summary.csv`).
- Protocol: `1T` pinned to CPU `0`, `procs=3`, `reps_per_proc=11` (`33` samples/arm/size), `250 ms` warmup, `PureBLAS 0.1.2` on Julia `1.13.4`.

| job_id | n | `colmat_base` (`dcd94124`) median [min..max] (µs) | `colmat_cand` (`b2b8eefe`) median [min..max] (µs) | `pureblas_inplace` median [min..max] (µs) | `pureblas_owning` median [min..max] (µs) | `openblas_jl` median [min..max] (µs) | `cand/base` | `cand/pb_inplace` | `cand/pb_owning` | `cand/ob_jl` | freq min / mean (MHz) | reps |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `144` | 32 | `103.729` [`103.634`..`104.042`] | `95.985` [`95.824`..`96.846`] | `93.531` [`93.352`..`94.019`] | `97.102` [`96.96`..`97.483`] | `124.835` [`124.68`..`124.868`] | `0.9253` | `1.0262` | `0.9885` | `0.7689` | `2971.587` / `2976.8005` | 33 (3×11) |
| `144` | 64 | `435.823` [`435.649`..`436.215`] | `370.175` [`368.945`..`371.004`] | `314.898` [`313.586`..`317.362`] | `317.485` [`315.48`..`318.106`] | `426.897` [`426.693`..`426.998`] | `0.8494` | `1.1755` | `1.166` | `0.8671` | `2969.039` / `2976.5457` | 33 (3×11) |
| `144` | 96 | `984.368` [`983.555`..`986.838`] | `807.896` [`805.802`..`813.388`] | `717.375` [`716.445`..`717.446`] | `709.041` [`707.331`..`709.679`] | `980.869` [`980.138`..`981.21`] | `0.8207` | `1.1262` | `1.1394` | `0.8237` | `2969.093` / `2974.8477` | 33 (3×11) |
| `144` | 128 | `1775.946` [`1771.339`..`1776.064`] | `1486.777` [`1483.352`..`1492.977`] | `1310.111` [`1310.077`..`1312.15`] | `1280.958` [`1280.449`..`1282.693`] | `1894.772` [`1887.7`..`1897.382`] | `0.8372` | `1.1348` | `1.1607` | `0.7847` | `2965.220` / `2975.0809` | 33 (3×11) |
| `144` | 256 | `8205.89` [`8203.859`..`8248.477`] | `7045.945` [`7025.888`..`7056.384`] | `5924.862` [`5921.059`..`5933.018`] | `5995.526` [`5976.177`..`6021.289`] | `10265.046` [`10223.787`..`10271.825`] | `0.8586` | `1.1892` | `1.1752` | `0.6864` | `2965.654` / `2976.3604` | 33 (3×11) |

### OpenBLAS `fbench` Paired Runs (`base` `dcd94124` vs `cand` `b2b8eefe`, Slurm Jobs `150`, `139`, `144`)

- Full machine-readable per-cell tables (1 cell = 1 row, all 5 families `svd_thin`, `svd_full`, `svd_values`, `cholesky`, `lu`; `f64` & `c64`; `F` & `C` order; `primary` & `api-inclusive`; `colmat`, `faer`, `lapack-openblas`):
  - [`svd-372-openblas-cells.csv`](svd-372-openblas-cells.csv) — **1,968 measured arm-cells** (`492` from job `150` `n=32`, `984` from job `139` `n=128,256`, `492` from job `144` `n=512`).
  - [`svd-372-openblas-paired.csv`](svd-372-openblas-paired.csv) — **984 paired cells** (`246` from job `150`, `492` from job `139`, `246` from job `144`).
- Protocol: 3 interleaved AA runs (`run0`, `run1`, `run2`, arm order alternated), `--reps 5 --prime-ms 250 --statistic median` (`15` reps/arm/cell), `placement=declared` (`1T` CPU `0`, `4T` CPUs `0-3`, `8T` CPUs `0-7`, observer CPUs `8-15`).
- Below is the primary F-order `svd_thin` excerpt (`colmat` and in-run `lapack-openblas` control); all remaining families (`svd_full`, `svd_values`, `cholesky`, `lu`), C-order rows, `api-inclusive` rows, and `faer` rows are in the two CSVs above.

| job_id | dtype | shape | T | engine | `base` (`dcd94124`) median [min..max] (ms) | `cand` (`b2b8eefe`) median [min..max] (ms) | `cand/base` | active peak min MHz (base / cand) | all-CPU min MHz (base / cand) | reps/arm |
|---:|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| `150` | `c64` | `32x32` | 1 | `colmat` | `0.129435` [`0.129376`..`0.132076`] | `0.122327` [`0.121386`..`0.122516`] | `0.945084` | `2972.018` / `2971.238` | `2972.018` / `2971.238` | 15 (3×5) |
| `150` | `c64` | `32x32` | 4 | `colmat` | `0.127897` [`0.127896`..`0.127996`] | `0.123366` [`0.120476`..`0.125878`] | `0.964573` | `2962.252` / `2963.064` | `2000.000` / `2000.000` * | 15 (3×5) |
| `150` | `c64` | `32x32` | 8 | `colmat` | `0.129206` [`0.128246`..`0.129206`] | `0.120697` [`0.120616`..`0.121446`] | `0.934144` | `2945.973` / `2954.991` | `2000.000` / `2000.000` * | 15 (3×5) |
| `150` | `c64` | `32x32` | 1 | `lapack-openblas` | `0.151016` [`0.150625`..`0.151016`] | `0.150726` [`0.150685`..`0.151025`] | `0.998080` | `2972.018` / `2971.238` | `2972.018` / `2971.238` | 15 (3×5) |
| `150` | `c64` | `32x32` | 4 | `lapack-openblas` | `0.150265` [`0.150146`..`0.151705`] | `0.150408` [`0.149926`..`0.150875`] | `1.000952` | `2962.252` / `2963.064` | `2000.000` / `2000.000` * | 15 (3×5) |
| `150` | `c64` | `32x32` | 8 | `lapack-openblas` | `0.151506` [`0.150126`..`0.151755`] | `0.151096` [`0.150276`..`0.151315`] | `0.997294` | `2945.973` / `2954.991` | `2000.000` / `2000.000` * | 15 (3×5) |
| `150` | `f64` | `32x32` | 1 | `colmat` | `0.104137` [`0.103997`..`0.105017`] | `0.095888` [`0.095538`..`0.097547`] | `0.920787` | `2972.018` / `2971.238` | `2972.018` / `2971.238` | 15 (3×5) |
| `150` | `f64` | `32x32` | 4 | `colmat` | `0.106117` [`0.106027`..`0.106457`] | `0.110656` [`0.097688`..`0.115027`] | `1.042774` | `2962.252` / `2963.064` | `2000.000` / `2000.000` * | 15 (3×5) |
| `150` | `f64` | `32x32` | 8 | `colmat` | `0.104916` [`0.104847`..`0.108507`] | `0.097107` [`0.097077`..`0.097167`] | `0.925569` | `2945.973` / `2954.991` | `2000.000` / `2000.000` * | 15 (3×5) |
| `150` | `f64` | `32x32` | 1 | `lapack-openblas` | `0.115566` [`0.115367`..`0.115616`] | `0.115547` [`0.115156`..`0.116006`] | `0.999836` | `2972.018` / `2971.238` | `2972.018` / `2971.238` | 15 (3×5) |
| `150` | `f64` | `32x32` | 4 | `lapack-openblas` | `0.116047` [`0.114796`..`0.116216`] | `0.115666` [`0.114906`..`0.116378`] | `0.996717` | `2962.252` / `2963.064` | `2000.000` / `2000.000` * | 15 (3×5) |
| `150` | `f64` | `32x32` | 8 | `lapack-openblas` | `0.115056` [`0.115037`..`0.115436`] | `0.114877` [`0.114866`..`0.115147`] | `0.998444` | `2945.973` / `2954.991` | `2000.000` / `2000.000` * | 15 (3×5) |
| `139` | `c64` | `128x128` | 1 | `colmat` | `2.663559` [`2.657556`..`2.665258`] | `2.375097` [`2.372777`..`2.378553`] | `0.891701` | `2963.801` / `2960.162` | `2963.801` / `2960.162` | 15 (3×5) |
| `139` | `c64` | `128x128` | 4 | `colmat` | `1.664418` [`1.660118`..`1.665876`] | `1.452146` [`1.449104`..`1.454505`] | `0.872465` | `2952.965` / `2946.463` | `2000.000` / `2934.838` * | 15 (3×5) |
| `139` | `c64` | `128x128` | 8 | `colmat` | `1.591753` [`1.589162`..`1.595206`] | `1.376008` [`1.375908`..`1.380947`] | `0.864461` | `2949.013` / `2952.876` | `2000.000` / `2000.000` * | 15 (3×5) |
| `139` | `c64` | `128x128` | 1 | `lapack-openblas` | `3.622519` [`3.618955`..`3.631629`] | `3.616699` [`3.613879`..`3.621573`] | `0.998393` | `2963.801` / `2960.162` | `2963.801` / `2960.162` | 15 (3×5) |
| `139` | `c64` | `128x128` | 4 | `lapack-openblas` | `3.318187` [`3.307827`..`3.319163`] | `3.317958` [`3.314344`..`3.322288`] | `0.999931` | `2952.965` / `2946.463` | `2000.000` / `2934.838` * | 15 (3×5) |
| `139` | `c64` | `128x128` | 8 | `lapack-openblas` | `3.327931` [`3.313508`..`3.330038`] | `3.334867` [`3.321937`..`3.337948`] | `1.002084` | `2949.013` / `2952.876` | `2000.000` / `2000.000` * | 15 (3×5) |
| `139` | `c64` | `256x256` | 1 | `colmat` | `14.879837` [`14.871162`..`14.881644`] | `13.657362` [`13.650850`..`13.662391`] | `0.917844` | `2963.801` / `2960.162` | `2963.801` / `2960.162` | 15 (3×5) |
| `139` | `c64` | `256x256` | 4 | `colmat` | `7.126781` [`7.125249`..`7.157139`] | `6.347594` [`6.342496`..`6.351057`] | `0.890668` | `2952.965` / `2946.463` | `2000.000` / `2934.838` * | 15 (3×5) |
| `139` | `c64` | `256x256` | 8 | `colmat` | `6.276967` [`6.263542`..`6.276978`] | `5.490071` [`5.457051`..`5.505921`] | `0.874638` | `2949.013` / `2952.876` | `2000.000` / `2000.000` * | 15 (3×5) |
| `139` | `c64` | `256x256` | 1 | `lapack-openblas` | `22.244135` [`22.089989`..`22.442822`] | `22.260134` [`22.242758`..`22.370664`] | `1.000719` | `2963.801` / `2960.162` | `2963.801` / `2960.162` | 15 (3×5) |
| `139` | `c64` | `256x256` | 4 | `lapack-openblas` | `16.369863` [`16.360295`..`16.476999`] | `16.275940` [`15.912399`..`16.396808`] | `0.994262` | `2952.965` / `2946.463` | `2000.000` / `2934.838` * | 15 (3×5) |
| `139` | `c64` | `256x256` | 8 | `lapack-openblas` | `15.730617` [`15.679262`..`15.966822`] | `15.760300` [`15.591572`..`15.871920`] | `1.001887` | `2949.013` / `2952.876` | `2000.000` / `2000.000` * | 15 (3×5) |
| `139` | `f64` | `128x128` | 1 | `colmat` | `1.733956` [`1.731156`..`1.734847`] | `1.448296` [`1.445136`..`1.456033`] | `0.835255` | `2963.801` / `2960.162` | `2963.801` / `2960.162` | 15 (3×5) |
| `139` | `f64` | `128x128` | 4 | `colmat` | `1.275245` [`1.269340`..`1.278652`] | `1.059896` [`1.056096`..`1.063628`] | `0.831131` | `2952.965` / `2946.463` | `2000.000` / `2934.838` * | 15 (3×5) |
| `139` | `f64` | `128x128` | 8 | `colmat` | `1.284245` [`1.282631`..`1.284730`] | `1.067257` [`1.067008`..`1.071026`] | `0.831038` | `2949.013` / `2952.876` | `2000.000` / `2000.000` * | 15 (3×5) |
| `139` | `f64` | `128x128` | 1 | `lapack-openblas` | `1.870401` [`1.870061`..`1.876702`] | `1.871753` [`1.871681`..`1.873852`] | `1.000723` | `2963.801` / `2960.162` | `2963.801` / `2960.162` | 15 (3×5) |
| `139` | `f64` | `128x128` | 4 | `lapack-openblas` | `1.926522` [`1.922128`..`1.929851`] | `1.921561` [`1.921538`..`1.927168`] | `0.997425` | `2952.965` / `2946.463` | `2000.000` / `2934.838` * | 15 (3×5) |
| `139` | `f64` | `128x128` | 8 | `lapack-openblas` | `1.937830` [`1.926941`..`1.938071`] | `1.933660` [`1.927331`..`1.933721`] | `0.997848` | `2949.013` / `2952.876` | `2000.000` / `2000.000` * | 15 (3×5) |
| `139` | `f64` | `256x256` | 1 | `colmat` | `8.173805` [`8.171022`..`8.180909`] | `6.983976` [`6.954027`..`7.006227`] | `0.854434` | `2963.801` / `2960.162` | `2963.801` / `2960.162` | 15 (3×5) |
| `139` | `f64` | `256x256` | 4 | `colmat` | `4.941674` [`4.931551`..`4.947881`] | `4.101773` [`4.084319`..`4.116819`] | `0.830037` | `2952.965` / `2946.463` | `2000.000` / `2934.838` * | 15 (3×5) |
| `139` | `f64` | `256x256` | 8 | `colmat` | `4.596748` [`4.595049`..`4.608429`] | `3.794553` [`3.781593`..`3.804434`] | `0.825486` | `2949.013` / `2952.876` | `2000.000` / `2000.000` * | 15 (3×5) |
| `139` | `f64` | `256x256` | 1 | `lapack-openblas` | `10.140604` [`10.120970`..`10.296575`] | `10.120739` [`10.119208`..`10.140239`] | `0.998041` | `2963.801` / `2960.162` | `2963.801` / `2960.162` | 15 (3×5) |
| `139` | `f64` | `256x256` | 4 | `lapack-openblas` | `9.309670` [`9.307178`..`9.324069`] | `9.298303` [`9.268882`..`9.334282`] | `0.998779` | `2952.965` / `2946.463` | `2000.000` / `2934.838` * | 15 (3×5) |
| `139` | `f64` | `256x256` | 8 | `lapack-openblas` | `9.431279` [`9.296996`..`9.445527`] | `9.250652` [`9.239404`..`9.382194`] | `0.980848` | `2949.013` / `2952.876` | `2000.000` / `2000.000` * | 15 (3×5) |
| `144` | `c64` | `512x512` | 1 | `colmat` | `93.516159` [`93.323475`..`94.250950`] | `89.494540` [`89.440753`..`90.081019`] | `0.956995` | `2957.618` / `2952.031` | `2957.618` / `2952.031` | 15 (3×5) |
| `144` | `c64` | `512x512` | 4 | `colmat` | `36.242109` [`36.104677`..`36.321378`] | `33.328821` [`33.107924`..`33.421177`] | `0.919616` | `2955.999` / `2949.084` | `2922.859` / `2949.041` | 15 (3×5) |
| `144` | `c64` | `512x512` | 8 | `colmat` | `27.479482` [`27.461310`..`27.619103`] | `24.639078` [`24.551778`..`24.718687`] | `0.896635` | `2909.457` / `2909.080` | `2909.390` / `2836.993` * | 15 (3×5) |
| `144` | `c64` | `512x512` | 1 | `lapack-openblas` | `135.163593` [`133.889281`..`135.391693`] | `135.228121` [`132.968611`..`135.542119`] | `1.000477` | `2957.618` / `2952.031` | `2957.618` / `2952.031` | 15 (3×5) |
| `144` | `c64` | `512x512` | 4 | `lapack-openblas` | `81.616017` [`80.246393`..`83.058298`] | `80.389349` [`80.300065`..`81.177885`] | `0.984970` | `2955.999` / `2949.084` | `2922.859` / `2949.041` | 15 (3×5) |
| `144` | `c64` | `512x512` | 8 | `lapack-openblas` | `74.306895` [`73.449112`..`74.531091`] | `76.302994` [`73.644863`..`76.390501`] | `1.026863` | `2909.457` / `2909.080` | `2909.390` / `2836.993` * | 15 (3×5) |
| `144` | `f64` | `512x512` | 1 | `colmat` | `46.256675` [`46.196705`..`46.329671`] | `41.513111` [`41.384966`..`41.535686`] | `0.897451` | `2957.618` / `2952.031` | `2957.618` / `2952.031` | 15 (3×5) |
| `144` | `f64` | `512x512` | 4 | `colmat` | `20.950664` [`20.940697`..`20.968479`] | `17.816695` [`17.803019`..`17.832085`] | `0.850412` | `2955.999` / `2949.084` | `2922.859` / `2949.041` | 15 (3×5) |
| `144` | `f64` | `512x512` | 8 | `colmat` | `17.884435` [`17.831944`..`17.904284`] | `14.775553` [`14.765120`..`14.776198`] | `0.826168` | `2909.457` / `2909.080` | `2909.390` / `2836.993` * | 15 (3×5) |
| `144` | `f64` | `512x512` | 1 | `lapack-openblas` | `76.252300` [`76.161445`..`76.275743`] | `76.125416` [`74.533157`..`76.522633`] | `0.998336` | `2957.618` / `2952.031` | `2957.618` / `2952.031` | 15 (3×5) |
| `144` | `f64` | `512x512` | 4 | `lapack-openblas` | `67.076093` [`66.550203`..`67.175584`] | `66.887392` [`64.675443`..`67.909416`] | `0.997187` | `2955.999` / `2949.084` | `2922.859` / `2949.041` | 15 (3×5) |
| `144` | `f64` | `512x512` | 8 | `lapack-openblas` | `67.831953` [`67.321292`..`67.882474`] | `66.201142` [`65.639192`..`67.587851`] | `0.975958` | `2909.457` / `2909.080` | `2909.390` / `2836.993` * | 15 (3×5) |

*`*` indicates `all_cpus_min_khz < 2,850,000 kHz` on at least one non-active/idle CPU sample while `active_peak_min_khz >= 2,909,080 kHz`; recorded and annotated, not dropped.*

## Missing Items for `tensor4all/colmat-benchmark#275` (deferred to `p36.1`)

1. **`colmat-rs#372` OpenBLAS `fbench` `linalg-small` `n = 64` and `n = 96` (`f64` and `c64`, `F` and `C` order, `1/4/8T`, `svd_thin` / `svd_full` / `svd_values` / `cholesky` / `lu`)**: Job `147`'s staged files in `/bench-ram/147` were deleted by `bench_ram.sh` (`e0d8cb7d`) without copying to `--dest` when `kache.service` restoration failed (`ExitCode=3:0`), leaving 0 rows on `evo2`. Re-measure under fixed `campaign-toolkit` (`>= f26acb88`).
2. **`colmat-rs#372` formal `docs/adoption-protocol.md` `record_run.py` + `candidate_compare.py` run (including MKL arm and `n >= 256` / rectangular `tall` & `wide` regimes)**: Job `134` failed at link-preflight (`MKLROOT=/home/shinaoka/opt/mkl-venv` instead of `/opt/intel/oneapi/mkl/2026.2`) before any timing ran.


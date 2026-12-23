# evo2 weekly rerun (step p213.5, #337)

Harness base revision: `61ce76a3ffd5dcc6784b2479ccccb818340bac79`

## Pinned revisions (full 40-hex SHAs)

| component | repository | pinned SHA | notes |
| --- | --- | --- | --- |
| harness (`main`, #338 merge) | `tensor4all/colmat-benchmark` | `61ce76a3ffd5dcc6784b2479ccccb818340bac79` | checked out at `~/work/colmat-benchmark` and all 6 `~/work/colmat-evo2/<cell>-<vendor>` dirs |
| library (`pins/colmat.rev`) | `tensor4all/colmat-rs` | `7b9ad9af145a9ee61eff22def10fdc9453562398` | colmat `0.35.0` (unchanged; note 2026-12-21/22 weekly jobs 1012-1017 ran `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` outside `submit-evo2`) |
| upstream (`pins/upstream-faer.rev`) | `tensor4all/colmat-rs` (`faer-v0.24.4`) | `0539947ffb757a739d7e703a7d2fa0c792a909c1` | baseline tag `faer-v0.24.4` |
| toolkit (`requirements.txt`) | `tensor4all/campaign-toolkit` | `ec01be2a6729722109f117e8b645999f044fb1a8` | installed in campaign venv on `evo2` |

## Host state on `evo2` (captured before submission)

- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395)
- `nproc --all`: `16` (`/sys/devices/system/cpu/online`: `0-15`, SMT off)
- CPU frequency snapshot (`/proc/cpuinfo`): `2000.000..2991.125 MHz` (`scaling_max_freq=3000000` kHz)
- Governor: `performance`
- Boost: `0` (`cpu0/cpufreq/boost=0`, `cpufreq/boost=0`)
- Slurm config (`scontrol show config`): `AccountingStorageType = (null)`, `MinJobAge = 86400 sec`, partitions `bench` (default, `OverSubscribe=EXCLUSIVE`, 16 CPUs) and `perf` (`PriorityTier=10`, 30:00, 16 CPUs)

## Job 1015 (`colmat-w-large-aocl`) leftover CSV estimate

Job `1015` (`colmat-w-large-aocl`, `TimeLimit=12:00:00`) hit `TIMEOUT` (`RunTime=12:00:24`, `ExitCode=0:15`) under `~/work/colmat-evo2-weekly-20261221/checkouts/large-aocl/data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261221T171641Z-evo2-large-aocl-j1015/`. It left 6 `run0-*.csv` files (1 repeat each of `gemm-large` and `linalg-large` at 4T/8T/16T; `linalg-boundary` was not reached before timeout because job 1015 ran without `--regimes` and spent ~9.5 h verifying `linalg-big` and `gemm-huge`). No partial 1015 rows are published.

Output of `scripts/evo2/estimate_leftover.py` on job 1015's 6 leftover `run0-*.csv` files (2 CSVs per thread count, 6 total):

| threads | size (regime) | run CSVs | bad rows | model, raw | model, job limit | observed, raw |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | `gemm-large` | 1/3 | 0 | `00:00:31` | `01:05:00` | `00:00:00` |
| 4 | `linalg-large` | 1/3 | 0 | `00:26:35` | `01:55:00` | `00:00:00` |
| 4 | **total of listed** | 2 | 0 | `00:27:06` | `01:55:00` | `00:00:00` |
| 8 | `gemm-large` | 1/3 | 0 | `00:00:25` | `01:05:00` | `00:00:00` |
| 8 | `linalg-large` | 1/3 | 0 | `00:23:46` | `01:50:00` | `00:00:00` |
| 8 | **total of listed** | 2 | 0 | `00:24:11` | `01:50:00` | `00:00:00` |
| 16 | `gemm-large` | 1/3 | 0 | `00:00:22` | `01:05:00` | `00:00:00` |
| 16 | `linalg-large` | 1/3 | 0 | `00:24:33` | `01:50:00` | `00:00:00` |
| 16 | **total of listed** | 2 | 0 | `00:24:55` | `01:50:00` | `00:00:00` |

Adding `linalg-boundary` from the committed 2026-12-11 `large-aocl` record (`20261211T163659Z-7b9ad9af-large-aocl`, 9 CSVs per thread count) gives per-thread-count job limits of `02:15:00` (4T), `02:10:00` (8T), and `02:15:00` (16T) — well under the unchanged `12:00:00` partition cap.

## Per-job estimate for the 27 run CSVs of the `large-aocl` selection (step p199.1)

A complete record of `linalg-boundary,linalg-large,gemm-large` at 4/8/16T has 27 run CSVs (3 regimes x 3 thread counts x 3 repeats). Job 1015 left 6 `run0-*.csv` of the `linalg-large` and `gemm-large` ones; its partial rows are not used, so the split jobs write all 27.

Source: the committed 2026-12-11 record `20261211T163659Z-7b9ad9af-large-aocl`, not job 1015. A cell is one `ok` CSV row. Model time per cell and repeat is `250 ms + 5 x total_ms`; minutes per cell and estimated walltime cover all 3 repeats.

| job (threads) | run CSVs | cells | minutes per cell | estimated timing walltime | job limit (`--time`) |
| --- | ---: | ---: | ---: | --- | --- |
| 4T | 9 | 1020 | 0.036 | 37.2 min | `02:15:00` |
| 8T | 9 | 1020 | 0.034 | 34.2 min | `02:10:00` |
| 16T | 9 | 1020 | 0.035 | 35.3 min | `02:15:00` |

| threads | regime | cells | minutes per cell | estimated timing walltime |
| ---: | --- | ---: | ---: | --- |
| 4 | `linalg-boundary` | 664 | 0.015 | 9.9 min |
| 4 | `linalg-large` | 332 | 0.080 | 26.7 min |
| 4 | `gemm-large` | 24 | 0.021 | 0.5 min |
| 8 | `linalg-boundary` | 664 | 0.015 | 9.9 min |
| 8 | `linalg-large` | 332 | 0.072 | 23.9 min |
| 8 | `gemm-large` | 24 | 0.017 | 0.4 min |
| 16 | `linalg-boundary` | 664 | 0.016 | 10.4 min |
| 16 | `linalg-large` | 332 | 0.074 | 24.6 min |
| 16 | `gemm-large` | 24 | 0.015 | 0.4 min |

The estimated timing walltime leaves out build, verification and idle-guard waits; the job limit is `3600 s + 2 x model`, rounded up to 300 s, to cover them. `linalg-big` and `gemm-huge` are not in this selection and have no estimate here.

Job ids: the single-job plan submitted one job per suite size and vendor, six jobs (1012-1017); re-recording `large-aocl` under it would be one job (1015's role). The split plan needs three `large-aocl` production jobs (4T, 8T, 16T) after smoke job `1505`; their ids are assigned at submission.

## Per-thread-count dry runs on `evo2` (all 6 arms)

With `scripts/submit/preflight_core.py` updated to emit one `sbatch --exclusive` job per thread count (regimes inside that job; `max_sec = 43200` unchanged), all 6 arms passed `--dry-run` (`rc=0`), producing 21 total production job fingerprints (4 per small arm, 3 per large arm):

| arm | suite | regimes | dry-run rc | smoke cell | smoke job (`--exclusive`, `01:00:00`) | production jobs (= thread counts) | per-thread-count walltime limits |
| --- | --- | --- | ---: | --- | ---: | ---: | --- |
| `small-openblas` | `colmat-kernels` | all 8 declared | `0` | `linalg-small/lu/32/f64/c/1T` | `1482` | 4 (`1T/4T/8T/16T`) | `01:30:00` each |
| `small-mkl` | `colmat-kernels` | all 8 declared | `0` | `linalg-small/lu/32/f64/c/1T` | `1501` | 4 (`1T/4T/8T/16T`) | `02:40:00` (1T), `02:30:00` (4/8/16T) |
| `small-aocl` | `colmat-kernels` | all 8 declared | `0` | `linalg-small/lu/32/f64/c/1T` | `1502` | 4 (`1T/4T/8T/16T`) | `02:40:00` (1T), `02:30:00` (4/8T), `02:35:00` (16T) |
| `large-mkl` | `colmat-kernels-large` | `linalg-boundary,linalg-large,gemm-large` | `0` | `linalg-boundary/lu/255/f64/c/4T` | `1503` | 3 (`4T/8T/16T`) | `01:55:00` (4T), `01:50:00` (8/16T) |
| `large-openblas` | `colmat-kernels-large` | `linalg-boundary,linalg-large,gemm-large` | `0` | `linalg-boundary/lu/255/f64/c/4T` | `1504` | 3 (`4T/8T/16T`) | `01:15:00` (4T), `01:10:00` (8T), `01:15:00` (16T) |
| `large-aocl` | `colmat-kernels-large` | `linalg-boundary,linalg-large,gemm-large` | `0` | `linalg-boundary/lu/255/f64/c/4T` | `1505` | 3 (`4T/8T/16T`) | `02:15:00` (4T), `02:10:00` (8T), `02:15:00` (16T) |

## Queue status for `large-aocl` re-recording (job 1015 arm)

Smoke job `1505` (`colmat-evo2-smoke-large-aocl`, `--exclusive`, `01:00:00`) is queued on `evo2` (`bench`) with the updated per-thread-count `submit-evo2 --smoke-job 1505` watcher waiting on `scontrol show job -o 1505` (never `sacct`) to validate the smoke output and submit the 3 `--exclusive` production jobs (`4t`, `8t`, `16t`, `afterok`-chained). As of 2026-12-23 10:15 JST, `EVO-X2` has 44 higher-priority `perf` jobs (`1506`–`1549`, `PriorityTier=10`), 21 `bench` jobs (`1454`–`1474`), and 5 earlier smoke jobs (`1482`, `1501`–`1504`) ahead of `1505` (Slurm estimated `StartTime=2026-12-24T09:06:00`), so the re-recorded `large-aocl` CSVs will be committed after those 3 production jobs complete.

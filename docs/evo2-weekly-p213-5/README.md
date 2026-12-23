# evo2 weekly rerun (step p213.5)

Revision: `61ce76a3ffd5dcc6784b2479ccccb818340bac79`

## Pinned revisions (full 40-hex SHAs)

| component | repository | pinned SHA | notes |
| --- | --- | --- | --- |
| harness (`main`, #338 merge) | `tensor4all/colmat-benchmark` | `61ce76a3ffd5dcc6784b2479ccccb818340bac79` | checked out at `~/work/colmat-benchmark` and all 6 `~/work/colmat-evo2/<cell>-<vendor>` dirs |
| library (`pins/colmat.rev`) | `tensor4all/colmat-rs` | `7b9ad9af145a9ee61eff22def10fdc9453562398` | colmat `0.35.0` (what `main` currently pins; `submit-evo2` enforces `equals_head: true` against `pins/colmat.rev`; note 2026-12-21/22 weekly jobs 1012-1017 ran `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` outside `submit-evo2`) |
| upstream (`pins/upstream-faer.rev`) | `tensor4all/colmat-rs` (`faer-v0.24.4`) | `0539947ffb757a739d7e703a7d2fa0c792a909c1` | baseline tag `faer-v0.24.4` |
| toolkit (`requirements.txt`) | `tensor4all/campaign-toolkit` | `ec01be2a6729722109f117e8b645999f044fb1a8` | installed in `~/work/colmat-evo2-p213.5/venv` |

## Host state on `evo2` (captured before submission)

- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395)
- `nproc --all`: `16` (`/sys/devices/system/cpu/online`: `0-15`, SMT off)
- CPU frequency snapshot (`/proc/cpuinfo`): `2000.000..2991.125 MHz` (`scaling_max_freq=3000000` kHz)
- Governor: `performance`
- Boost: `0` (`cpu0/cpufreq/boost=0`, `cpufreq/boost=0`)
- Slurm config (`scontrol show config`): `AccountingStorageType = (null)`, `MinJobAge = 86400 sec`, partitions `bench` (infinite, 16 CPUs) and `perf` (30:00, 16 CPUs)

## Prepared paths on `evo2`

- Harness root: `~/work/colmat-benchmark` (`61ce76a3ffd5dcc6784b2479ccccb818340bac79`)
- Per-cell checkouts (`sbatch.work_root` = `$HOME/work/colmat-evo2`):
  - `~/work/colmat-evo2/small-openblas`
  - `~/work/colmat-evo2/small-mkl`
  - `~/work/colmat-evo2/small-aocl`
  - `~/work/colmat-evo2/large-openblas`
  - `~/work/colmat-evo2/large-mkl`
  - `~/work/colmat-evo2/large-aocl`
- Campaign work directory: `~/work/colmat-evo2-p213.5/` (`extern/colmat`, `extern/upstream-faer`, `toolkit`, `venv`, `receipts`)

## Exact commands executed on `evo2`

### Dry runs (all 6 arms)

```sh
cd ~/work/colmat-benchmark

# Small arms (openblas, mkl, aocl)
~/work/colmat-evo2-p213.5/venv/bin/python scripts/submit/submit-evo2 \
  --suite colmat-kernels --vendor openblas \
  --dry-run-receipt "$HOME/work/colmat-evo2-p213.5/receipts/small-openblas.receipt" --dry-run

~/work/colmat-evo2-p213.5/venv/bin/python scripts/submit/submit-evo2 \
  --suite colmat-kernels --vendor mkl \
  --dry-run-receipt "$HOME/work/colmat-evo2-p213.5/receipts/small-mkl.receipt" --dry-run

~/work/colmat-evo2-p213.5/venv/bin/python scripts/submit/submit-evo2 \
  --suite colmat-kernels --vendor aocl \
  --dry-run-receipt "$HOME/work/colmat-evo2-p213.5/receipts/small-aocl.receipt" --dry-run

# Large arms (mkl, openblas, aocl)
~/work/colmat-evo2-p213.5/venv/bin/python scripts/submit/submit-evo2 \
  --suite colmat-kernels-large --vendor mkl \
  --regimes linalg-large,gemm-large,linalg-boundary \
  --dry-run-receipt "$HOME/work/colmat-evo2-p213.5/receipts/large-mkl.receipt" --dry-run

~/work/colmat-evo2-p213.5/venv/bin/python scripts/submit/submit-evo2 \
  --suite colmat-kernels-large --vendor openblas \
  --regimes linalg-large,gemm-large,linalg-boundary \
  --dry-run-receipt "$HOME/work/colmat-evo2-p213.5/receipts/large-openblas.receipt" --dry-run

~/work/colmat-evo2-p213.5/venv/bin/python scripts/submit/submit-evo2 \
  --suite colmat-kernels-large --vendor aocl \
  --regimes linalg-large,gemm-large,linalg-boundary \
  --dry-run-receipt "$HOME/work/colmat-evo2-p213.5/receipts/large-aocl.receipt" --dry-run
```

### Live submission attempt (stopped after first arm hit `sacct` blocker)

```sh
cd ~/work/colmat-benchmark
~/work/colmat-evo2-p213.5/venv/bin/python scripts/submit/submit-evo2 \
  --suite colmat-kernels --vendor openblas \
  --dry-run-receipt "$HOME/work/colmat-evo2-p213.5/receipts/small-openblas.receipt"
```

## Dry-run results per arm

All 6 arms passed `--dry-run` (`rc=0`), writing 123 total production job fingerprints across 6 receipt files under `~/work/colmat-evo2-p213.5/receipts/`.

| arm | suite | regimes | dry-run rc | smoke cell | smoke limit | production jobs | production walltime range | receipt lines |
| --- | --- | --- | ---: | --- | --- | ---: | --- | ---: |
| `small-openblas` | `colmat-kernels` | all 8 declared | `0` | `linalg-small/lu/32/f64/c/1T` | `01:00:00` | 32 (4T rows × 8 regimes) | `01:05:00`–`01:10:00` | 32 |
| `small-mkl` | `colmat-kernels` | all 8 declared | `0` | `linalg-small/lu/32/f64/c/1T` | `01:00:00` | 32 (4T rows × 8 regimes) | `01:05:00`–`01:35:00` | 32 |
| `small-aocl` | `colmat-kernels` | all 8 declared | `0` | `linalg-small/lu/32/f64/c/1T` | `01:00:00` | 32 (4T rows × 8 regimes) | `01:05:00`–`01:35:00` | 32 |
| `large-mkl` | `colmat-kernels-large` | `linalg-large,gemm-large,linalg-boundary` | `0` | `linalg-boundary/lu/255/f64/c/4T` | `01:00:00` | 9 (3T rows × 3 regimes) | `01:05:00`–`01:35:00` | 9 |
| `large-openblas` | `colmat-kernels-large` | `linalg-large,gemm-large,linalg-boundary` | `0` | `linalg-boundary/lu/255/f64/c/4T` | `01:00:00` | 9 (3T rows × 3 regimes) | `01:05:00`–`01:10:00` | 9 |
| `large-aocl` | `colmat-kernels-large` | `linalg-large,gemm-large,linalg-boundary` | `0` | `linalg-boundary/lu/255/f64/c/4T` | `01:00:00` | 9 (3T rows × 3 regimes) | `01:05:00`–`01:55:00` | 9 |

### Large-arm dry-run walltime estimates per job

| threads | regime | `large-mkl` | `large-openblas` | `large-aocl` |
| ---: | --- | --- | --- | --- |
| 4 | `linalg-boundary` | `01:20:00` | `01:10:00` | `01:20:00` |
| 4 | `linalg-large` | `01:35:00` | `01:05:00` | `01:55:00` |
| 4 | `gemm-large` | `01:05:00` | `01:05:00` | `01:05:00` |
| 8 | `linalg-boundary` | `01:20:00` | `01:10:00` | `01:20:00` |
| 8 | `linalg-large` | `01:30:00` | `01:05:00` | `01:50:00` |
| 8 | `gemm-large` | `01:05:00` | `01:05:00` | `01:05:00` |
| 16 | `linalg-boundary` | `01:20:00` | `01:10:00` | `01:25:00` |
| 16 | `linalg-large` | `01:30:00` | `01:05:00` | `01:50:00` |
| 16 | `gemm-large` | `01:05:00` | `01:05:00` | `01:05:00` |

## Submitted jobs and live submission blocker

| job id | arm | kind | partition | walltime | state (snapshot) | production jobs chained |
| --- | --- | --- | --- | --- | --- | ---: |
| `1482` | `small-openblas` | smoke (`colmat-evo2-smoke-small-openblas`) | `bench` | `01:00:00` | `PENDING (Priority)` | 0 (aborted in `judge_smoke`, rc=5) |

Verbatim output from `submit-evo2` on `small-openblas`:

```text
submitted smoke suite=colmat-kernels vendor=openblas cell=linalg-small/lu/32/f64/c/1T job=1482 walltime=01:00:00
ERROR: accounting command failed for job 1482 (rc=1): Slurm accounting storage is disabled
RC=5
```

## Resolution and live submission (2026-12-23, mac-w7)

1. `scripts/submit/preflight_core.py` and `scripts/submit/hosts/evo2.json` now inspect `scontrol show config` for `AccountingStorageType`: when disabled (`(null)`, `none`, or `accounting_storage/none`; on `evo2`, `AccountingStorageType = (null)` and `MinJobAge = 86400 sec`), `preflight_core.py` reads `JobState` and `ExitCode` from `scontrol show job -o <id>` and never calls `sacct`, preserving fail-closed exit `5` on command failure, absent/purged jobs, unparseable output, non-`COMPLETED` state, or non-zero/signal exit code.
2. Added `--smoke-job <id>` to `scripts/submit/preflight_core.py` to reuse an already-queued smoke job without submitting a duplicate.
3. Re-ran `--dry-run` for all 6 arms on `evo2` with the patched script against `~/work/colmat-benchmark` (`61ce76a3ffd5dcc6784b2479ccccb818340bac79`) and `pins/colmat.rev` (`7b9ad9af145a9ee61eff22def10fdc9453562398`): all 6 arms passed (`rc=0`, 123 production jobs planned, receipts refreshed under `~/work/colmat-evo2-p213.5/receipts/`).
4. Launched all 6 arms via detached `setsid` `submit-evo2` watchers on `evo2` (logs and PIDs under `~/work/colmat-evo2-p213.5/logs/`), reusing smoke job `1482` for `small-openblas` and submitting smoke jobs `1501`–`1505` immediately after it on `bench` (`--exclusive`, `01:00:00`). Each watcher polls `scontrol show job -o <smoke_id>` (never `sacct`), validates the smoke's `run.yaml` upon `COMPLETED` (`ExitCode=0:0`), and submits that arm's `afterok`-chained production jobs.

| arm | suite | dry-run rc | smoke job id | smoke mode | watcher PID (`evo2`) | planned production jobs (after smoke validation) |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| `small-openblas` | `colmat-kernels` | `0` | `1482` | reused (`--smoke-job 1482`) | `1429900` | 32 (`01:05:00`–`01:10:00`) |
| `small-mkl` | `colmat-kernels` | `0` | `1501` | submitted (`--exclusive`) | `1430046` | 32 (`01:05:00`–`01:35:00`) |
| `small-aocl` | `colmat-kernels` | `0` | `1502` | submitted (`--exclusive`) | `1430240` | 32 (`01:05:00`–`01:35:00`) |
| `large-mkl` | `colmat-kernels-large` | `0` | `1503` | submitted (`--exclusive`) | `1430387` | 9 (`01:05:00`–`01:35:00`) |
| `large-openblas` | `colmat-kernels-large` | `0` | `1504` | submitted (`--exclusive`) | `1430581` | 9 (`01:05:00`–`01:10:00`) |
| `large-aocl` | `colmat-kernels-large` | `0` | `1505` | submitted (`--exclusive`) | `1430732` | 9 (`01:05:00`–`01:55:00`) |

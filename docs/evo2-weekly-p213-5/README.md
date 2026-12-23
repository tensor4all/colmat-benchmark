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

### Root cause & why remaining arms were not live-submitted

1. `scripts/submit/hosts/evo2.json` configures `slurm.accounting_command = "sacct"`, and `scripts/submit/preflight_core.py` (`accounting_status()` / `judge_smoke()`) fails closed with exit `5` whenever `sacct` exits non-zero.
2. On live `evo2` (`EVO-X2`), `scontrol show config` reports `AccountingStorageType = (null)` (Slurm accounting storage is disabled; `MinJobAge = 86400 sec`). `sacct` unconditionally exits `1` with `Slurm accounting storage is disabled`.
3. Consequently, every live `scripts/submit/submit-evo2` invocation submits its smoke job and immediately crashes with `rc=5` before judging the smoke or submitting any production `afterok` chain.
4. Live submission was halted after `small-openblas` (smoke job `1482`) to avoid dumping 5 additional orphaned smoke jobs into `bench` (which already holds 1 running job `1421` and 21 pending jobs `1454`–`1474`, plus 3 pending `perf` jobs `1479`–`1481`). Smoke job `1482` was left queued so it will still execute a single post-#335 smoke cell (`lu/32/f64/c/1T`) on live `evo2`.
5. Unblocking live `submit-evo2` requires either enabling Slurm accounting (`AccountingStorageType` / `slurmdbd`) on `evo2`, or updating `scripts/submit/hosts/evo2.json` and `scripts/submit/preflight_core.py` to read `JobState` and `ExitCode` from `scontrol show job -o <id>` (which retains finished jobs for `MinJobAge = 86400 sec`).

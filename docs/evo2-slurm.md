# Running `colmat-benchmark` on `evo2` under Slurm

This document defines how `colmat-benchmark` jobs are submitted to `evo2` (`AMD Ryzen AI MAX+ 395`)
once Slurm is enabled on that host.

## Partitions

| partition | script | default walltime | purpose |
| --- | --- | --- | --- |
| `bench` | [`scripts/evo2/run.sbatch`](../scripts/evo2/run.sbatch) | `12:00:00` | Periodic long measurements. Strictly **1 cell = 1 job** (`-N 1 -n 1 -c 32 --exclusive`). Never bundle multiple cells (e.g. all 6 cells) into one job. |
| `perf` | [`scripts/evo2/perf.sbatch`](../scripts/evo2/perf.sbatch) | `00:30:00` | Short performance-iteration jobs. Hard ceiling **30 minutes** (any request above 30 min is refused with exit 2); higher priority than `bench` so short iterations can interleave between `bench` cells. Runs the exact same host/power/idle/placement gates as `bench`. |

You may also submit `scripts/evo2/run.sbatch` with `--partition=perf --time=00:30:00`; when
`SLURM_JOB_PARTITION=perf` is seen, the same 30-minute ceiling is enforced (exit 2 above 30 min).

## One cell = one job (6 cells)

Every `(cell, vendor)` pair is submitted as its own Slurm job with its own checkout directory (because
`scripts/record_run.py` holds a non-blocking exclusive lock at `<checkout>/target/campaign.lock`):

| cell # | args (`cell vendor`) | suite | vendor arm | per-cell checkout example |
| --- | --- | --- | --- | --- |
| 1 | `small mkl` | `colmat-kernels` | MKL | `$HOME/work/colmat-evo2/small-mkl` |
| 2 | `small openblas` | `colmat-kernels` | OpenBLAS | `$HOME/work/colmat-evo2/small-openblas` |
| 3 | `small aocl` | `colmat-kernels` | AOCL | `$HOME/work/colmat-evo2/small-aocl` |
| 4 | `large mkl` | `colmat-kernels-large` | MKL | `$HOME/work/colmat-evo2/large-mkl` |
| 5 | `large openblas` | `colmat-kernels-large` | OpenBLAS | `$HOME/work/colmat-evo2/large-openblas` |
| 6 | `large aocl` | `colmat-kernels-large` | AOCL | `$HOME/work/colmat-evo2/large-aocl` |

Passing more than one cell or vendor (for example `small large mkl`, `small,large mkl`, or `all`) is
refused immediately with exit 2. For the `aocl` cells (cells 3 and 6), `AOCL_ROOT` is resolved via
`scripts/resolve_aocl_root.sh` (supporting AOCL 5.x and 6.x layouts and explicit `AOCL_ROOT`
overrides) and exported before the in-allocation build.

## No worker or resident processes on `evo2`

Do **not** run agent workers or persistent resident daemons on `evo2`. Measurements are submitted and
monitored remotely over SSH from a worker on `evo`:

```sh
jid=$(ssh evo2 "sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/run.sbatch small mkl")
ssh evo2 "sacct -j $jid --format=JobID,Partition,State,Elapsed,ExitCode -P"
```

Short performance iteration on `perf` (max 30 min):

```sh
jid=$(ssh evo2 "sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/perf.sbatch small mkl -- --no-publish --shapes 64,64x64x64,32,32x32x32 --threads 4,8 --label perf-exp")
ssh evo2 "sacct -j $jid --format=JobID,Partition,State,Elapsed,ExitCode -P"
```

## Fail-closed in-job gates

Both `scripts/evo2/run.sbatch` and `scripts/evo2/perf.sbatch` share
[`scripts/evo2/common.sh`](../scripts/evo2/common.sh) and exit `2` (fail closed) on any violation:

- **Slurm required**: `SLURM_JOB_ID` must be set (runs outside Slurm exit `2`).
- **Host identity**: `/proc/cpuinfo` must identify `Ryzen AI MAX+ 395`.
- **Boost off (`boost=0`)**: judged with the same rule as pinned `campaign_toolkit`'s
  `hostinfo.boost_decision` — if every online CPU exposes `cpuN/cpufreq/boost`, all per-CPU switches
  must be `0` (covering `evo2`'s `amd-pstate-epp`, where whole-host `cpufreq/boost` reads `1` while
  per-CPU reads `0`); otherwise whole-host `cpufreq/boost` must be `0`. `FBENCH_ALLOW_BOOST=1` is
  refused.
- **Frequency and governor (pre and post)**: `scaling_max_freq=3000000` and
  `scaling_governor=performance` on every online CPU are verified **before** and **after**
  measurement (drift during the run exits `2`).
- **Placement (`PINNED_PLACEMENT=allocated`)**: exported unconditionally, with no outer `taskset`;
  placement is delegated to Slurm cgroups (`srun --ntasks=1 --cpus-per-task=<N> --exact` via
  `benchmarks/scripts/pinned.sh`, recorded in `<csv>.affinity` as `placement: allocated`).
- **Idle gate on allocated CPUs**: `benchmarks/scripts/idle_cpus.py check` runs against
  `Cpus_allowed_list` from `/proc/self/status`; a busy host exits `75`, and
  `BENCHMARK_ALLOW_BUSY_HOST=1` is refused (exit `2`).
- **In-allocation build and evidence**: `fbench` is built inside the allocation with
  `CARGO_BUILD_JOBS=$(nproc)`, and `PINNED_EVIDENCE_DIR` is created per `SLURM_JOB_ID` (retaining
  failure/rejection evidence on disk, #192).

## Profile placement status and unverified items

- **`PINNED_PLACEMENT=allocated` vs current profile declarations**: `benchmarks/scripts/pinned.sh`,
  `fbench` (`FBENCH_PLACEMENT=allocated` -> `<csv>.affinity` `placement: allocated`), and
  `campaign_toolkit.allocation` already support `allocated` placement. However, both existing evo2
  profiles (`evo2-zen5-16c` in pinned `campaign-toolkit` and `evo2-zen5-16c-smt-off` in
  `benchmarks/profiles.yaml`) currently declare `placement: declared`, so `scripts/record_run.py`
  will fail closed (`PINNED_PLACEMENT=allocated contradicts profile ...`) until an `allocated`
  evo2 profile declaration is enabled once Slurm is live on `evo2`. Nothing silently records
  `declared` / `pinned`.
- **Not yet verified on live `evo2`**: actual `slurm.conf` (`MaxTime`, `--cpus-per-task=32` vs
  SMT-off 16 CPUs, `--exclusive`), live sysfs paths under Slurm cgroups, and host-side paths for
  MKL, AOCL, and the Python venv.

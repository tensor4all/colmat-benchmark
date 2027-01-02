# Running `colmat-benchmark` on `evo2` under Slurm

This document defines how `colmat-benchmark` jobs are submitted to `evo2` (`AMD Ryzen AI MAX+ 395`)
once Slurm is enabled on that host.

## Partitions

| partition | script | default walltime | purpose |
| --- | --- | --- | --- |
| `bench` | [`scripts/evo2/run.sbatch`](../scripts/evo2/run.sbatch) | `12:00:00` | Periodic long measurements. Strictly **1 cell = 1 job** (`-N 1 -n 1 -c 16 --exclusive`; `-c 16` matches the SMT-off measurement profile `evo2-zen5-16c-smt-off` in `benchmarks/profiles.yaml:53-89`, while `--exclusive` reserves the whole node — pass `--cpus-per-task=32` if `slurm.conf` exposes 32 SMT-on CPUs). Never bundle multiple cells (e.g. all 6 cells) into one job. |
| `perf` | [`scripts/evo2/perf.sbatch`](../scripts/evo2/perf.sbatch) | `01:00:00` | Short performance-iteration jobs (`-N 1 -n 1 -c 16 --exclusive`). Hard ceiling **60 minutes** (any request above 60 min is refused with exit 2). Intended for higher `PriorityTier` than `bench` in site `slurm.conf` so short iterations can interleave between `bench` cells (site configuration; the script itself does not set Slurm priority). Runs the exact same host/power/idle/placement gates as `bench`. |

You may also submit `scripts/evo2/run.sbatch` with `--partition=perf --time=01:00:00`; when
`SLURM_JOB_PARTITION=perf` is seen, the same ceiling is enforced.
On evo2, jobs that request at most 60 minutes and name no partition go to `perf`.
For a `perf` cell, set `--time` to about twice its expected runtime, capped at 60 minutes (owner rule, 2026-12-25).

**Other users (owner rule, 2026-12-30):** `terasakisatoshi` (Slurm user `terasaki`) now uses evo2
and his jobs go before ours. Never cancel, hold or change another user's job, and never raise ours
above it. Before a job longer than one hour, check whether another user has a job waiting and let it
run first. A job of his may run between two cells of a pair; each job has the machine alone, so our
rows stay valid — only note it.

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

Passing more than one cell or vendor (for example `small large mkl`, `small,large mkl`, or `all`), or
attempting to override `--vendor`, `--checkout`, `--upstream`, or the suite after `--`, is refused
immediately with exit 2. For the `aocl` cells (cells 3 and 6), `AOCL_ROOT` is resolved via
`scripts/resolve_aocl_root.sh` (supporting AOCL 5.x and 6.x layouts and explicit `AOCL_ROOT`
overrides) and exported before the in-allocation build.

## No worker or resident processes on `evo2`

Do **not** run agent workers or persistent resident daemons on `evo2`. Measurements are submitted and
monitored remotely over SSH from a worker on `evo`.

Because `sbatch` resolves the script path against the SSH shell's working directory (`$HOME`) rather
than `--chdir`, `cd` into the cell checkout first (or pass `$HOME/work/colmat-evo2/<cell>-<vendor>/scripts/evo2/run.sbatch`
explicitly) so the submitted `#SBATCH` header and the sourced `scripts/evo2/common.sh` always come
from the same checkout:

```sh
jid=$(ssh evo2 "cd \$HOME/work/colmat-evo2/small-mkl && sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/run.sbatch small mkl")
ssh evo2 "sacct -j $jid --format=JobID,Partition,State,Elapsed,ExitCode -P"
```

To resubmit job 1014 (`colmat-w-small-openblas`), first confirm the old job has ended and
`$HOME/work/colmat-evo2/small-openblas` is clean and checked out at the harness revision containing
the #335 affinity fix. From the submitting host, run:

```sh
jid=$(ssh evo2 'cd "$HOME/work/colmat-evo2/small-openblas" && sbatch --parsable --job-name=colmat-w-small-openblas --chdir="$PWD" scripts/evo2/run.sbatch small openblas')
printf 'Replacement job: %s\n' "$jid"
```

Before the build and again before recording, the job log should show the 1T row bound to CPU 0.
The expected pre-record line is:

```text
evo2 cpu binding check (pre-record): ok placement=allocated batch=0-15 rows=1T:0 4T:0-3 8T:0-7 16T:0-15
```

Short performance iteration on `perf` (max 60 min):

```sh
jid=$(ssh evo2 "cd \$HOME/work/colmat-evo2/small-mkl && sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/perf.sbatch small mkl -- --no-publish --shapes 64,64x64x64,32,32x32x32 --threads 4,8 --label perf-exp")
ssh evo2 "sacct -j $jid --format=JobID,Partition,State,Elapsed,ExitCode -P"
```

## Fail-closed in-job gates

As a local debug check to run by hand before `sbatch` (not part of any Slurm job), use `target/release/fbench info --threads 1` as the non-timing startup probe; `fbench --help` prints usage and exits 2.

Both `scripts/evo2/run.sbatch` and `scripts/evo2/perf.sbatch` share
[`scripts/evo2/common.sh`](../scripts/evo2/common.sh), print the sourced `common.sh` path and all
effective override/test-hook variables on the first log line, and exit `2` (fail closed) on any
configuration, host, profile, power, or single-cell violation — while a busy host exits `75` from
the idle gate, and non-zero build or `record_run.py` exit codes are propagated (unless
post-measurement power drift occurs, which exits `2`):

- **Slurm required**: `SLURM_JOB_ID` must be set (runs outside Slurm exit `2`).
- **Host identity and profile**: `/proc/cpuinfo` must identify `Ryzen AI MAX+ 395`, matched
  case-insensitively (the live host prints `AMD RYZEN AI MAX+ 395 w/ Radeon 8060S`); the hardware
  profile is inferred from online CPU count and SMT state (`evo2-zen5-16c-smt-off` or
  `evo2-zen5-16c`), and any explicit `EVO2_PROFILE` must match both the declared evo2 allowlist and
  the inferred host topology.
- **Boost off (`boost=0`)**: judged with the same rule as pinned `campaign_toolkit` (`@0a2ff1b`)
  `hostinfo.boost_decision` — if every online CPU exposes `cpuN/cpufreq/boost`, all per-CPU switches
  must be `0` (covering `evo2`'s `amd-pstate-epp`, where whole-host `cpufreq/boost` reads `1` while
  per-CPU reads `0`); otherwise whole-host `cpufreq/boost` must be `0`. `FBENCH_ALLOW_BOOST=1` is
  refused. Note that under global `cpufreq/boost=1`, `scripts/record_run.py`'s own boost gate
  additionally requires every online CPU's ACPI CPPC feedback counters (`acpi_cppc/feedback_ctrs`)
  to show `<= 1.0x` nominal delivered performance, so the wrapper's boost gate is a strict subset of
  `record_run.py`'s full gate (it never bypasses `record_run.py`).
- **Frequency and governor (`pre`, `pre-record`, and `post`)**: `scaling_max_freq=3000000` (from the
  `evo2-zen5-16c-smt-off` 3.0 GHz cap recorded in `benchmarks/profiles.yaml:64-78`) and
  `scaling_governor=performance` on every online CPU are verified at job start (`pre`), again
  immediately before `record_run.py` (`pre-record`, catching drift during the build before anything
  is written), and again after `record_run.py` finishes (`post`). **Manual discard on post-run
  drift**: because `post` runs after `record_run.py` has already written CSVs and `run.yaml` under
  `data/results/`, a `post` failure exits `2` and prints a warning; any run directory written by
  that job is tainted and **must be discarded manually** (never committed or published).
- **Walltime (`perf` 60-minute ceiling)**: `SLURM_TIMELIMIT` is not exported to the batch
  environment, so the wrapper calls `evo2_export_timelimit` from `evo2_check_slurm_and_partition`
  (after `SLURM_JOB_ID` is validated, so line 1 of the job log stays the `evo2 job init:` line),
  which takes the job's own `TimeLimit` from `scontrol show job -o` (what `sbatch --time` actually
  requested, not the templates' `#SBATCH -t` default) and exports it as `SLURM_TIMELIMIT`. When it
  cannot be read (`scontrol` missing or failing) the check falls back to
  `SLURM_JOB_START_TIME`/`SLURM_JOB_END_TIME` and then `squeue -j`, and fails closed if none of them
  states a limit.
- **Placement (`PINNED_PLACEMENT`)**: read from the profile the job records under, through the same
  toolkit descriptor `scripts/record_run.py` uses (`benchmarks/profiles.yaml`, including the profiles
  it names bare from `campaign-toolkit`); the wrapper holds no value of its own, and a `placement`
  outside `campaign_toolkit.allocation.PLACEMENTS` is refused (exit `2`) instead of reaching
  `record_run.py`. An ambient `PINNED_PLACEMENT` that contradicts the profile is refused before the
  build (exit `2`), as `record_run.apply_placement` refuses it, never silently overridden. What the
  profile declares is then what the rows get (`declared`: `taskset` to the row's list; `allocated`:
  `srun --ntasks=1 --cpus-per-task=<N> --exact` via `benchmarks/scripts/pinned.sh`), and it is
  printed as `evo2 placement: profile=... placement=...` in the job log.
- **Idle gate on allocated CPUs**: `benchmarks/scripts/idle_cpus.py check` runs against
  `Cpus_allowed_list` from `/proc/self/status`; a busy host exits `75`, unexpected `idle_cpus.py`
  errors (exit status other than `0`/`1`) fail closed with exit `2`, and
  `BENCHMARK_ALLOW_BUSY_HOST=1` is refused (exit `2`).
- **In-allocation build and evidence**: ambient build-affecting variables (`BENCH_BUILD_PROFILE`,
  `FBENCH_FORK_EXTRA_FEATURES`, `FBENCH_OPENBLAS_SYSTEM`, `FBENCH_TARGET_CPU`,
  `FBENCH_TARGET_FEATURES`, `RUSTFLAGS`, `CARGO_ENCODED_RUSTFLAGS`) are cleared and logged so the
  in-allocation build and `record_run.py` resolve identical target/profile/feature settings; `fbench`
  is built with `CARGO_BUILD_JOBS=$(nproc)`, and `PINNED_EVIDENCE_DIR` is created per `SLURM_JOB_ID`
  (retaining failure/rejection evidence on disk, #192).

## Profile placement status and output location

- **Placement comes from the profile**: the wrapper no longer exports a value of its own; it
  reads `placement` from the profile the job records under (`benchmarks/profiles.yaml`) and refuses
  an ambient contradiction before the build. `evo2-zen5-16c-smt-off` now declares
  `placement: allocated` (#246), so `benchmarks/scripts/pinned.sh` launches each thread row as
  `srun --ntasks=1 --cpus-per-task=<N> --exact` and `fbench` writes `placement: allocated` into
  `<csv>.affinity`. The `evo2-zen5-16c` profile in pinned `campaign-toolkit` still declares
  `placement: declared`, and the wrapper follows it with no code change.
- **Per-job output directory (`EVO2_OUTPUT_ROOT`)**: passing `EVO2_OUTPUT_ROOT=/bench-ram` mirrors
  each job's newly recorded run directory to `/bench-ram/<job id>/data/results/...` and defaults
  `PINNED_EVIDENCE_DIR` to `/bench-ram/<job id>/failed-evidence`.
- **Stage 1 tuning sweep (`scripts/evo2/tune.sbatch`, #152)**: submits `scripts/tune_sweep.py`
  under the same Slurm/host/power/idle/allocated-placement gates, writing output directly to
  `${EVO2_OUTPUT_ROOT:-/bench-ram}/<job id>/tuning/gemm-f64` with active-cell CPU frequency
  sampling and running `scripts/tune_analyze.py` on the saved data.

## evo2 queue order (owner's order, staged 2026-12-27 JST)

Nobody submits to `evo2` without adding or updating a line in this table. Release a group only after
the earlier group has ended; held groups stay held until then.

| order | step | job ids | purpose |
| --- | --- | --- | --- |
| 1 | p276.2 | `4630` | Last p276.2 chunk (`p276.2-large-aocl-t16-c`); let it run before the held groups. |
| 2 | p299.1 | `4311`–`4324`, `4350` | strided-rs#590 p299.1 cells and repeats of failed `4309`/`4315`/`4317`; only `4350` (repeat of `4309`) is in the queue, no repeat of `4315`/`4317` is queued. Released; `nice=0` on `4318`–`4324` and `4350`. At 02:58 JST `4311`–`4321` finished/failed, `4322` running, `4323`–`4324` and `4350` pending. |
| 3 | p233.2 | `4464`–`4493` (held) | colmat-rs#468 adoption pair (`64de0de3` baseline vs `da138124` candidate), target `householder_apply` plus tall guards. 4T/8T cells first: `4465` `4466` `4468` `4469` `4470`–`4487` `4489` `4490` `4492` `4493` (tall guard families `4470`–`4485`; the jobs form one `afterany` chain, so `4464` runs first until the chain is changed). |
| 4 | #470 | none in queue | colmat-rs#470 adoption cells; no job matching #470 was in the evo2 queue at staging, so nothing was held or released. |
| 5 | p310.2 | none in queue | p310.2 GEVD residual cells; no matching job was in the evo2 queue at staging, so nothing was held or released. |
| 6 | p281.5 | `4617` `4619` `4621` `4623` `4625` `4627` `4629` (held); `4607`–`4615` completed | colmat-rs#438 full-matmul before `7b9ad9af` / after `8b04bff6` on the evo2 small gemm grid. Not a p276.2 repeat: p276.2 has only the before revision `7b9ad9af` at earlier harness revisions (`b21e217b`, `ddb251af`, `ab39658f`, `06905cbf` per cell), while p281.5 adds the after revision at harness `8237bb82`. |
| 7 | p281.6 | `10946`–`10967` (one `afterany` chain, nice 15500, 00:55:00) | colmat-rs#438 quiet-host evo2 acceptance row before `7b9ad9af145a9ee61eff22def10fdc9453562398` / after `ab8af9df84e730a7fffcbe39fb53e5db096a528d` on the gemm grid: 12 small (`colmat-kernels`) and 9 large (`colmat-kernels-large`, `gemm-large`) cells; results in `~/work/p281.6/`; submitted 2027-01-01T23:19:44Z behind the jobs already queued. |
| 8 | hh143 | `4633`–`4696` (held) | tlinalg-rs#143 control/blocked/recursive/coarse cells; last in the order. |

Staging read-back at 2026-12-27 02:58 JST: `4633`–`4696`, `4464`–`4493`, and `4617` `4619` `4621`
`4623` `4625` `4627` `4629` are `JobHeldUser`; `4630` is pending (Resources, not held); `4615` completed;
`4318`–`4321` completed, `4322` running, and `4323`–`4324` and `4350` pending with `nice=0`;
`scontrol top` on a p233.2 guard id (`4470`) was refused with `Access/permission denied` for this slot.

# p465.3 / p1180.1: short-section probe (threadteam-rs#159) on evo2

One class A exclusive perf Slurm job on evo2 (`A-p465.3-sections`, 00:20:00,
nice 12000, `--exclusive -c 16`) runs the `sections_probe` example of two
colmat-rs bisect branches that differ only in the pinned threadteam revision:

| arm | colmat-rs branch | commit | threadteam rev | colmat | Cargo.lock sha256 | binary sha256 |
|---|---|---|---|---|---|---|
| `165e24d` | `bisect/531-tt-165e24d-sections` | `0761e7504ad588a98d77e60ebe844f7f419a5c48` | `165e24df64b9bab285c895e3993259a86a2d5818` (0.7.3, two levels from 12T) | 0.37.0 | `8d379fb150a20a2415f98747ec5cff7622a8f8f86f44477dd31c185043bf81f0` | `74316c7f9bc7315fc7e5a5d26020786ff8431a2dca33ef4d8d6152614d43661f` |
| `1454351` | `bisect/531-tt-1454351-sections` | `94422807222389fea929687b57c66f6188c01114` | `14543514857f2d55d689d96cdd2521e51ff0ad5d` (0.7.3, all flat) | 0.37.0 | `c3ec1865bfc5961660a2ebd8a0d3fcb51781ba04f547dbdfbe06feb7c2d2c0ae` | `7442a9d07eb52218ae4336472b9cc161d310e53927b5ae64204cfc9db9ed57dd` |

Build (on the evo worker host, rustc/cargo 1.99.0, per branch, target directory
inside the worker slot):

```sh
cargo build --release --locked -p colmat --example sections_probe
```

The binaries are staged under `binaries/`; the job verifies their sha256
against `arms.tsv` before measuring. `binaries.sha256` and `locks.tsv` carry the
same values.

The job runs nine process sets alternating the two branches (`165e24d 1454351`
on odd sets, `1454351 165e24d` on even sets). Each process set runs both
`--threads 12` pinned with `taskset -c 0-11` and `--threads 16` pinned with
`taskset -c 0-15`. The probe prints `cpus threads=…` with one CPU per
participant; `check_cpus.py` requires exactly 12 (for 12T) or 16 (for 16T)
distinct CPUs equal to the pinned mask. A repeated CPU means oversubscription
and that invocation is recorded as `discard` (the job exits non-zero if any
invocation is discarded). Each invocation's output is stored as
`results/<arm>/set<1..9>-threads<12|16>.txt` and summarized in
`results/runs-<job id>.tsv`. The probe emits `sections kind=empty|dot1024|trsm32|lib_trsm
threads=… median_us=… p10_us=… p90_us=… min_us=…` lines plus the `routes` line.

Local 12T check on the evo worker (pinned `taskset -c 0-11`, one invocation per
branch) returned `rc=0` with `cpus threads=12 0,1,2,3,4,5,6,7,8,9,10,11` and
all four section kinds; the 16T path is exercised only on evo2 by the job.

## Jobs

| job | time limit | nice | state |
|---|---:|---|---|
| (pending) | 00:20:00 | 12000 | prepared, not yet submitted: evo2 job 11547 (16T GEMM) was RUNNING at the queue check, so ssh to evo2 is forbidden until it finishes |

Submit:

```sh
cd ~/work/p465.3-colmat531-sections
bash submit_p465_3_sections.sh --work-root ~/work/p465.3-colmat531-sections --submit
```

The work folder on evo2 is `~/work/p465.3-colmat531-sections/` with `binaries/`,
`harness` (symlink to the shared evo2 harness for `scripts/evo2/common.sh` and
the idle gate), `arms.tsv`, `locks.tsv`, `binaries.sha256`, `check_cpus.py`,
`run.sbatch`, `submit_p465_3_sections.sh`, `results/`, `logs/`, `README.md`.

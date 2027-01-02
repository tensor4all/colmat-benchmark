# p465.3 / p1180.1: flat vs two-level GEMM grid at 12T and 16T (evo2)

Two exclusive perf Slurm jobs on evo2 (`evo2-zen5-16c-smt-off`, 16 CPUs, SMT off,
boost 0, governor performance), each `--exclusive -c 16`, 00:45:00, nice 14500:
the 16T group (`A-p465.3-2level-16t`, cells `mid-384-c64-16`, `mid-768-f64-16`,
`cube-1024-f64-16`) and the 12T group (`A-p465.3-2level-12t`, cells
`mid-384-c64-12`, `mid-768-f64-12`, `cube-1024-f64-12`). Each cell covers both
orders c and f. Two arms: `1454351` (colmat-rs `30a3836e`, threadteam 0.7.3 flat)
and `165e24d` (colmat-rs `835ada38`, threadteam 0.7.3 two levels). Three rounds
alternate `1454351 165e24d / 165e24d 1454351 / 1454351 165e24d`, each with
`--aa 3`, so nine process sets per arm per cell. Each arm-round records the three
declared engines (`colmat`, `faer`, `lapack-mkl`).

The 12T cells declare the explicit 12-CPU set `0-11` (8 + 4 cores of the two
8-CPU L3 domains), the same for both arms; the 16T cells use `0-15`. The harness
profile declares `12T: measured 0-11, observer ""` and both colmat-kernels suites
declare `cpu_sets` `0-11` for 12T, so `pinned.sh` launches the 12T row as
`srun --cpus-per-task=12` (observed CPUs `0-11`) and fbench's vendor placement
check sees exactly 12 distinct CPUs for the MKL child.

Because `0-11` touches both L3 domains, no CPU lies outside the measured domains
(`observer_cpus` is empty), so the 12T row is unobserved exactly like 16T. The
pinned toolkit's `unobserved_rows` only recognizes rows whose measured set
contains every online CPU; on 16-CPU evo2 a `0-11` row would therefore be
refused before measuring. The probe-owned `record_run_p465.py` wrapper extends
that check only for profile rows with `observer: ""` when no free observer CPU
exists (it keeps the toolkit clean at `764e6654` and every other refusal
unchanged); see its docstring.

Harness commit `4b94f90e54561015f46a6ee4e0dac2b56833967b` is the pinned harness
`8237bb8201f196ad799a0f0598a8930057ef8da7` plus one local declaration commit
(`harness-12t.patch`): the 12T row `0-11` / observer `""` in `profiles.yaml` and
`cpu_sets` `0-11` in both colmat-kernels suites. Toolkit
`764e66540baf6577ccf2da340e620173637961b9`, upstream faer
`0539947ffb757a739d7e703a7d2fa0c792a909c1`, vendor MKL.

`165e24d` fbench was built on the evo worker host with rustc/cargo 1.99.0 and
the same recipe as the other arms (mkl vendor, profile `evo2-zen5-16c-smt-off`,
`CARGO_BUILD_JOBS=4`); the evo-worker build sha256 values are in
`binaries.sha256` and the arm `Cargo.lock` sha256 values in `locks.tsv`. The
evo2 jobs rebuild both arm binaries with their own rustc/cargo 1.100.0 and record
the measured sha256 in each `run.yaml`.

Rehearsal on the evo worker host (12 CPUs, pinned `0-11`):

```sh
cd <rehearsal-dir>
taskset -c 0-11 P465_WORK_ROOT=$PWD P465_REHEARSE=1 bash run.sbatch rehearse mid-384-c64-12 1
```

Both arms returned rc=0 with observed CPUs `0-11`, 18 rows per arm-round and all
three engines; the rehearsal results are not measurements and are not committed.

Harvest (both jobs must finish; `jobs.tsv` maps each cell to its job id):

```sh
cd ~/work/p465.3-colmat531-2level
python3 harvest.py --work-root . --out harvest
```

`harvest.py` is the p465.3 strict harvester with base arm `1454351` and harness
pin `4b94f90e...`; it writes `rows.tsv` and `case-ratios.tsv` with the ratio
`165e24d vs 1454351`. In `rows.tsv`, `colmat_ms` and `faer_ms` are the c+f sum
per process set, taken as the median over the nine process sets.

## Jobs

| cells | job | time limit | nice | state |
|---|---:|---|---|---|
| all six | 11542 | 00:45:00 | 14500 | FAILED before measuring: 12T `lapack-mkl` row refused (`vendor placement needs 12 distinct CPUs, got [0..15]`); no 16T cell ran |
| all six | 11544 | 00:45:00 | 14500 | cancelled while PENDING (superseded by the explicit 12T `0-11` correction) |
| 16T group | 11547 | 00:45:00 | 14500 | submitted, harness `4b94f90e`; RUNNING at the single post-submission queue check |
| 12T group | 11548 | 00:45:00 | 14500 | submitted, harness `4b94f90e` |

11542 was submitted at 2027-01-02T19:07:21Z from
`~/work/p465.3-colmat531-2level` and failed at 2027-01-02T19:10:59Z in its first
arm-round (`1454351` round 1, `mid-384-c64-12`), so no 16T cell ran and both
groups are new jobs. Its partial evidence is kept on evo2 as
`failed-11542-results/` and `jobs-11542.tsv`. Job 11544 was submitted at
2027-01-02T19:20:36Z and cancelled while PENDING; its table is `jobs-11544.tsv`.
Jobs 11547 (16T group, `A-p465.3-2level-16t`) and 11548 (12T group,
`A-p465.3-2level-12t`) were submitted from `~/work/p465.3-colmat531-2level`
with harness `4b94f90e`. At the single post-submission queue check 11547 was
RUNNING; the queue was not polled further.

The submit script runs the recorder's own clean-source check on the toolkit and
harness copies before `sbatch`:

```sh
PYTHONPATH="$TOOLKIT" P465_HARNESS="$HARNESS" P465_TOOLKIT="$TOOLKIT" python3 -c 'import os,pathlib,sys; from campaign_toolkit import record_run as r, descriptor; d=descriptor.set_root(pathlib.Path(os.environ["P465_HARNESS"])); tk=r.toolkit_identity(pathlib.Path(os.environ["P465_TOOLKIT"])); h={"commit": r.git(d.root,"rev-parse","HEAD"), **r.harness_source_state(d)}; bad=tk["dirty"] or h["dirty"]; print("ERROR: v2 requires clean, committed toolkit and harness source" if bad else "source check ok: toolkit=%s harness=%s" % (tk["commit"], h["commit"])); sys.exit(1 if bad else 0)' || exit 1
```

Output before submitting:

```
source check ok: toolkit=764e66540baf6577ccf2da340e620173637961b9 harness=4b94f90e54561015f46a6ee4e0dac2b56833967b
```

# p465.1: colmat-rs#531 16T GEMM bisection across 0.35.0, 0.36.0, 0.37.0 and main+threadteam main

Four colmat-rs arms on evo2 (`evo2-zen5-16c-smt-off`, 16 CPUs, SMT off, boost 0,
governor performance, 3.0 GHz cap), four cells at 16 threads (`mid-384-c64`,
`mid-768-f64`, `cube-1024-f64`, and the cancelled `tall-4096x240x16`, which
`cube-1024-f64` replaces), one exclusive `perf` Slurm job per cell. Each job measures all four arms alternating
`a b c d / d c b a / a b c d` (three arm-rounds, each with `--aa 3` process
sets, so nine process sets per arm per cell), vendor arm MKL, upstream faer
`0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`), harness
`8237bb8201f196ad799a0f0598a8930057ef8da7`, campaign-toolkit
`764e66540baf6577ccf2da340e620173637961b9`.

## Arms

| arm | colmat-rs commit | version | threadteam | t4a-gemm | t4a-private-gemm-x86 |
|---|---|---|---|---|---|
| a | `7b9ad9af145a9ee61eff22def10fdc9453562398` | 0.35.0 | 0.6.1 (crates.io) | 0.20.1 (crates.io) | 0.1.30 |
| b | `17e016a12fdee72c7e118c154890317147587075` | 0.36.0 | 0.6.1 (crates.io) | 0.20.1 (crates.io) | 0.1.30 |
| c | `ab8af9df84e730a7fffcbe39fb53e5db096a528d` | 0.37.0 | 0.7.3 (crates.io) | 0.22.0 (`6ce0eafc300746cdc75ce7e5da167605715491fd`) | 0.1.33 |
| d | `d7a2df872abf0ea47468b1122e4ddd1b87609f47` (parent `1e5771e63b0e86a581743ff19c12836ff6454781`) | main (0.37.0) | 0.7.6 (`cc9a71b71a37293b4fe672286e2b1e0cb8141096`, git rev) | 0.22.0 (`6ce0eafc300746cdc75ce7e5da167605715491fd`) | 0.1.33 |

- 0.36.0 is tag `v0.36.0` = `17e016a12fdee72c7e118c154890317147587075`.
- 0.37.0 pin is `ab8af9df84e730a7fffcbe39fb53e5db096a528d` (the p281.6 pin; the
  `v0.37.0` tag is `c9ed26208a4e87d12a0484ddf15a4975c38f4d78`, earlier).
- Arm d is colmat-rs main `1e5771e63b0e86a581743ff19c12836ff6454781` with
  `faer/Cargo.toml`'s `threadteam` dependency changed to the git rev
  `cc9a71b71a37293b4fe672286e2b1e0cb8141096` (threadteam 0.7.6, "pin once per
  Team", threadteam-rs#157) and `Cargo.lock` updated to 0.7.6. Because the
  recorder's v2 check requires clean committed library checkouts, the patch is a
  deterministic local commit on top of main:
  `d7a2df872abf0ea47468b1122e4ddd1b87609f47` (parent
  `1e5771e63b0e86a581743ff19c12836ff6454781`, fixed author/committer and date;
  only `faer/Cargo.toml` and `Cargo.lock` changed). run.yaml records
  `library.commit = d7a2df87...`, `dirty = false`. No extra arm is needed: both
  0.7.3 and 0.7.6 are 0.7.x, no 0.8 pin is involved.
- a and b pin identical dependencies; the only difference between them is colmat
  0.36.0's own code. c adds threadteam 0.7.3, t4a-gemm 0.22.0 and
  t4a-private-gemm-x86 0.1.33. d changes only threadteam to 0.7.6.

## Cells

`cells.tsv` lists the three active jobs. Each selects exact harness cells (16
threads, both orders; tall covers both f64 and c64):

- `mid-384-c64`: `gemm-mid/gemm/384x384x384/c64/{c,f}/16`
- `mid-768-f64`: `gemm-mid/gemm/768x768x768/f64/{c,f}/16`
- `cube-1024-f64`: `gemm-large/gemm/1024x1024x1024/f64/{c,f}/16`
  (suite `colmat-kernels-large`; replaces the cancelled tall cell)
- `tall-4096x240x16` (cancelled; kept in `run.sbatch` for reproducing job
  11269): `gemm-tall/gemm/4096x16x240/{f64,c64}/{c,f}/16`
  (the suite declares gemm shapes as `MxKxN`, so `4096x16x240` is the CSV
  `m=4096, n=240, k=16` case).

## Method

One cell = one exclusive `perf` Slurm job, job name `A-p465.1-<cell>`, submitted
from `~/work/p465.1-colmat531` as one `afterany` chain in `cells.tsv` order.
Each arm-round invokes the probe wrapper `record_run_p465.py` (the rehearsal
invokes `rehearse_record.py`), which loads `harness/scripts/record_run.py`, with
`--reps 5 --aa 3 --prime-ms 250 --no-publish --allow-local-commits` and repeated
`--cells` selectors. `--aa 3` is the recorder's v2 minimum (3 engines: colmat, faer,
lapack-mkl); three arm-rounds give nine process sets per arm and the harvest
takes the median over all process sets. Power state and the idle gate are
checked around every arm-round. Time limits/nice in `cells.tsv`: the first cell
`mid-384-c64` gets 00:20:00 / nice 12000 because it builds all four arm binaries
in its allocation; `mid-768-f64` gets 00:10:00 / nice 11000,
`tall-4096x240x16` 00:15:00 / nice 11500 and `cube-1024-f64` 00:20:00 / nice
12000 (all by the formula 10000 + 100 x minutes).

## Dry run on evo

`rehearse_record.py` runs the real record path on the evo worker host with the
host/placement/boost/observer guards bypassed; the allocation judge runs
against the rehearsal's 8T CPU set so the affinity check is exercised end to
end. The evo worker has an 8-CPU allocation and MKL clamps a 16T row to the 12
online CPUs ("mkl reports mkl:12, but this row declares 16 threads"), so the
rehearsal runs the three original cells' shapes/dtypes/orders in that 8-CPU
allocation, one invocation round (a b c d, `--aa 3`) per kind, on all four arms.
Before the affinity fix
all twelve record directories were written and validated (`run.yaml` ok,
`allocation_ok=False` by design on the shared worker, `frequency_ok=True`);
mid-384-c64 one round took ~9 min including all four arm builds. After the fix
one rehearsal of `mid-384-c64` (rounds=1, four arms) passed end to end with
`run.yaml` ok, `allocation_ok=True`, `cells=4` (the verify CSV sidecar is now
consolidated too), `recorded=4-11`, `matches_declaration=True`,
`frequency_ok=True`. The replacement cell `cube-1024-f64` was rehearsed the same
way (`P465_REHEARSE=1 bash run.sbatch rehearse cube-1024-f64 1`): all four arms
returned rc=0 and each `run.yaml` was ok with `allocation_ok=True`, `cells=4`,
`recorded=4-11`, `matches_declaration=True`, `frequency_ok=True` (below-floor
samples on the boost-on shared worker were recorded without failing). The evo
rehearsal results are not measurements and are not committed.

## Jobs

The first chain (submitted 2027-01-02T13:42:27Z, `sbatch --test-only` 11258-11260)
failed at the first arm of every cell with `16T: 1 of 4 cells reported no
Cpus_allowed_list`; its results are kept in `results-failed-11261-11263/` and
job table in `jobs-11261-11263.tsv` for the diagnosis:

| cell | job | dependency | time limit | nice |
|---|---:|---|---|---|
| `mid-384-c64` | 11261 | none | 00:20:00 | 12000 |
| `mid-768-f64` | 11262 | afterany:11261 | 00:10:00 | 11000 |
| `tall-4096x240x16` | 11263 | afterany:11262 | 00:15:00 | 11500 |

The three cells were resubmitted after the fix on 2027-01-02T14:37:33Z into a
fresh `results/` folder (same cells, limits and nice values) as one `afterany`
chain; `sbatch --test-only` passed for 11264-11266:

| cell | job | dependency | time limit | nice |
|---|---:|---|---|---|
| `mid-384-c64` | 11267 | none | 00:20:00 | 12000 |
| `mid-768-f64` | 11268 | afterany:11267 | 00:10:00 | 11000 |
| `tall-4096x240x16` | 11269 | afterany:11268 | 00:15:00 | 11500 |

At the single post-submission check 11267 was PENDING (Resources), with 11268
and 11269 PENDING (Dependency).

The tall 4096x240x16 16T cell was cancelled on the owner's word (not a
regression; the owner's error) and replaced by `cube-1024-f64` 16T. Job 11269
had already completed (exit 0) when the cancellation arrived, so no `scancel`
was issued; its harvest row is kept as a record. Jobs 11267 and 11268 also
completed (exit 0) and were harvested with `python3 harvest.py --work-root . --out
harvest`.

The replacement cell `cube-1024-f64` was submitted on its own after that
harvest, from `~/work/p465.1-colmat531` with no dependency (11268 had already
completed):

| cell | job | dependency | time limit | nice |
|---|---:|---|---|---|
| `cube-1024-f64` | 11276 | none | 00:20:00 | 12000 |

At the single post-submission check 11276 was PENDING (Resources); it completed
exit 0 (00:07:43 run time) and was harvested into the same `harvest/`
directory. Its sanitized log is `logs/cube-1024-f64-11276.out` and the four arm
binary sha256 values are in `binaries.sha256`.

## Staging and submission on evo2

Results root on evo2: `~/work/p465.1-colmat531/` (`harness/`, `toolkit/`,
`a/`, `b/`, `c/`, `d/`, `upstream/`, `results/`, `logs/`, `cells.tsv`,
`jobs.tsv`, `run.sbatch`, `submit_p465_1.sh`, `harvest.py`,
`record_run_p465.py`, `rehearse_record.py`, `README.md`, plus the preserved
`results-failed-11261-11263/` and `jobs-11261-11263.tsv`).
The job script begins with `cd "$SLURM_SUBMIT_DIR"` and is submitted from that
folder.

```sh
cd ~/work/p465.1-colmat531
bash submit_p465_1.sh --work-root ~/work/p465.1-colmat531 --dry-run
bash submit_p465_1.sh --work-root ~/work/p465.1-colmat531 --submit
```

## Harvest

After the jobs finish:

```sh
cd ~/work/p465.1-colmat531
python3 harvest.py --work-root . --out harvest
```

`harvest.py` is strict: it exits non-zero on missing metadata, a revision/dirty
or failed_cells mismatch against the probe pins, a missing arm or round, a
non-ok timing row, zero frequency samples, or a sampled CPU set that differs
from the declared set. It writes `rows.tsv` (one row per cell: per-arm round and
sample counts, active MHz median, colmat and faer round-total medians, b/a, c/a,
d/a, c/b, d/c ratios, per-arm observed CPU sets, per-arm `not_sampled` sidecar
counts, `affinity_status`, and per-arm/total frequency samples below the
2.85 GHz floor) and `case-ratios.tsv` (per-case per-engine medians for all four
arms). A timing CSV with no `<csv>.affinity` sidecar is recorded as
`not_sampled` (distinct from `ok` and from a mismatch), never as a silent `ok`.

`harvest.py` iterates the active cells in `cells.tsv` only and has no extra-cell
option, so the tall record row from job 11269 was carried over from the
previous harvest: after running the command above for the three active cells,
the `tall-4096x240x16` row of `rows.tsv` and its 12 `case-ratios.tsv` rows were
appended unchanged from the prior harvest (both files are committed here).

Harvest results (`rows.tsv`, medians over nine process sets per arm; all cells
have `affinity_status=ok`, `allocation_ok=True`, `frequency_ok=True`, and both
orders plus all three engines in `case-ratios.tsv`):

| cell | job | a ms | b ms | c ms | d ms | b/a | c/a | d/a | c/b | d/c | below floor |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `mid-384-c64` | 11267 | 1.139104 | 1.138414 | 1.313628 | 1.315038 | -0.06 % | +15.32 % | +15.44 % | +15.39 % | +0.11 % | 0 |
| `mid-768-f64` | 11268 | 2.375594 | 2.382154 | 2.701715 | 2.742702 | +0.28 % | +13.73 % | +15.45 % | +13.41 % | +1.52 % | 1 (c) |
| `cube-1024-f64` | 11276 | 4.666471 | 4.667257 | 4.914438 | 4.911442 | +0.02 % | +5.31 % | +5.25 % | +5.30 % | -0.06 % | 11 (a 3, b 1, c 3, d 4) |
| `tall-4096x240x16` (record) | 11269 | 0.431188 | 0.429656 | 0.435868 | 0.431798 | -0.36 % | +1.09 % | +0.14 % | +1.45 % | -0.93 % | 13 (a 4, b 2, c 2, d 5) |

All four cells show b/a within ±0.4 % (0.35.0 and 0.36.0 are indistinguishable),
while c and d both regress against a on the mid cells (+13 to +15 %) and on the
1024 cube (+5.3 %); d/c stays within ±1.6 %. The cube's c64/f64 per-case ratios
(colmat, both orders) are b/a -0.33 to +0.16 %, c/a +5.50 to +5.85 %, d/a
+5.22 to +6.08 %, c/b +5.68 to +5.85 %, d/c -0.27 to +0.22 %; faer and
lapack-mkl stay within ±3.5 % across arms.

## Affinity check fix (probe-owned)

The check that failed jobs 11261-11263 lives upstream in campaign-toolkit
(`campaign_toolkit/record_run.py` and `campaign_toolkit/allocation.py`,
pinned at `764e66540baf6577ccf2da340e620173637961b9`), not in the probe/harness
copies. Upstream v2 appends the verify CSV to `cell_csvs`, so `allocation.judge`
counts it as a measured cell, but the verify merge path never calls
`_consolidate_sidecars()`: the verify CSV is the one of four cells with no
`<csv>.affinity` sidecar (the hidden `.verify-*.part0.csv.affinity` written by
the driver is present and says `0-15`). `record_run_p465.py` is the probe-owned
wrapper used by `run.sbatch` for real jobs (and imported by
`rehearse_record.py`): it consolidates sidecars for every merged CSV and falls
back to the hidden part sidecar if needed, keeping the check fully active (a
differing sampled set still fails). The minimal upstream fix is to call
`_consolidate_sidecars(part_paths, csv_path)` after `_merge_csv_parts()` in the
verify merge branch of `record_run.py` (or to leave the verify CSV out of
`cell_csvs`), and to distinguish a missing sidecar as `not_sampled` in the
manifest schema/judge instead of a problem. Upstream issue: `campaign-toolkit#252`.

## Core branch bisection (branch `rows/p465.1-branches`)

This follow-up replaces the local-pin R1-R3 arms of PR #458 with the three
core candidate branches on `tensor4all/colmat-rs`, all cut from the `v0.37.0`
tag `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` (base), each with one suspect
pinned back to its 0.36.0 version. The controls are unchanged: `b` = colmat
0.36.0 `17e016a12fdee72c7e118c154890317147587075`, `c` = colmat 0.37.0 pin
`ab8af9df84e730a7fffcbe39fb53e5db096a528d` (the p281.6 pin; the `v0.37.0` tag
`c9ed26208a4e87d12a0484ddf15a4975c38f4d78` is earlier, and the core branches'
base is that tag, so `c` additionally carries the later 0.22.0 `t4a-gemm`
git pin `6ce0eafc300746cdc75ce7e5da167605715491fd`). All commits in
`arms.tsv` are full 40-hex SHAs and every arm checkout is clean
(`dirty = false`).

| arm | colmat base | commit | dependency change | compile |
|---|---|---|---|---|
| b | `17e016a1` | `17e016a1` | 0.36.0 control | ok |
| c | `ab8af9df` | `ab8af9df` | 0.37.0 control pin | ok |
| r1 | `c9ed2620` | `72b1f091` | `bisect/531-r1-threadteam-061`: `threadteam =0.6.1` in `faer/Cargo.toml` and `faer-ffi/Cargo.toml`; `Cargo.lock` 0.6.1 | ok |
| r2 | `c9ed2620` | `d8d69495` | `bisect/531-r2-t4a-gemm-0201`: `t4a-gemm =0.20.1`, `t4a-gemm-common =0.20.4`; gates `mixed_matmul` behind `mixed-gemm`; `Cargo.lock` 0.20.1 / 0.20.4 | ok |
| r3 | `c9ed2620` | `7c6fd3c0` | `bisect/531-r3-private-gemm-0130`: `t4a-private-gemm-x86 =0.1.30`, `bench-internals` drops the optional dep feature; `Cargo.lock` 0.1.30 | cargo build ok on evo, FAILED in the probe harness: `fbench` pins `t4a-private-gemm-x86 =0.1.33`, conflicting with r3's `=0.1.30`; `active=no` |
| r2-local | `ab8af9df` | `8cc6f446` | old local-pin t4a-gemm 0.20.1 / gemm-common 0.20.1, deactivated (`active=no`), superseded by r2 | FAILED: unresolved import `gemm::MixedRealGemmToF64`; missing `gemm_mixed`, `gemm_mixed_c64_scratch`, `gemm_mixed_c64_with_stack` |
| r3-local | `ab8af9df` | `ae9118e1` | old local-pin t4a-private-gemm-x86 0.1.30 without the feature, deactivated (`active=no`), superseded by r3 | FAILED: cannot find `private_gemm_x86::bench_internals::cache_elems` |

The `r1` arm name is reused for the core branch `72b1f091` and replaces the
local-pin `r1` `92851c69c55ac4ccb843e21ccefff5f808fc86ad` (same dependency
change on `ab8af9df`), which the earlier `rows/p465.1-r1r3-deps` run measured
on jobs 11280-11282: `r1/b` -0.10 % / +0.04 % / -0.08 % on `mid-768-f64` /
`mid-384-c64` / `cube-1024-f64`, removing the 0.37.0 regression. The old
local-pin `r2` and `r3` compile failures are kept as inactive rows
`r2-local` / `r3-local` (`active=no`). All three core branches build standalone on the evo worker host with
`cargo build --release` (rustc 1.96.0 from `rust-toolchain.toml`): r1 1m25s,
r2 1m31s, r3 1m57s. In the probe harness, however, r3 cannot be built: the
pinned harness `fbench/Cargo.toml` declares `t4a-private-gemm-x86 =0.1.33`
directly, which conflicts with r3's `=0.1.30` (the rehearsal fails in
`build_for_faer_rev.sh` with `failed to select a version for
t4a-private-gemm-x86`). r3 is therefore recorded with `active=no` and the
probe runs `b, c, r1, r2`; the other two core branches r1 and r2 build and
rehearse cleanly.

`run.sbatch` reads the four active arms (`b, c, r1, r2`) from `arms.tsv`
and alternates forward / reverse / forward (`b c r1 r2`, `r2 r1 c b`,
`b c r1 r2`), three arm-rounds with `--aa 3` process sets each (nine
process sets per arm per cell). `harvest.py` reads the same `arms.tsv` and
writes per-arm pins, medians, ratios to the `b` and `c` controls, CPU sets,
`not_sampled` and below-floor counts, and per-case ratios; sub-2.85 GHz
samples stay visible and no check is disabled.

Results root on evo2: `~/work/p465.1-colmat531-branches/` (fresh `results/`,
`logs/`, `jobs.tsv`, `harness/`, `toolkit/`, `upstream/`, `b/`, `c/`, `r1/`,
`r2/`, `r3/`, plus the probe scripts). The three cells and limits are unchanged
(`mid-384-c64` 00:20:00 / nice 12000, `mid-768-f64` 00:10:00 / nice 11000,
`cube-1024-f64` 00:20:00 / nice 12000), each one exclusive `perf` job named
`A-p465.1-<cell>` with `--mem=29000M`. The rehearsal on evo (`P465_REHEARSE=1
P465_WORK_ROOT=... bash run.sbatch rehearse mid-384-c64 1`) passed for b, c,
r1 and r2 (`run.yaml` ok, `matches_declaration=true`); r3 failed at the
harness build as recorded above. Jobs submitted 2027-01-02T17:34:02Z from
`~/work/p465.1-colmat531-branches` with no dependency (11282 had completed):

| cell | job | dependency | time limit | nice |
|---|---:|---|---|---|
| `mid-384-c64` | 11532 | none | 00:20:00 | 12000 |
| `mid-768-f64` | 11533 | afterany:11532 | 00:10:00 | 11000 |
| `cube-1024-f64` | 11534 | afterany:11533 | 00:20:00 | 12000 |

At the single post-submission check 11532 was PENDING (Resources), and 11533
and 11534 were PENDING (Dependency); their harvest is still to be recorded.

```sh
cd ~/work/p465.1-colmat531-branches
bash submit_p465_1.sh --work-root ~/work/p465.1-colmat531-branches --dry-run
bash submit_p465_1.sh --work-root ~/work/p465.1-colmat531-branches --submit
```

Harvest after the three jobs finish:

```sh
cd ~/work/p465.1-colmat531-branches
python3 harvest.py --work-root . --out harvest
```

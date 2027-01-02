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
end. The evo worker has 8 allocated CPUs and MKL clamps a 16T row to the 12
online CPUs ("mkl reports mkl:12, but this row declares 16 threads"), so the
rehearsal measures the same three shapes/dtypes/orders at 8T, one invocation
round (a b c d, `--aa 3`) per kind, on all four arms. Before the affinity fix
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

At the single post-submission check 11276 was PENDING (Resources).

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

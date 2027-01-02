# p454.6: colmat-rs#530 tridiagonal reduction and eigenvalues (evo2)

Before = `1e5771e63b0e86a581743ff19c12836ff6454781` (merge-base of colmat-rs `main` and PR #530).
After  = `a5a58fdc059143cc5fc64716150ed733facbaa65` (PR #530 head named by the owner order).

Not covered: the colmat-rs#530 PR head has since advanced to
`b9e01e0ddd39f78ff1c6b532e1184f7b947d0533`, which was not measured here. Upstream faer
is not linked: the probe measures the colmat revision only.

## Probe

`probe/main.rs` is a standalone colmat probe (no fbench/toolkit suite) that times:

- `tridiag`: `linalg::evd::tridiag::tridiag_in_place` on a Hermitian matrix,
  scratch from `tridiag_in_place_scratch`, `householder` at `recommended_block_size`;
- `evd`: `linalg::evd::self_adjoint_evd` with `ComputeEigenvectors::Yes`,
  scratch from `self_adjoint_evd_scratch`.

Each invocation primes for 250 ms, times `reps` calls (restoring the input outside
the clock), and records host, host nproc, allowed CPUs, MHz before/after/min/max,
ISA, scratch bytes, samples, and the residual per row:

- `evd`: `max |A V - V diag(w)| / (eps * n * max |A|)` (the PR's residual probe);
- `tridiag`: `max |A Q - Q T| / (eps * n * max |A|)`, with `T` the tridiagonal
  factor stored in `A` and `Q` formed from the stored Householder sequence.

Cells: `op` in {tridiag, evd} x `dtype` in {f64, c64} x `n` in
{64, 128, 256, 512, 1024, 2048, 4096} x `threads` in {1, 4, 8, 16} = 112 cells.
Each cell is measured in three ABBA rounds per arm (`before, after, after, before,
before, after`), 6 rows per cell (672 rows total). Reps are 5 for n <= 1024, 2 for
n = 2048 and 1 for n = 4096. Plain thread environment (ambient thread variables unset).

Host/profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16,
boost off, governor performance, 3.0 GHz cap, partition `perf`, `--exclusive -c 16
-N 1 -n 1`. 1/4/8T are pinned to 0 / 0-3 / 0-7 with observer CPUs 8-15; 16T runs on
0-15. Power is checked before and after each arm-round and at job end; a 3 s idle gate
runs before each arm-round.

## Jobs

Class A (`--nice = 10000 + 100 * minutes`, name prefix `A-p454.6-530-`), all on
`perf` with `--exclusive`. Build gates every cell job with `afterok`; cell jobs
are chained `afterany` in the order of `submit.py` (pilot cells n=64..256 at 1T
and 4T first, then the rest). `n=4096 c64` tridiagonal and evd cells are separate
jobs because the 1T cells exceed 10 minutes each.

All 19 jobs (11167-11185) are COMPLETED with exit code 0:0; see [jobs.tsv](jobs.tsv)
for state, exit code, runtime, times, nice, node, CPUs and dependencies. Logs are in
`logs/` (sanitized: work-directory prefixes replaced by `$WORK` / `$SLOT`).

## Results

Harvest: `harvest.py` produced [rows.tsv](rows.tsv) (672 rows = 112 cells x 6),
[summary.tsv](summary.tsv) (112 cells) and [summary.json](summary.json), with
`missing=[]`. All 672 rows report host EVO-X2 and nproc 16; allowed CPU sets are
`0`, `0-3`, `0-7`, `0-15` as expected.

### after/before median ratio (> 1 means after is slower)

#### tridiag f64

| n | 1T | 4T | 8T | 16T |
|---:|---:|---:|---:|---:|
| 64 | 1.0041 | 0.9989 | 0.9916 | 0.9974 |
| 128 | 0.9989 | 1.0075 | 1.0031 | 0.9992 |
| 256 | 1.0079 | 1.0011 | 0.9956 | 1.0182 |
| 512 | 0.9996 | 0.9995 | 0.9995 | 0.9945 |
| 1024 | 1.0192 | 1.0070 | 1.0352 | 1.0012 |
| 2048 | 1.0114 | 1.0103 | 1.0127 | 1.0469 |
| 4096 | 0.9839 | 0.9800 | 0.9709 | 0.8156 |

#### tridiag c64

| n | 1T | 4T | 8T | 16T |
|---:|---:|---:|---:|---:|
| 64 | 0.9925 | 1.0001 | 0.9975 | 0.9991 |
| 128 | 0.9980 | 0.9954 | 1.0044 | 0.9990 |
| 256 | 1.0089 | 1.0001 | 1.0032 | 1.0061 |
| 512 | 1.0015 | 1.0021 | 1.0083 | 0.9982 |
| 1024 | 0.9997 | 1.0047 | 1.0042 | 1.0074 |
| 2048 | 0.9969 | 1.0079 | 0.9863 | 0.9915 |
| 4096 | 0.9978 | 1.0030 | 0.9569 | 1.0529 |

#### evd f64

| n | 1T | 4T | 8T | 16T |
|---:|---:|---:|---:|---:|
| 64 | 0.9999 | 1.0022 | 0.9975 | 1.0056 |
| 128 | 0.9997 | 1.0047 | 1.0046 | 1.0098 |
| 256 | 1.0156 | 1.0066 | 1.0075 | 1.0100 |
| 512 | 1.0160 | 0.9949 | 1.0021 | 0.9995 |
| 1024 | 1.0031 | 1.0055 | 1.0072 | 1.0017 |
| 2048 | 1.0038 | 0.9970 | 0.9963 | 1.0119 |
| 4096 | 0.9925 | 0.9922 | 0.9912 | 1.0062 |

#### evd c64

| n | 1T | 4T | 8T | 16T |
|---:|---:|---:|---:|---:|
| 64 | 0.9977 | 0.9982 | 0.9978 | 0.9968 |
| 128 | 0.9982 | 1.0067 | 1.0018 | 1.0057 |
| 256 | 1.0011 | 1.0000 | 0.9977 | 0.9971 |
| 512 | 1.0020 | 1.0025 | 0.9969 | 1.0040 |
| 1024 | 0.9997 | 0.9988 | 1.0014 | 1.0191 |
| 2048 | 0.9959 | 0.9953 | 0.9963 | 0.9936 |
| 4096 | 0.9987 | 1.0090 | 0.9992 | 0.9927 |

### Cells slower than 3 % (after/before > 1.03)

| op | dtype | n | threads | before median (ns) | after median (ns) | after/before |
|---|---|---:|---:|---:|---:|---:|
| tridiag | c64 | 4096 | 16 | 1576334209 | 1659789570 | 1.0529 |
| tridiag | f64 | 2048 | 16 | 63430895.5 | 66408071.0 | 1.0469 |
| tridiag | f64 | 1024 | 8 | 12494921 | 12935028 | 1.0352 |

Fastest cells (after/before): `tridiag f64 n=4096 16T` 0.8156 (490835698 -> 400334367 ns),
`tridiag c64 n=4096 8T` 0.9569, `tridiag f64 n=4096 8T` 0.9709. All other cells are
within ±3 %; the evd arm shows no cell above 1.03 (largest 1.0191 at c64 n=1024 16T).

### Residuals and clock

- All 672 row residuals are finite; range 0.0100 to 0.2030 (min `evd c64 n=4096 8T`
  0.0100, max `evd c64 n=64 4T` 0.2030). The largest before/after residual in any
  cell is 0.2030, well below 1.
- Recorded `/proc/cpuinfo` MHz per row spans 2000.0-3024.0; many rows show a 2000.0
  reading on one side of the sample (idle-core reading), while power checks report
  boost off, governor performance and the 3.0 GHz cap at every check (127 before/after
  power checks ok, idle gate passed in every cell job, one cell needed attempt 2/3).

## Repeat with 7 launches

To check whether the 3-round tridiagonal outliers (`f64 n=4096 16T` at 0.8156 and
the three `> 1.03` cells) were persistent effects or 3-round sampling noise, job
`11200` (`A-p454.6-repeat-4cells`, `perf`, `--exclusive -c 16`, nice 12000,
`COMPLETED`, exit `0:0`, runtime `00:05:20`) repeated those four `tridiag` cells
with 7 alternating launches per arm (`before, after` x 7), reusing the verified
before/after probe binaries from job `11167`.

Harvest: `harvest_repeat.py` produced [repeat/rows.tsv](repeat/rows.tsv) (56 rows =
4 cells x 14), [repeat/summary.tsv](repeat/summary.tsv), and
[repeat/summary.json](repeat/summary.json) with `missing=[]` and `extra_cells=[]`.
Sanitized job logs are in `repeat/logs/` and job metadata in
[repeat/jobs.tsv](repeat/jobs.tsv).

| op | dtype | n | threads | n (launches / samples per arm) | before median (ns) | after median (ns) | after/before (pooled) | after/before (launch medians) | 3-round ratio | before residual | after residual |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tridiag | f64 | 1024 | 8 | 7 / 35 | 12434936 | 12948089 | 1.0413 | 1.0422 | 1.0352 | 0.0520 | 0.0520 |
| tridiag | f64 | 2048 | 16 | 7 / 14 | 63098190.5 | 64191021.0 | 1.0173 | 1.0186 | 1.0469 | 0.0314 | 0.0314 |
| tridiag | c64 | 4096 | 16 | 7 / 7 | 1514046532 | 1509010672 | 0.9967 | 0.9967 | 1.0529 | 0.0370 | 0.0370 |
| tridiag | f64 | 4096 | 16 | 7 / 7 | 398896116 | 402235285 | 1.0084 | 1.0084 | 0.8156 | 0.0214 | 0.0214 |

Conclusion: the 3-round outliers at `c64 n=4096 16T` (1.0529 -> 0.9967),
`f64 n=4096 16T` (0.8156 -> 1.0084), and `f64 n=2048 16T` (1.0469 -> 1.0173 pooled /
1.0186 launch-median) were 3-round sampling noise. Only `tridiag f64 n=1024 8T`
reproduces above 3% (1.0413 pooled / 1.0422 launch-median; after is slower in 7 of 7
paired launches, 12.4 -> 13.0 ms).

- Environment checks: all 56 rows report host `EVO-X2`, `nproc=16`, and expected
  allowed CPUs (`0-7` for 8T, `0-15` for 16T). All 56 residuals are finite
  (`0.0214` to `0.0520`, constant within each arm/cell). Recorded `/proc/cpuinfo`
  MHz spans `2000.0–3012.7` (same idle-core reading pattern as the main run);
  114/114 power checks report boost off, governor performance and 3.0 GHz cap, and
  56/56 idle gates passed (1 retry, attempt 2/3, on `f64 n=1024 8T` after launch 3).

## Commands (work folder on evo2: ~/work/p454.6-530-a5a58fdc)

```sh
python3 submit.py dry
python3 submit.py submit
python3 harvest.py
bash submit-repeat.sh
python3 harvest_repeat.py
```

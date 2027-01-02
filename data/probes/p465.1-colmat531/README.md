# p465.1: colmat-rs#531 16T GEMM bisection across 0.35.0, 0.36.0, 0.37.0 and main+threadteam main

Four colmat-rs arms on evo2 (`evo2-zen5-16c-smt-off`, 16 CPUs, SMT off, boost 0,
governor performance, 3.0 GHz cap), three cells at 16 threads, one exclusive
`perf` Slurm job per cell. Each job measures all four arms alternating
`a b c d / d c b a / a b c d` (three rounds, one process set per arm-round),
vendor arm MKL, upstream faer
`0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`), harness
`8237bb8201f196ad799a0f0598a8930057ef8da7`, campaign-toolkit
`764e66540baf6577ccf2da340e620173637961b9`.

## Arms

| arm | colmat-rs commit | version | threadteam | t4a-gemm | t4a-private-gemm-x86 |
|---|---|---|---|---|---|
| a | `7b9ad9af145a9ee61eff22def10fdc9453562398` | 0.35.0 | 0.6.1 (crates.io) | 0.20.1 (crates.io) | 0.1.30 |
| b | `17e016a12fdee72c7e118c154890317147587075` | 0.36.0 | 0.6.1 (crates.io) | 0.20.1 (crates.io) | 0.1.30 |
| c | `ab8af9df84e730a7fffcbe39fb53e5db096a528d` | 0.37.0 | 0.7.3 (crates.io) | 0.22.0 (`6ce0eafc300746cdc75ce7e5da167605715491fd`) | 0.1.33 |
| d | `1e5771e63b0e86a581743ff19c12836ff6454781` | main (0.37.0) | 0.7.6 (`cc9a71b71a37293b4fe672286e2b1e0cb8141096`, git rev) | 0.22.0 (`6ce0eafc300746cdc75ce7e5da167605715491fd`) | 0.1.33 |

- 0.36.0 is tag `v0.36.0` = `17e016a12fdee72c7e118c154890317147587075`.
- 0.37.0 pin is `ab8af9df84e730a7fffcbe39fb53e5db096a528d` (the p281.6 pin; the
  `v0.37.0` tag is `c9ed26208a4e87d12a0484ddf15a4975c38f4d78`, earlier).
- Arm d is colmat-rs main `1e5771e63b0e86a581743ff19c12836ff6454781` with
  `faer/Cargo.toml`'s `threadteam` dependency changed to the git rev
  `cc9a71b71a37293b4fe672286e2b1e0cb8141096` (threadteam 0.7.6, "pin once per
  Team", threadteam-rs#157). The checkout is dirty by design (only
  `faer/Cargo.toml` and `Cargo.lock` changed) and its run.yaml records
  `library.commit = 1e5771e6...`, `dirty = true`. No extra arm is needed: both
  0.7.3 and 0.7.6 are 0.7.x, no 0.8 pin is involved.
- a and b pin identical dependencies; the only difference between them is colmat
  0.36.0's own code. c adds threadteam 0.7.3, t4a-gemm 0.22.0 and
  t4a-private-gemm-x86 0.1.33. d changes only threadteam to 0.7.6.

## Cells

`cells.tsv` lists the three jobs. Each selects exact harness cells (16 threads,
both orders; tall covers both f64 and c64):

- `mid-384-c64`: `gemm-mid/gemm/384x384x384/c64/{c,f}/16`
- `mid-768-f64`: `gemm-mid/gemm/768x768x768/f64/{c,f}/16`
- `tall-4096x240x16`: `gemm-tall/gemm/4096x16x240/{f64,c64}/{c,f}/16`
  (the suite declares gemm shapes as `MxKxN`, so `4096x16x240` is the CSV
  `m=4096, n=240, k=16` case).

## Method

One cell = one exclusive `perf` Slurm job, job name `A-p465.1-<cell>`, submitted
from `~/work/p465.1-colmat531` as one `afterany` chain in `cells.tsv` order.
Each arm-round invokes `scripts/record_run.py` with `--reps 5 --aa 1
--prime-ms 250 --no-publish --allow-local-commits` and `--cells` selectors;
three rounds per arm are the median over three process sets. Power state and
the idle gate are checked around every arm-round.

## Dry run on evo

`rehearse_record.py` runs the real record path on the evo worker host with the
host/placement/boost/observer/allocation guards bypassed (the 16T row is
oversubscribed on the 8-CPU worker). Results of the dry run are recorded below.

## Staging and submission on evo2

Results root on evo2: `~/work/p465.1-colmat531/` (`harness/`, `toolkit/`,
`a/`, `b/`, `c/`, `d/`, `upstream/`, `results/`, `logs/`, `cells.tsv`,
`jobs.tsv`, `run.sbatch`, `submit_p465_1.sh`, `harvest.py`, `README.md`).
The job script begins with `cd "$SLURM_SUBMIT_DIR"` and is submitted from that
folder.

```sh
cd ~/work/p465.1-colmat531
bash submit_p465_1.sh --work-root ~/work/p465.1-colmat531 --dry-run
bash submit_p465_1.sh --work-root ~/work/p465.1-colmat531 --submit
```

## Harvest

After the three jobs finish:

```sh
cd ~/work/p465.1-colmat531
python3 harvest.py --work-root . --out harvest
```

`harvest.py` writes `rows.tsv` (one row per cell: per-arm round counts, active
MHz median, colmat and faer round-total medians, b/a, c/a, d/a, c/b, d/c ratios)
and `case-ratios.tsv` (per-case per-engine medians for all four arms).

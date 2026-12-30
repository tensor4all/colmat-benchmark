# p378.1: colmat-rs#516 short f64 LU panels (AVX-512F) evo2 before/after rows

Before = `460d103b6dafff60850a99233decaecf7a1550cf` (merge-base of colmat-rs `main` and PR #516 head)
After  = `0c61af241c6720b816b4a1f496c7c7debbae45f7` (colmat-rs#516 head, APPROVE, xreview:done)
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)

Status: declared; chain submission and results follow.

## Cells

- 1T suite `p378-516-1t` (f64, F order, default threshold): 50, 23, 32, and squares 34-47
  (the review's width-8 leaf follow-up: default n=34-47).
- 1T short-LU probe (`probe/main.rs`, explicit `recursion_threshold`): 50x50 at 8 and 24,
  23x23 at 8, 32x32 at 8 (alignment control), 32x24 at 24, 23x8 at 24 (alignment control),
  and 34x8..47x8 at 24 (the width-8 leaves), measured on both standard and
  64-byte loop-aligned (`-C llvm-args=-align-loops=64`) builds of before and after.
- 4T/8T grid suites `p378-516-grid-f` and `p378-516-grid-c`: `lu`, `full_piv_lu`, `solve`
  on square 32/64/96/128/256/512 plus `lu`/`full_piv_lu` on 1024x64, 4096x256, 64x1024,
  256x4096; four native dtypes (f64, c64, f32, c32); both orders; 4T and 8T.

## Protocol

- Paired before/after ABBA in one job per cell set (three rounds per arm:
  before, after, after, before, before, after); each arm-round is one `scripts/record_run.py`
  run with `--reps 5 --aa 3 --prime-ms 250 --no-publish --allow-local-commits`.
- One build job is the parent of all cell jobs with `afterok`; cell jobs wait on the
  previous cell job with `afterany`. Each job is `sbatch -p perf --exclusive`.
- Because the 416-cell 4T/8T grid cannot fit one 60-minute job under the frozen priming
  budget, the grid is split by order (F/C) and dtype pair (f64+c64, f32+c32) into four
  jobs per thread count, each running all its cells in one job (<=55 min).
- Host / profile: EVO-X2, `evo2-zen5-16c-smt-off`; observer CPUs 8-15; measured 0 (1T),
  0-3 (4T), 0-7 (8T). Vendor arm: OpenBLAS (the pinned toolkit's vendor arm).
- Submission uses the campaign-toolkit preflight for each job
  (`dry-toolkit/*.json`) and adds the `afterok`/`afterany` dependency lines required by
  the ABBA chain (campaign-toolkit#218 records that the pinned managed chain cannot
  express a build parent plus ABBA jobs).

## Files

- `run.sbatch`: build / cell / rehearsal modes.
- `suites/`: the three campaign suites.
- `probe/main.rs`: standalone short-LU threshold-24/aligned probe.
- `submit.py`, `harvest.py`, `rehearse_record.py`: chain submission, harvest, evo rehearsal wrapper.

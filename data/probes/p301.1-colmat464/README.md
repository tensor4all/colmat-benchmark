ebac44063cd95bf2a701f29536fe10fb1c409b8e

# p301.1 — colmat-rs#464 GEVD old/new reduction and solve cells on evo2

Status: submitted, waiting for the Slurm chain on evo2 (build `4406`, then
cells `4408`–`4426`). The first submission (`4383`, cells `4386`–`4404`) was
cancelled before any job started because its spooled batch script had a shell
syntax error; no measurement ran from it. The cancelled rows are kept in
[jobs.tsv](jobs.tsv).

- colmat-rs revision (first): `ebac44063cd95bf2a701f29536fe10fb1c409b8e` (head of
  the #463 merge referenced by #464; contained in colmat-rs `main`, 18 commits
  behind `main` at `240869b2cbe3b69b9d81ae490e42eaedce6ef278`).
- Harness: `colmat-benchmark` branch
  `ebac44063cd95bf2a701f29536fe10fb1c409b8e-p301.1-gevd-cells` at
  `0c439799`; `driver-bench/gevd` emits four arms per cell (old/new ×
  reduce/solve).
- Grid: n = 256 / 1024 / 2048 × {f64, c64} × 1 thread at block width 64, plus
  n = 1024 × {f64, c64} at block widths 32 and 128 (10 cells, 4 rows each).
- Width 64 uses the pinned public `self_adjoint_to_standard_in_place`
  (`pinned-public-api`); widths 32 and 128 use the labelled benchmark-only
  mirror of `gevd::to_standard::{blocked, unblocked}` at that revision with the
  block size as a parameter (`benchmark-mirror`).
- Each job is one `sbatch --exclusive` `perf` job (16 CPUs); every job was
  dry-run with `sbatch --test-only` before submission; the chain uses `afterany`.
- Jobs are listed in [jobs.tsv](jobs.tsv); results are stored on evo2 under
  `~/work/gevd-p301.1/results/<job_id>/`.

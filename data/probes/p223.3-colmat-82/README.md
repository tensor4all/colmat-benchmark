# p223.3: colmat-rs#82 `qr_factor` / `qr` rows on evo2

`ab8af9df84e730a7fffcbe39fb53e5db096a528d` — colmat candidate (colmat-rs `origin/main`,
2026-12-28; current `pins/colmat.rev` of colmat-benchmark).
`0539947ffb757a739d7e703a7d2fa0c792a909c1` — upstream faer (`faer-v0.24.4`).

Status: in progress — dry run, build and cells pending.

## Fix from p223.1 (one log, one line)

- p223.1 cell `8952` (`~/work/colmat40/logs/8952.out`, line 19) failed with
  `refused: the machine is not in the baseline state` (its optional `candidate_compare.py`
  step also expects `campaign_toolkit.candidate.two_run_classification`, absent at the
  accidentally pinned toolkit `764e66540baf6577ccf2da340e620173637961b9`).
- `two_run_classification` was added in campaign-toolkit
  `cdbe6febaeecc363dfd4d95be544605a28571e2e` (already the pin in the harness
  `requirements.txt`); this run pins the toolkit to that commit.

## Provenance

- harness: `9348b229b76d0b743f473a917e79791145d71409` (colmat-benchmark `eb5509c3` plus the
  three p223 suite declarations; unchanged from p223.1).
- campaign-toolkit: `cdbe6febaeecc363dfd4d95be544605a28571e2e`.
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor performance, 3.0 GHz cap.

## Grid

- colmat-rs#82 only: `qr_factor` and `qr`, 4096x256, f64, F order, MKL arm
  (`colmat`, `faer`, `lapack-mkl`) at 1/4/8T, plus OpenBLAS arm
  (`colmat`, `faer`, `lapack-openblas`) at 8T, all at the candidate `ab8af9df`.
- One cell = one `sbatch -p perf --exclusive` job. The build job is the parent of all
  cells with `afterok`; cells are one `afterany` chain; one `sbatch --test-only` dry run
  precedes the chain.

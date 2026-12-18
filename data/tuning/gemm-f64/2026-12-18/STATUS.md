# Stage-1 `gemm-f64` sweep, evo2, 2026-12-18 — job status

Completed Slurm jobs for the declared grid `benchmarks/tuning/gemm-f64.yaml`
(tensor4all/colmat-benchmark#152, which carries the stage-1 sweep for
tensor4all/colmat-rs#262). Tracked by
tensor4all/colmat-benchmark#306, branch `record/evo2-tune-gemm-f64-p38-2`.
All eight jobs finished
(`COMPLETED` `0:0`); the recorded cells, `cells.csv`, `passes.csv` and
`REPORT.md` are now in this directory.

- Host / profile: `evo2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 cores, SMT off),
  `evo2-zen5-16c-smt-off`, `placement: allocated`.
- Harness checkout: `/home/shinaoka/work/colmat-p38-2-2026-12-18/harness`,
  commit `69fb4c75` (Derive tuning floor evidence from recorded sidecars, #302).
- Measured build: `colmat` `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0).
  Upstream faer `0539947ffb757a739d7e703a7d2fa0c792a909c1` (v0.24.4) is pin
  provenance only, not a measured arm.
- Output: `/home/shinaoka/work/colmat-p38-2-2026-12-18/out/<job id>/tuning/gemm-f64`.
- Partition `perf`, walltime `00:25:00` per job, `-c 16 --exclusive`,
  `scontrol` records in `jobs/<id>/scontrol.txt`.

The same shared report generator change deliberately regenerated the
[2026-12-16 derived outputs](../2026-12-16/REPORT.md) to keep that page
`--check`-clean. No older raw file, recorded measurement, or frequency
judgment changed.

## Why these 165 cell-widths are re-recorded

`data/tuning/gemm-f64/2026-12-16/` already carries 165 cell-widths from jobs
`236`-`243`, but that report's own floor verdict is FAIL for jobs `238`-`243`
(the multi-thread widths recorded 20,866 CPU readings at `2,000,000` kHz against
the declared `2,850,000` kHz floor), and it states that the follow-up run "must
record the full 176-cell-width grid ... from a clean checkout of the updated
harness". Hence every declared cell-width is measured again here in one clean
checkout, except the 11 `w1-f-square-small` cells, which are the already-recorded
passing set from Slurm job `154` (harness `00799258`) reused from
`data/tuning/gemm-f64/2026-12-16/`.

An earlier attempt had queued job `285` (`gemm152-w1-f`, all groups) before that
exclusion was applied; it was cancelled while still pending
(2026-12-18T16:18:13+09:00, never started) and replaced by job `293`, so those 11
cells are not measured twice. `jobs/285/scontrol.txt` records the cancellation.

## Completed jobs

Jobs `286`–`293` all completed with exit `0:0`. See [the report](REPORT.md)
for runtimes and the per-job cell counts. Both 1T jobs (`286`, `293`) declared
measured CPU `8` and observer CPUs `0-7`, but recorded measured CPU `0`.
The report flags all 33 affected cells separately from the frequency verdict.

## Dry runs (re-verified 2026-12-18T16:29-16:32+09:00, same checkout)

`scripts/tune_sweep.py --grid benchmarks/tuning/gemm-f64.yaml --profile
evo2-zen5-16c-smt-off --widths <W> --orders <O> [--groups ...] --dry-run`,
run with `/home/shinaoka/work/colmat-p38-2-2026-12-18/venv/bin/python`:

| dry run | cells | declared measured CPUs / observer |
| --- | --- | --- |
| `--widths 1 --orders c` | 22 | 1T `8` / `0-7` |
| `--widths 2 --orders f` | 22 | 2T `0-1` / `8-15` |
| `--widths 2 --orders c` | 22 | 2T `0-1` / `8-15` |
| `--widths 4 --orders f` | 22 | 4T `0-3` / `8-15` |
| `--widths 4 --orders c` | 22 | 4T `0-3` / `8-15` |
| `--widths 8 --orders f` | 22 | 8T `0-7` / `8-15` |
| `--widths 8 --orders c` | 22 | 8T `0-7` / `8-15` |
| `--widths 1 --orders f --groups square-cliff,skinny-m,skinny-n` | 11 | 1T `8` / `0-7` |

154 + 11 = 165 cell-widths, i.e. the declared 176 minus the 11 reused
`w1-f-square-small` cells.

Host guard observed at the same time: `scaling_governor=performance`,
`scaling_max_freq=3000000` kHz, `boost=0` on `cpu0` (the `tune.sbatch` /
`common.sh` wrapper re-checks every online CPU before the build, before
`record_run.py` and after the measurement, and fails closed).

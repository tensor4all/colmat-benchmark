# Stage-1 `gemm-f64` sweep, evo2, 2026-12-18 — job status

In-flight Slurm jobs for the declared grid `benchmarks/tuning/gemm-f64.yaml`
(tensor4all/colmat-benchmark#152, which carries the stage-1 sweep for
tensor4all/colmat-rs#262). Tracked by
tensor4all/colmat-benchmark#306, branch `record/evo2-tune-gemm-f64-p38-2`.
This file records the submission-time state. All eight jobs finished
(`COMPLETED` `0:0`); the recorded cells, `cells.csv`, `passes.csv` and
`REPORT.md` are now in this directory.

- Host / profile: `evo2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 cores, SMT off),
  `evo2-zen5-16c-smt-off`, `placement: allocated`.
- Harness checkout: `/home/shinaoka/work/colmat-p38-2-2026-12-18/harness`,
  commit `69fb4c75` (Derive tuning floor evidence from recorded sidecars, #302).
- Measurements: `colmat` `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0),
  upstream faer `0539947ffb757a739d7e703a7d2fa0c792a909c1` (v0.24.4).
- Output: `/home/shinaoka/work/colmat-p38-2-2026-12-18/out/<job id>/tuning/gemm-f64`.
- Partition `perf`, walltime `00:25:00` per job, `-c 16 --exclusive`,
  `scontrol` records in `jobs/<id>/scontrol.txt`.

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

## Queue state (re-derived 2026-12-18T16:26+09:00 from `scontrol`)

| job | name | width | order | cells | state | Slurm start | wall limit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 286 | `gemm152-w1-c` | 1 | c | 22 | PENDING (Resources) | 17:25:12 | 00:25:00 |
| 287 | `gemm152-w2-f` | 2 | f | 22 | PENDING (Priority) | 17:50:00 | 00:25:00 |
| 288 | `gemm152-w2-c` | 2 | c | 22 | PENDING (Priority) | 18:15:00 | 00:25:00 |
| 289 | `gemm152-w4-f` | 4 | f | 22 | PENDING (Priority) | 18:40:00 | 00:25:00 |
| 290 | `gemm152-w4-c` | 4 | c | 22 | PENDING (Priority) | 19:05:00 | 00:25:00 |
| 291 | `gemm152-w8-f` | 8 | f | 22 | PENDING (Priority) | 19:30:00 | 00:25:00 |
| 292 | `gemm152-w8-c` | 8 | c | 22 | PENDING (Priority) | 19:55:00 | 00:25:00 |
| 293 | `gemm152-w1-f-rest` | 1 | f | 11 | PENDING (Priority) | 20:20:00 | 00:25:00 |

The queue is serialized behind the job that holds the single node of partition
`perf` (`EVO-X2`, `OverSubscribe=EXCLUSIVE`): job `271` (`colmat246-large-mkl`,
`bench` partition, `00:06:00:00` limit) is running there, so the first sweep job
cannot start before `17:25:12`. Last cell-width is scheduled to finish
`20:45:00`. Nothing has been recorded for this run yet: `out/` is empty.

## Dry runs (re-verified 2026-12-18T16:29-16:32+09:00, same checkout)

`scripts/tune_sweep.py --grid benchmarks/tuning/gemm-f64.yaml --profile
evo2-zen5-16c-smt-off --widths <W> --orders <O> [--groups ...] --dry-run`,
run with `/home/shinaoka/work/colmat-p38-2-2026-12-18/venv/bin/python`:

| dry run | cells | pinned CPUs / observer |
| --- | --- | --- |
| `--widths 1 --orders c` | 22 | 1T `8-15` / `0-7` |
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

## Re-verification after the runner kills (2026-12-18T16:36+09:00)

The re-requested worker re-derived this state from the artifacts rather than from
the interrupted attempt: `~/work/colmat-p38-2-2026-12-18/harness` is clean at
`69fb4c75`, `out/` is still empty, and `scontrol` still shows jobs `286`-`292`
PENDING (`286` on Resources until `17:25:12`, the rest on Priority) and `293`
PENDING (Priority, start `20:20:00`). The eight dry runs above were re-run in
that checkout and all exited `0` with the same 165 cell-widths (22 each for
`w1-c`, `w2-f`, `w2-c`, `w4-f`, `w4-c`, `w8-f`, `w8-c`; 11 for `w1-f-rest`).
No job was resubmitted and no recorded cell exists yet, so nothing is re-run or
reused beyond the 11 `w1-f-square-small` cells from job `154`.

Note for the reviewer: the per-job `--widths/--orders/--groups` filter arguments
were passed to `sbatch` and are not retained in the Slurm job record, so the
mapping above is the submission-time table (job name -> filter) checked by the
dry runs, not a read-back of the queued arguments. The run directory of each job
will show exactly which cells it produced.

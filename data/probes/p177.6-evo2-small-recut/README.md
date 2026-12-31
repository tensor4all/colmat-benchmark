ab8af9df84e730a7fffcbe39fb53e5db096a528d

# p177.6: evo2 small recut (`colmat-kernels`, three vendor arms × 1T/4T/8T/16T)

Measured revision `ab8af9df84e730a7fffcbe39fb53e5db096a528d` (colmat), upstream faer
`0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`), harness
`8b60775fa138e4ce063958647f83c8643933a761`. Host `EVO-X2`, profile
`evo2-zen5-16c-smt-off` (16 logical CPUs, SMT off, boost 0, governor `performance`).
Every recorded run has `threads.allocation.ok: true`, placement `allocated`, and no
`failed_cells`. Raw runs are under `data/results/evo2-zen5-16c-smt-off/colmat-kernels/`.

## Cells

| cell | job | state | record |
|---|---:|---|---|
| `small-openblas-t1` | 9717 | completed | `20261229T171102Z-p177.6-small-openblas-t1` |
| `small-openblas-t4` | 9723 | completed | `20261229T180310Z-p177.6-small-openblas-t4` |
| `small-openblas-t8` | 9724 | completed | `20261229T182926Z-p177.6-small-openblas-t8` |
| `small-openblas-t16` | 9725 | completed | `20261229T185552Z-p177.6-small-openblas-t16` |
| `small-mkl-t1` | 9726 | timeout (no partial rows) | retry 9795 pending |
| `small-mkl-t4` | 9796 | completed (retry of 9727 timeout) | `20261230T225523Z-p177.6-small-mkl-t4` |
| `small-mkl-t8` | 9797 | completed (retry of 9728 no result) | `20261231T042001Z-p177.6-small-mkl-t8` |
| `small-mkl-t16` | 9729 | completed | `20261229T212501Z-p177.6-small-mkl-t16` |
| `small-aocl-t1` | 9730 | completed | `20261229T223244Z-p177.6-small-aocl-t1` |
| `small-aocl-t4` | 9731 | completed | `20261230T022918Z-p177.6-small-aocl-t4` |
| `small-aocl-t8` | 9732 | completed | `20261230T042447Z-p177.6-small-aocl-t8` |
| `small-aocl-t16` | 9733 | failed (2 timing cells failed; not published) | — |

Job state snapshot at 2026-12-30 (Slurm `scontrol`, node `EVO-X2`):

- 9725 `COMPLETED` ExitCode 0:0 RunTime 00:27:45 NodeList `EVO-X2`
- 9726 `TIMEOUT` ExitCode 0:15 RunTime 00:40:21 NodeList `EVO-X2`
- 9727 `TIMEOUT` ExitCode 0:15 RunTime 00:40:29 NodeList `EVO-X2`
- 9729 `COMPLETED` ExitCode 0:0 RunTime 01:07:40 NodeList `EVO-X2`
- 9730 `COMPLETED` ExitCode 0:0 RunTime 01:29:37 NodeList `EVO-X2`
- 9731 `COMPLETED` ExitCode 0:0 RunTime 01:04:06 NodeList `EVO-X2`
- 9732 `COMPLETED` (job log rc=0, cell end 2026-12-30T14:27:23+09:00)
- 9733 `FAILED` status 1 (job log rc=1 at 2026-12-30T15:53+09:00; failed timing cells `run2-linalg-mid-16t` and `run2-linalg-tall-16t`)
- 9795 `PENDING` Reason `Nodes_required_for_job_are_DOWN,_DRAINED_or_reserved_for_jobs_in_higher_priority_partitions`
- 9796 `PENDING` Reason `Priority`
- 9797 `PENDING` Reason `Priority`

Job state snapshot at 2026-12-31 (Slurm `scontrol`, node `EVO-X2`):

- 9796 `COMPLETED` ExitCode 0:0 RunTime 01:04:27 NodeList `EVO-X2`
- 9797 `COMPLETED` ExitCode 0:0 RunTime 01:02:50 NodeList `EVO-X2`

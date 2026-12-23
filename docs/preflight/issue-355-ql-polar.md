# Issue #355: ql-polar smoke jobs still blocked

The [ql-polar suite descriptor](../../benchmarks/suites/colmat-kernels-ql-polar.yaml#L162) declares `[c, f]`. That is the suite default, not evidence of what any job's manifest declared. The evo2 logs were not reachable from this worker, and the [issue](https://github.com/tensor4all/colmat-benchmark/issues/355) and [PR](https://github.com/tensor4all/colmat-benchmark/pull/356) supply no per-job ql-polar manifest or census.

| Job | Suite declaration | Declared in `run.yaml` | Recorded in census | Declared vs. recorded mismatch | Same evo2 cause? |
| --- | --- | --- | --- | --- | --- |
| 1675 | `[c, f]` | not recorded | not recorded | not recorded | Originally reported as the same failure in #355; cause unconfirmed without the grid and census. |
| 1684 | `[c, f]` | not recorded | not recorded | not recorded | Unknown; no job evidence establishes the same or a different cause. |
| 1693 | `[c, f]` | not recorded | not recorded | not recorded | Unknown; no job evidence establishes the same or a different cause. |

To resolve each row without rerunning, retrieve its existing `slurm-1675.out`, `slurm-1684.out`, or `slurm-1693.out` under `evo2:~/work/colmat-evo2/<cell>/`. Use the log to locate the corresponding output directory under that cell. Compare `run.yaml`'s `run_spec.order` with the order column of its `verify-*.csv` census, and check the requested `--layout` or recorded `harness_env.FBENCH_ORDER`. The evo2 cause is confirmed if the single requested layout matches the census, but the manifest declares both layouts and that difference accounts for the validation failure.

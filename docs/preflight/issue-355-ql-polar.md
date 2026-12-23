# Issue #355: ql-polar smoke jobs still blocked

Source: the [read-only evo2 artifact audit in issue #355](https://github.com/tensor4all/colmat-benchmark/issues/355#issuecomment-7997283288). The declared orders below are from each job's `run.yaml` (`run_spec.order`), not inferred from the suite default. The recorded orders are from the order column of all four `verify-*.csv` files per job (1, 4, 8 and 16 threads).

| Job | Vendor | Declared in `run.yaml` (lines) | Recorded in census | Mismatch (base cells per thread setting) | Same evo2 cause? |
| --- | --- | --- | --- | --- | --- |
| 1675 | MKL | `[c, f]` (659–661) | `[f]` | Entire `c` slice absent: 42 declared, 21 recorded | Yes |
| 1684 | OpenBLAS | `[c, f]` (632–634) | `[f]` | Entire `c` slice absent: 42 declared, 21 recorded | Yes |
| 1693 | AOCL | `[c, f]` (690–692) | `[f]` | Entire `c` slice absent: 42 declared, 21 recorded | Yes |

The audit counts seven families and three engine labels per order per thread setting, including skipped cells but not duplicate variant rows. No engine label was missing. All three manifests show `--layout f` in the command and `FBENCH_ORDER: f` in `harness_env`. The shim consumed the layout flag and set the environment, but the manifest still declared both suite orders. Each job's stderr reported `v2 timing evidence: verification census does not match the declared run grid`. This is the same bug as the six C-only evo2 failures, with the missing order reversed.

The audit gives the exact run directories and stderr locations under `evo2:~/work/colmat-evo2-ql-polar-p14.23/`; the Slurm logs are `logs/colmat-evo2-smoke-ql-polar-<vendor>-<job>.{out,err}`, not `slurm-<job>.out`. No rerun was needed.

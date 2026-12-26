# Re-validated from raw data (job 4229)

- re-validated at: 2026-12-26T17:49:00.753138+09:00
- measurement job: 4229 (`p276.2-small-aocl-t8-a`, Slurm terminal FAILED only at run.yaml schema validation; 3 rounds measured, 3384 ok rows / 1788 skipped rows)
- original measuring harness: b76ad86142a0135007f30c9e16db393662010c54
- re-validating harness: ab39658f140be79f406e1c48cacec6b523c0b233 (fbench binary sha256 657219a9141d94d4d2b40f1ea8f02451185526016483f8e703d3d39a93bfbb00, identical)
- no remeasure: the raw run0/run1/run2 CSVs, .freq.csv sidecars, .guard and .affinity files are the ones job 4229 produced; only the three manifest fields the repaired recorder no longer emits (counted_cpus, idle_pstate_readings_excluded, idle_pstate_khz) were removed from threads.frequency rows/cell_measurements; harness.commit updated to the re-validating harness; validate_run passed and report.md was regenerated.

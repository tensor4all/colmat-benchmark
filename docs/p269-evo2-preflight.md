# #269 evo2 probe preflight

Planning only: no Slurm jobs submitted and no timings or MHz samples collected.
The evo2 topology inventory reports one socket, one NUMA node, and 16 logical
CPUs with SMT off. The two L3 domains cover CPUs 0–7 and 8–15.

The first campaign-toolkit schema revision that accepted this campaign's
`measured` block is `4a0c251c8f714bb3bfebd77c887811c38d5181f4`. It still rejects this campaign's
`row_samples`. Use `ec01be2a6729722109f117e8b645999f044fb1a8`, already pinned in
`requirements.txt`; there is no toolkit pin under `pins/`. All four producer
plans and the submit-helper grid checks passed with that revision on `PYTHONPATH`.

```sh
export PYTHONPATH=/path/to/campaign-toolkit
for family in t1 t1c t4p; do
  python3 "scripts/probe_${family}.py" --dry-run --profile evo2-zen5-16c-smt-off
done
python3 scripts/tune_sweep.py --dry-run --profile evo2-zen5-16c-smt-off
bash scripts/evo2/p269/submit.sh --dry-run --job t1 --job t1c
```

| Grid | Cells | Cell-candidates | Planned outer sets | Inner samples per outer set |
| --- | ---: | ---: | ---: | --- |
| T1 | 5 | 15 | 75 | 21–501 |
| T1c | 3 | 6 | 30 | 11–201 |
| T3 | 176 | 440 | 2200 | 11–201 |
| T4p | 16 | 48 | 240 | 11–201 |

The counting unit is the **outer set** of one cell-candidate (cell-candidates x
the grid's `repetitions.sets`, 5 in all four grids), not an individual timing
sample and not an invocation: one invocation batches several cell-candidates, and
each outer set contributes a number of inner timed samples between the grid's
`repetitions.samples` and `repetitions.max_samples` (`min_sample_ms` deciding how
far a set may run) — 21–501 for T1 (5 x 15 = 75 sets of 21..501 samples), 11–201
for T1c, T4p and T3. For T3 those 2,200 are the tuning grid's own outer sets
(`benchmarks/tuning/gemm-f64.yaml`, `repetitions.sets: 5`), which
`scripts/tune_sweep.py` runs as separate pinned, idle-guarded invocations.

The profile these plans are made for is `evo2-zen5-16c-smt-off`, whose
`placement` is `allocated` (`benchmarks/profiles.yaml`): Slurm names the CPUs of
a row through `srun --ntasks=1 --cpus-per-task=<threads> --exact`, and the
affinity check in `scripts/probe_runner.py` verifies the CPU **count**, not the
mask. Every CPU mask in this document is therefore either what the producer's
plan resolves for a declared row or what a run reported back from inside the
measured process - never a mask inferred from the topology.

- **T1:** Every declared width is run. The row directory is named by width only
  (`t1-w<width>`); after the row, the CPU mask the measured process reported in
  its own `records.jsonl` (`placement.cpus`), the L3 domains that mask covers
  (from sysfs) and the observer reservation its manifest declared are written to
  `row-labels.tsv`, with a verdict. Nothing in the job script declares the mask.
  A row whose evidence is incomplete or contradictory, or whose read-back mask
  includes a CPU of the observer reservation (the frequency sampler then sat on
  measured CPUs), fails the job.
- **T1c:** The submit helper resolves the before/after pair locally if
  `THREADTEAM_CHECKOUT` is set, otherwise via GitHub REST for the default pins.
  `--pair BEFORE AFTER` requires the local checkout. Each width gets one
  exclusive job containing both arms, before first. Plans never build or
  submit. `--strict` requires the external checkouts.

  Live submission is opt-in (`--submit`). Paired jobs need prepared executables
  at `$P269_T1C_BIN_ROOT/<threadteam-sha>/probe_t1c`, built against the same
  `$P269_T1C_COLMAT_REV`. The builder supplies an adjacent `probe_t1c.provenance`
  line with `threadteam-sha colmat-sha binary-sha256`; submission and the job
  check that attestation and reject identical binaries. The preflight does not
  build the artifacts, verify their instrumentation, or authenticate the builder.

- **T2:** Blocked on [#281](https://github.com/tensor4all/colmat-benchmark/issues/281):
  no producer forces tile-grid versus job-grid.
- **T3:** Record `slurm_job_id` per cell when collecting evidence. The current
  forced-width producer does not emit that field, and its dry run does not
  check the automatic width choice.
- **T4p:** Scope is evo2's one socket and two L3 domains; the multi-socket
  case is out of scope. **A live run is blocked on the documented profile:**
  `scripts/probe_runner.py` requires `placement: declared` for T4p, because the
  close/spread/auto policies are only distinguishable when each one runs on its
  own declared mask, and `evo2-zen5-16c-smt-off` declares `placement: allocated`.
  The producer exits before building, and `scripts/evo2/p269/t4p.sbatch` stops
  at the same check before the idle gate and the build. A live T4p run needs an
  evo2 profile that declares `placement: declared` for the same machine (a
  placement-wiring decision, not part of this plan).

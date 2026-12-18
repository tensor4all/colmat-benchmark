# #269 evo2 probe preflight

Planning only: no Slurm jobs submitted and no timings or MHz samples collected.
The evo2 topology inventory reports one socket, one NUMA node, and 16 logical
CPUs with SMT off. The two L3 domains cover CPUs 0–7 and 8–15.

The first campaign-toolkit schema revision with `measured.require_allocation`
is `4a0c251c8f714bb3bfebd77c887811c38d5181f4`. It still rejects this campaign's
`row_samples`. Use `ec01be2a6729722109f117e8b645999f044fb1a8`, already pinned in
`requirements.txt`; there is no toolkit pin under `pins/`. All four producer
plans and the submit-helper grid checks passed with that revision on `PYTHONPATH`.

```sh
export PYTHONPATH=/path/to/campaign-toolkit
for family in t1 t1c t4p; do
  python3 "scripts/probe_${family}.py" --dry-run --profile evo2-zen5-16c-smt-off
done
python3 scripts/tune_sweep.py --dry-run --profile evo2-zen5-16c-smt-off
bash scripts/evo2/p269/submit.sh --dry-run \
  --out-root "$HOME/work/colmat-bench-269/results"
```

| Grid | Cells | Cell-candidates | Planned timed runs |
| --- | ---: | ---: | ---: |
| T1 | 5 | 15 | 75 |
| T1c | 3 | 6 | 30 |
| T3 | 176 | 440 | 2200 |
| T4p | 16 | 48 | 240 |

- **T1c:** Use the three-cell plan for a paired before/after staged-wait dry
  run. The generic dry run exits before checking or building either revision;
  it does not validate the revision pair or wait-stage instrumentation.
- **T2:** Blocked on [#281](https://github.com/tensor4all/colmat-benchmark/issues/281):
  no producer forces tile-grid versus job-grid.
- **T3:** Record `slurm_job_id` per cell when collecting evidence. The current
  forced-width producer does not emit that field, and its dry run does not
  check the automatic width choice.
- **T4p:** Scope is evo2's one socket and two L3 domains; the multi-socket
  case is out of scope.

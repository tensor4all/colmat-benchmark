# evo2 preflight and submission gate

`scripts/submit/submit-evo2` and `scripts/submit/submit-evo2-new-suite` are the two entry points
that submit evo2 measurements (`submit-evo2` for suites with prior records and `sacct` accounting;
`submit-evo2-new-suite` for a new suite with no recorded run yet, see below). `submit-evo2` passes
the evo2 host profile (`scripts/submit/hosts/evo2.json`) to the shared core
`scripts/submit/preflight_core.py`; no benchmark code lives in the core or calls Slurm itself.
The same core takes an ohtaka host profile with a different grid, library pin list, sbatch argv,
validator, Slurm query commands and record directory; the existing ohtaka scripts are untouched.

```sh
scripts/submit/submit-evo2 --suite colmat-kernels --vendor mkl --dry-run-receipt "$HOME/evo2-preflight.receipt" --dry-run
scripts/submit/submit-evo2 --suite colmat-kernels --vendor mkl --dry-run-receipt "$HOME/evo2-preflight.receipt"
```

The weekly large cell names the tiers it measures (the adoption-only `linalg-big` and
`gemm-huge` are left out). Pass the same `--regimes` to the dry run and the submission:

```sh
scripts/submit/submit-evo2 --suite colmat-kernels-large --vendor mkl \
  --regimes linalg-large,gemm-large,linalg-boundary \
  --dry-run-receipt "$HOME/evo2-preflight.receipt" --dry-run
```

`--suite` and `--vendor` are required (comma-separated or repeated; `all` expands the host
profile's list). There is no cell option: the smoke cell is selected mechanically from the grid
definition. On success stdout is exactly the parseable lines `smoke_job_id=<id>` and one
`production_job_id=<id>` per production job; progress goes to stderr. A walltime shortage prints
`split_plan ...` lines to stdout and stops before any `sbatch`.

## A suite with no recorded run

`submit-evo2` needs an earlier run (walltime) and `sacct` (smoke verdict). For a new suite
declared in `scripts/submit/hosts/evo2.json` (such as `colmat-kernels-ql-polar` / cell `ql-polar`)
use:

```sh
scripts/submit/submit-evo2-new-suite --cell ql-polar --vendor mkl,openblas,aocl \
  --walltime 12:00:00 --dry-run-receipt <file> --dry-run
scripts/submit/submit-evo2-new-suite --cell ql-polar --vendor mkl,openblas,aocl \
  --walltime 12:00:00 --dry-run-receipt <file>
```

- `--walltime` is a stated, enforced per-job ceiling: any invalid duration or value above the host
  profile's `walltime.max_sec` (`12:00:00` / `43200` s) is refused with exit `2` before any
  `sbatch --test-only` or submission.
- `--threads` is optional (comma-separated, repeated, or `all`; defaults to every thread row
  declared by the suite for `evo2-zen5-16c-smt-off`, e.g. `1,4,8,16` for `ql-polar`). Unknown
  thread counts fail closed with exit `2` before any `sbatch`.
- `--work-root` is optional: it defaults to the profile's `sbatch.work_root`
  (`$HOME/work/colmat-evo2`) and refuses any path outside a campaign directory under `$HOME/work/`.
- Production submission emits **one `--exclusive` job per `(vendor, threads)` pair**, named
  `colmat-evo2-<cell>-<vendor>-<T>t`, passing `-- --threads <T> --no-publish` explicitly and
  binding the recorder to that thread row's declared observer CPUs (`EVO2_RECORDER_TASKSET=8-15`
  for 1/4/8T, unset for 16T).
- `--dry-run` runs `sbatch --test-only` on every smoke line and every `(vendor, threads)`
  production line, prints `dry_run_plan` (pins and walltime ceiling) plus one `dry_run` line per
  `(vendor, threads)` job with the exact measurement CSVs it writes, and writes a receipt
  independent of `--vendor` and `--threads` order.
- After smoke submission, each smoke is judged with `scontrol show job`, the job's own completion
  receipt (`<checkout>/target/evo2-completion/<job id>`), and the shared validator. `common.sh`
  writes `job_id`, `started_epoch`, `finished_epoch`, `run=<relpath>`, and one
  `csv=<relpath> sha256=<hex> mtime=<sec>` line per measurement CSV freshly created inside that
  job's own new run directory (never reusing pre-existing partial CSVs such as leftover files from
  a timed-out job). If Slurm already purged the finished job past `MinJobAge`, the matching
  receipt is still required: a valid `run.yaml` alone is insufficient.
- `EVO2_OUTPUT_ROOT` and `PINNED_EVIDENCE_DIR` must be unset (even an explicitly empty value is
  refused with exit `2` before any `sbatch`) for this entry point, and each checkout's resolved
  `data/results` and default `failed-evidence` paths must stay inside the campaign work-root, so
  results and evidence are not mirrored or written outside the campaign directory.

Per-thread production plan for `colmat-kernels-ql-polar` (`cell=ql-polar`, profile
`evo2-zen5-16c-smt-off`, `--aa 3`, per-job `--time <= 12:00:00`, pinned baseline
`pins/colmat.rev` = `7b9ad9af145a9ee61eff22def10fdc9453562398`,
`pins/upstream-faer.rev` = `0539947ffb757a739d7e703a7d2fa0c792a909c1`,
toolkit = `ec01be2a6729722109f117e8b645999f044fb1a8`; 4 jobs per vendor arm, 12 across
`mkl,openblas,aocl`):

| threads | observer (`EVO2_RECORDER_TASKSET`) | job name (`<vendor>` in `mkl,openblas,aocl`) | passthrough | measurement CSVs written per job (6 each) |
| ---: | --- | --- | --- | --- |
| `1` | `8-15` | `colmat-evo2-ql-polar-<vendor>-1t` | `--threads 1 --no-publish` | `run{0,1,2}-{ql-polar-square,ql-polar-tall}-1t.csv` |
| `4` | `8-15` | `colmat-evo2-ql-polar-<vendor>-4t` | `--threads 4 --no-publish` | `run{0,1,2}-{ql-polar-square,ql-polar-tall}-4t.csv` |
| `8` | `8-15` | `colmat-evo2-ql-polar-<vendor>-8t` | `--threads 8 --no-publish` | `run{0,1,2}-{ql-polar-square,ql-polar-tall}-8t.csv` |
| `16` | _(unset)_ | `colmat-evo2-ql-polar-<vendor>-16t` | `--threads 16 --no-publish` | `run{0,1,2}-{ql-polar-square,ql-polar-tall}-16t.csv` |

## Order of the automatic checks

Start with `--dry-run` using the intended suite and vendor selection. It runs the static
preflight and prints estimated walltimes without submitting anything, including the smoke.
A successful dry run writes the receipt, one line per production job. Submission repeats
preflight, refuses to call `sbatch` at all unless every job has a matching line, and checks a
job's line again immediately before submitting it. The receipt does not replace smoke accounting
or output validation; both must pass before production.

## One job per size and thread count (#337)

Job 1015 (`large-aocl`, every thread row in one job) hit the 12 h limit. Each (suite, vendor) is
submitted as one exclusive job per (size tier, thread count) pair, named
`...-<cell>-<vendor>-<regime>-<T>t`. The size tier is the suite's regime, and each job passes
`--threads <T> --regimes <regime>`. Sizes are not packed together, however short the estimate.
This is the granularity of the first weekly campaign after #335: the measured walltime of each job
is the next week's estimate for that pair. Each job gets the observer CPUs of its thread row as
`EVO2_RECORDER_TASKSET`, because the recorder refuses to share the measured CPUs. A row with no
observer (16T) gets none, even if the submitter's shell exports one. The pin covers the recorder
only; the measured command is bound by Slurm (`placement: allocated`).

The jobs form one `afterok` chain across every selected suite and vendor, ordered by suite, vendor,
thread count and then size tier (the tier with the smallest cell first). Its length is the number
of dry-run job lines: for the large suite with `linalg-large,gemm-large,linalg-boundary`
(3 tiers x 4/8/16T), 9 per vendor arm and 27 for all three arms in one invocation. A job that fails leaves every later job in the chain pending.

The `--time` of each job is still the preflight's estimate from committed records (below), not a
measurement of this granularity.

The nine jobs of the `mkl` arm (`--suite colmat-kernels-large --regimes
linalg-large,gemm-large,linalg-boundary`), in chain order:

source: 12-11 campaign record, applied via estimate_leftover.py; not re-derived from job 1015 CSVs

| job | threads | size tier | job limit |
| --- | --- | --- | --- |
| 1 | 4 | linalg-boundary | 01:20:00 |
| 2 | 4 | linalg-large | 01:35:00 |
| 3 | 4 | gemm-large | 01:05:00 |
| 4 | 8 | linalg-boundary | 01:20:00 |
| 5 | 8 | linalg-large | 01:30:00 |
| 6 | 8 | gemm-large | 01:05:00 |
| 7 | 16 | linalg-boundary | 01:20:00 |
| 8 | 16 | linalg-large | 01:30:00 |
| 9 | 16 | gemm-large | 01:05:00 |

The smoke job ahead of the chain is `linalg-boundary/lu/255/f64/c/4T`, 01:00:00.

**These limits are derived from the 2026-12-11 record (`20261211T134151Z-7b9ad9af-large-mkl`, one
`run0` CSV per row, x3 repeats), as 3600 s + 2 x model rounded up to 300 s. They are NOT
measurements of these jobs.** A job that hits its limit yields no measured walltime and leaves the
rest of the `afterok` chain pending. The other vendor arms have their own estimates; the dry run
prints them.

Every split job records with `--no-publish`: its run covers part of the declaration, and published
by itself it would take the page path of the run before it. **Nothing in this repository yet joins
the per-job runs into the single run a page is generated from**, so these jobs record evidence but
do not produce a page.

`scripts/evo2/estimate_leftover.py <directory of run*.csv>` prints a per-thread-count, per-size
estimate from the CSVs a timed-out job left behind. It only reads. Give it one job's own run
directory: the `observed` column is the gap between successive CSV mtimes in the whole directory,
so files from several jobs make it include the time between them.

Every row runs in this order. Any failure exits non-zero immediately and no later `sbatch` runs.

| # | check | what the script does automatically | failure exit |
| --- | --- | --- | --- |
| 0 | CLI arguments | requires `--suite` and `--vendor`; refuses unknown suites/vendors | `2` |
| 1 | pin reachability | checks the harness HEAD, `pins/colmat.rev`, `pins/upstream-faer.rev`, and the toolkit commit in `requirements.txt`. For each checkout use its GitHub `origin` (for the upstream baseline, the GitHub materialization made by `scripts/setup_extern_deps.sh`); for the toolkit use the URL in `requirements.txt`. Read the default branch with `gh api repos/<owner>/<repo> --jq .default_branch`, explicitly `git fetch --no-tags <url> <branch>`, check the resolved pin's type with `git cat-file -t`, then run `git merge-base --is-ancestor <pin> FETCH_HEAD`. Each job checkout must pass the same reachability checks and match the harness and library pins. A feature-branch-only commit or unrecognized origin fails closed. | `3` |
| 1a | `campaign_toolkit` import / placement gate | runs the placement-resolution probe (`campaign_toolkit.descriptor` + `allocation.PLACEMENTS`) under the target interpreter before any sbatch; an interpreter that cannot import the toolkit or resolve placement stops the run; the exact interpreter path is exported as `EVO2_PYTHON` to both smoke and production (launch the preflight from the environment installed from `requirements.txt`)  | `8` |
| 1b | host profile / job fields | requires metadata (`cell`, grid file) and every named sbatch field (`cell`, `vendor`, `suite`, `checkout`, `walltime`, `script`, `job_name`); refuses unknown cells/vendors | `2` |
| 2 | walltime estimate | reads a recorded run matching profile / suite / vendor under `record_dir.history` whose declared grid covers the current production grid, aggregates the `run0-*.csv` rows into selectable grid units using the production timing budget (`safety/fixed/round_up` and `production_timing`), and checks the partition maximum. Missing/incomplete records or insufficient headroom stop before any `sbatch` | `4` |
| 3 | smoke cell selection | from the suite YAML grid declaration, evaluates every `(regime, family, shape n, dtype, order, threads)` cell, sorts by work (`m*n*k`; square families `n^2`) then threads then declaration order, takes the literal minimum (no hard-coded cell id; no CLI cell option), and passes its filters (`--regimes --families --shapes --dtypes --threads --layout --no-publish`) to the **same** `scripts/evo2/run.sbatch` command builder used for production, with the short smoke walltime. The recorder's observer CPUs are derived from the profile's `thread_rows` in `benchmarks/profiles.yaml` and passed as `EVO2_RECORDER_TASKSET` (1T smoke recorder pinned to CPUs 8-15); `scripts/evo2/common.sh` applies that pin only to the recorder. The recorder shim checks `--layout` against the suite, requires `--no-publish`, and sets `FBENCH_ORDER` to that single layout | `2` |
| 4 | smoke accounting verdict | submits the smoke job, reads `sacct -j <id> --format=JobID,State,ExitCode -P -X -n` until terminal; requires state `COMPLETED` and exit code zero (pending/running states wait inside the script; no human step). Any other state prints the failing smoke job id and stops | `5` |
| 5 | smoke output validation | finds the new `run.yaml` written under the smoke checkout's record directory and calls the existing `campaign_toolkit.validate_run.validate` (the repo's `scripts/validate_run.py` logic, imported rather than reimplemented) on it; no report/second schema implementation. A failure prints the smoke job id and the first validator error and stops | `6` |
| 6 | production submission | one job per size tier and thread count (above); submits the first production job only after smoke accounting and validation pass; each later production job gets `--dependency=afterok:<previous production job id>` at `sbatch` time. Prints only the smoke and production job id lines on success | `7` |

Smoke failure and production chaining are structural: the script waits for the smoke job, judges
`COMPLETED`/exit 0, validates its output, and only then submits production jobs. Do not use `afterok` on an already-completed
job on evo2; check the smoke exit code with `sacct` instead. Slurm rejects
`scontrol update JobId=<id> TimeLimit=<time> Dependency=afterok:A:B` in one command.
This script sets time and dependencies in `sbatch`, not `scontrol update`.

## sbatch argv assembly

The core builds the argv from named fields; `run.sbatch` is never invoked by hand, and a missing
required named field exits `2` before `sbatch`. For evo2 the builder produces:

```text
sbatch --parsable --partition=bench --nodes=1 --ntasks=1 --cpus-per-task=16 --exclusive \
  --chdir=<work_root>/<cell>-<vendor> \
  --job-name=<prefix>[-smoke]-<cell>-<vendor>[-<regime>-<T>t] \
  --time=<HH:MM:SS> [--dependency=afterok:<previous-production-job>] \
  scripts/evo2/run.sbatch <cell> <vendor> -- <smoke grid filters | --threads <T> --regimes <regime> --no-publish>
```

The smoke job uses the same base args, script, checkout, cell/vendor positional pair and builder;
only the walltime, job-name suffix, absence of a dependency and the passthrough
differ. Production jobs after the first add `--dependency=` at submit time. The script requires each requested
checkout directory to exist before calling `sbatch` (fail-closed `2`).

## Walltime estimate and split plan

Records come from `record_dir.history` (default `data/results`). A recorded `run.yaml` is usable only
when its declared `run_spec` covers every current production grid unit and its `run0-*.csv` rows
contain those units (a newer partial smoke record therefore cannot become the estimate). Rows are
aggregated by selectable grid unit `(regime, family, shape, dtype, order, threads)` before
splitting, and the production timing budget is used:

```text
timing       = walltime.production_timing ({aa: 3, reps: 5, prime_ms: 250} on evo2)
unit_seconds = timing.aa * (timing.prime_ms / 1000 + timing.reps * total_ms / 1000)
required     = round_up(fixed_overhead_sec + safety_factor * sum(unit_seconds), round_up_sec)
```

Defaults in `scripts/submit/hosts/evo2.json`: `safety_factor=2.0`, `fixed_overhead_sec=3600`,
`round_up_sec=300`, `max_sec=43200` (12 h), `smoke_sec=3600`. If `required > max_sec` the script
greedily chunks the ordered grid units into jobs that fit and prints one line per chunk with the
full boundary identity:

```text
split_plan suite=<suite> vendor=<vendor> job=<n> cells=<n> walltime=<HH:MM:SS> keep=<JSON array> defer=<JSON array>
```

and exits `4` without submitting. `keep` lists the exact cells in this chunk (including
all-skipped cells at zero estimated cost); `defer` lists the cells still to assign after it.
A cell that alone exceeds the cap is refused with its identity, required time, and cap, without
emitting a chunk. Missing or incomplete records, or records without positive timed rows,
also exit `4` and print `cannot estimate walltime`.

Plans are diagnostic only. Split-chunk submission with distinct job, log, and result paths
and `afterok` chaining is not implemented (the size and thread-count split above is separate and
is submitted). The pinned campaign-toolkit lacks an exact cell
selector over `(regime, family, shape, dtype, order, threads)` for arbitrary subsets.

No live evo2 smoke was run: the previously attempted pin `a7fa1245` was not reachable from
campaign-toolkit `main`. That blocked attempt is distinct from this head's `requirements.txt`
toolkit pin. The rows are fixture evidence only.

## Exit codes

| code | meaning |
| --- | --- |
| `0` | smoke passed validation and all production jobs were submitted |
| `2` | usage / missing required argument / missing or mismatched dry-run receipt / invalid host profile or grid |
| `3` | harness or pin is not a commit reachable from the freshly fetched default branch, or its repository/default branch cannot be verified |
| `4` | walltime cannot be estimated from records, or exceeds the partition maximum (split plan printed) |
| `5` | smoke job failed accounting (`FAILED`, timeout, non-zero exit, accounting error) |
| `6` | smoke job COMPLETED but produced no new run or its output failed the validator |
| `7` | `sbatch` failed or returned no/invalid job id |
| `8` | campaign_toolkit import / placement-resolution gate failed under the target interpreter |

## Tests

`tests/test_submit_evo2_preflight.py` fakes `sbatch`, `sacct` and the validator in a temporary
directory (no real Slurm, no allocation, no network):

| test | case |
| --- | --- |
| `test_unreachable_pin_sha_stops_before_sbatch` | pin SHA not on the default branch -> exit `3`, no sbatch |
| `test_unreachable_job_checkout_head_stops_before_sbatch` | per-cell checkout HEAD cannot be verified -> exit `3`, no sbatch |
| `test_ambient_checkout_override_is_refused_before_sbatch` | ambient `EVO2_CHECKOUT` refused before sbatch -> exit `2` |
| `test_missing_campaign_toolkit_import_stops_before_sbatch` | toolkit import/placement gate fails -> exit `8`, no sbatch |
| `test_smoke_cell_is_derived_from_grid_and_cli_cell_is_refused` | no `--cell` CLI option; smoke filters are the derived minimal cell and recorder gets observer pin |
| `test_walltime_shortage_prints_split_plan_and_stops_before_sbatch` | estimated walltime over max -> full-identity `split_plan` lines, exit `4`, no sbatch |
| `test_individually_over_limit_cell_refuses_before_sbatch` | exact cell, required time and cap; no pseudo-chunk or sbatch |
| `test_split_retains_cell_whose_engines_all_skipped` | all-skipped cells still appear in the split plan |
| `test_feature_only_toolkit_pin_is_refused` | a feature-branch-only toolkit pin does not pass |
| `test_profile_without_exclusive_is_refused_before_sbatch` | `base_args` without `--exclusive` -> exit `2`, no sbatch |
| `test_row_without_observer_does_not_inherit_the_submitters_pin` | per-row observer pin; 16T gets none despite an exported value |
| `test_declared_observer_pins_only_the_recorder_for_1_4_16_threads` | real thread rows, real `run.sbatch`: only the recorder is `taskset` to the row's observer |
| `test_shell_scripts_never_apply_the_recorder_pin_to_the_measured_command` | source check of `common.sh` and `pinned.sh` |
| `test_dry_run_never_submits_even_smoke` | successful dry run calls no sbatch |
| `test_submit_requires_matching_dry_run_receipt` | missing or mismatched receipt calls no sbatch |
| `test_missing_records_stops_before_sbatch` | no record to estimate from -> exit `4`, no sbatch |
| `test_newer_partial_record_falls_back_to_complete_record` | newer partial smoke record skipped, older complete record used -> success |
| `test_record_missing_production_engine_stops_before_sbatch` | record omits a production engine -> exit `4`, no sbatch |
| `test_failed_timing_row_stops_before_sbatch` | a failed/invalid timing row in the record -> exit `4`, no sbatch |
| `test_missing_required_argument_exits_2_without_sbatch` | missing `--vendor` and missing profile `cell` -> exit `2`, no sbatch |
| `test_validator_failure_blocks_production_submission` | smoke COMPLETED but validator NG -> exit `6`, prints smoke job id and first validator error, no production sbatch |
| `test_failed_smoke_job_blocks_production_submission` | smoke `FAILED` -> exit `5`, prints failing job id, no production sbatch |
| `test_happy_path_smoke_is_smallest_auto_cell_and_production_chains_afterok` | auto-selected smallest grid cell; completed smoke ID never used as a dependency; later production jobs chained afterok; same argv builder for smoke/production |

Existing gates remain unchanged: `python3 -m unittest discover -s tests -v`,
`tests/test_evo2_sbatch.py`, and the other repository test suites.

## Local verification commands

- `python3 -m unittest tests/test_submit_evo2_preflight.py -v` (offline)
- `python3 -m unittest tests/test_evo2_sbatch.py -v` (existing evo2 wrapper suite)
- `python3 -m unittest tests/test_submit_evo2_preflight.py tests/test_evo2_sbatch.py tests/test_ohtaka_campaign.py tests/test_pre_commit.py -q` (focused regression suite)
- `python3 -m py_compile scripts/submit/preflight_core.py scripts/submit/submit-evo2 tests/test_submit_evo2_preflight.py`
- `bash -n scripts/evo2/run.sbatch scripts/evo2/common.sh`
- `git diff --check`
- Full `python3 -m unittest discover -s tests -v` is left to CI.

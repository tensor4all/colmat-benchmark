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

The large suite needs no flag:

```sh
scripts/submit/submit-evo2 --suite colmat-kernels-large --vendor mkl \
  --dry-run-receipt "$HOME/evo2-preflight.receipt" --dry-run
```

## Regimes

Without `--regimes`, a suite measures its `default_regimes` from the host profile
(`scripts/submit/hosts/evo2.json`), or every declared regime if it has none. A default that is used
is named on stderr (`default_regimes suite=... regimes=...`).

| suite | measured without `--regimes` | declared but not in the default |
| --- | --- | --- |
| `colmat-kernels` | every declared regime | none |
| `colmat-kernels-large` | `linalg-large`, `gemm-large`, `linalg-boundary` | `linalg-big`, `gemm-huge` (adoption-only) |

`--regimes` replaces the default for every selected suite, so each selected suite must declare each
name. `linalg-big` and `gemm-huge` are reached only by naming them, and are refused until the
preflight has a timing for them (below).

Verified excluded grid unit counts for `colmat-kernels-large`:

| vendor arm | `linalg-big` | `gemm-huge` |
| --- | ---: | ---: |
| MKL | 360 | 36 |
| OpenBLAS | 108 | 36 |
| AOCL | 360 | 36 |

## What the preflight needs

- A recorded run under `record_dir.history` (default `data/results`) for the same target profile,
  suite and vendor, with every production engine for that vendor and `run0-*.csv` files.
- Preferably one record whose declaration covers every selected (regime, family, shape, dtype,
  order, thread count) unit.
- Otherwise, one partial record. Only the one with the most coverage (newest on a tie) is tried: if
  it is unusable the preflight refuses and does not move on to another partial record. Each missing
  unit needs a measured donor in that record with the same regime, family and dtype. A donor from
  another regime is never used.

Among those, donors with the unit's thread count and order are preferred, then donors with its
thread count, then any. A missing unit takes the slowest donor's time, multiplied by the ratio of
operation counts when the unit is larger (never scaled down): `d^3` for a square shape `d`,
`M*N*min(M,N)` for `MxN`, `M*K*N` for a `gemm` triple. A donor on more threads than the unit is also
multiplied by the thread ratio. Skipped rows carry no time, so a regime, family and dtype whose
measured units were all skipped has no donor. The line `bootstrap_estimate ... imputed=N of M`
reports the imputation, and an over-limit refusal says when it rests on imputed units.

An imputed time is a bound for refusing, not a prediction: extrapolating from a small shape by the
cube can be several times too high.

## What a refusal means

Exit `4` means nothing was submitted, including the smoke. The message says which case it is:

| message | meaning | what to do |
| --- | --- | --- |
| `no recorded run ... matches` | no history for this profile, suite and vendor | record one |
| `no measured donor for (...)` | the record has no timing in that regime for the named unit | leave the regime out, or record it |
| `no usable record covers the production grid; newest: ...` | the records tried lack an engine, row or CSV, or hold a failed row | fix or re-record the named record |
| `alone requires` or `split plan printed` | the estimate exceeds the partition maximum | select fewer regimes; split submission is not implemented |

`--suite` and `--vendor` are required (comma-separated or repeated; `all` expands the host
profile's list). There is no cell option: the smoke cell is selected mechanically from the grid
definition. On success stdout is exactly the parseable lines `smoke_job_id=<id>` and one
`production_job_id=<id>` per production job; progress goes to stderr. A walltime shortage prints
`split_plan ...` lines to stdout and stops before any `sbatch`.

## A suite with no recorded run

`grid.suites_order` lists `colmat-kernels-ql-polar`, so `submit-evo2 --suite all` includes it. Until
it has a recorded run for each selected vendor, that invocation stops at the walltime estimate
before any `sbatch`; name the recorded suites (`--suite colmat-kernels,colmat-kernels-large`)
instead.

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

## One job per thread count (#354)

Job 1015 (`large-aocl`, every thread row in one job) hit the 12 h limit. Each (suite, vendor) is
submitted as one exclusive job per thread count, named `...-<cell>-<vendor>-<T>t`. The job passes
`--threads <T> --regimes <comma-separated regimes>` and the recorder keeps its per-regime CSV names.
The 12 h cap is unchanged. Each job gets the observer CPUs of its thread row as
`EVO2_RECORDER_TASKSET`, because the recorder refuses to share the measured CPUs. A row with no
observer (16T) gets none, even if the submitter's shell exports one. The pin covers the recorder
only; the measured command is bound by Slurm (`placement: allocated`).

The jobs form one `afterok` chain across every selected suite and vendor, ordered by suite, vendor,
thread count. Its length is the number of production dry-run lines: the large suite at 4/8/16T
has three jobs per vendor arm, and the full small suite has four. A job that fails leaves every
later job in the chain pending.

The dry run prints the estimated `--time` for each job. Preflight sums the model for the selected
regimes in that thread row before applying overhead, safety factor, and rounding once. It reads
one history record (see [What the preflight needs](#what-the-preflight-needs)), using its `run0`
CSVs to model the production repeats; it does not join separate records.

Every split job records with `--no-publish`: its run covers part of the declaration, and published
by itself it would take the page path of the run before it. **Nothing in this repository yet joins
the per-job runs into the single run a page is generated from**, so these jobs record evidence but
do not produce a page.

`scripts/evo2/estimate_leftover.py <directory of run*.csv>` prints a per-thread-count, per-size
estimate from the CSVs a timed-out job left behind. For job 1015 each surviving pair has one
`run0` CSV, extrapolated to three repeats. Its per-size limits are diagnostic, not the grouped
production `--time`; missing sizes are not estimated. Give it one job's own run
directory: the `observed` column is the gap between successive CSV mtimes in the whole directory,
so files from several jobs make it include the time between them.

Every row runs in this order. Any failure exits non-zero immediately and no later `sbatch` runs.

| # | check | what the script does automatically | failure exit |
| --- | --- | --- | --- |
| 0 | CLI arguments | requires `--suite` and `--vendor`; refuses unknown suites/vendors | `2` |
| 1 | pin reachability | checks the harness HEAD, `pins/colmat.rev`, `pins/upstream-faer.rev`, and the toolkit commit in `requirements.txt`. For each checkout use its GitHub `origin` (for the upstream baseline, the GitHub materialization made by `scripts/setup_extern_deps.sh`); for the toolkit use the URL in `requirements.txt`. Read the default branch with `gh api repos/<owner>/<repo> --jq .default_branch`, explicitly `git fetch --no-tags <url> <branch>`, check the resolved pin's type with `git cat-file -t`, then run `git merge-base --is-ancestor <pin> FETCH_HEAD`. Each job checkout must pass the same reachability checks and match the harness and library pins. A feature-branch-only commit or unrecognized origin fails closed. | `3` |
| 1a | `campaign_toolkit` import / placement gate | runs the placement-resolution probe (`campaign_toolkit.descriptor` + `allocation.PLACEMENTS`) under the target interpreter before any sbatch; an interpreter that cannot import the toolkit or resolve placement stops the run; the exact interpreter path is exported as `EVO2_PYTHON` to both smoke and production (launch the preflight from the environment installed from `requirements.txt`)  | `8` |
| 1b | host profile / job fields | requires metadata (`cell`, grid file) and every named sbatch field (`cell`, `vendor`, `suite`, `checkout`, `walltime`, `script`, `job_name`); refuses unknown cells/vendors | `2` |
| 2 | walltime estimate | reads a recorded run matching profile / suite / vendor under `record_dir.history` (one whose declared grid covers the selected grid, else one partial record with same-regime donors), aggregates the `run0-*.csv` rows into selectable grid units using the production timing budget (`safety/fixed/round_up` and `production_timing`), and checks the partition maximum. A missing or unusable record, a missing donor or insufficient headroom stops before any `sbatch` | `4` |
| 3 | smoke cell selection | from the suite YAML grid declaration, evaluates every `(regime, family, shape n, dtype, order, threads)` cell, sorts by work (`m*n*k`; square families `n^2`) then threads then declaration order, takes the literal minimum (no hard-coded cell id; no CLI cell option), and passes its filters (`--regimes --families --shapes --dtypes --threads --layout --no-publish`) to the **same** `scripts/evo2/run.sbatch` command builder used for production, with the short smoke walltime. The recorder's observer CPUs are derived from the profile's `thread_rows` in `benchmarks/profiles.yaml` and passed as `EVO2_RECORDER_TASKSET` (1T smoke recorder pinned to CPUs 8-15); `scripts/evo2/common.sh` applies that pin only to the recorder. The recorder shim checks `--layout` against the suite, requires `--no-publish`, sets `FBENCH_ORDER` to that single layout, and records it as the run's `run_spec.order` (with `covers_declared_suite: false`), so the declared grid is the one the verification census ran | `2` |
| 4 | smoke accounting verdict | submits the smoke job (or reuses an existing `--smoke-job <id>`), inspects `scontrol show config` for `AccountingStorageType`: when accounting storage is disabled (`(null)` / `none` / `accounting_storage/none`), reads `JobState` and `ExitCode` from `scontrol show job -o <id>` (jobs remain visible for `MinJobAge`, 86400 s on evo2) and never calls `sacct`; otherwise reads `sacct -j <id> --format=JobID,State,ExitCode -P -X -n`. Requires terminal state `COMPLETED` and exit code `0:0` (pending/running states wait inside the script; unparseable/absent output or any non-zero exit fails closed) | `5` |
| 5 | smoke output validation | requires exactly one `run.yaml` under the smoke checkout's record directory in a directory ending with `-j<smoke_id>` (new for a freshly submitted job; existing output is allowed for `--smoke-job`) and calls the existing `campaign_toolkit.validate_run.validate` (the repo's `scripts/validate_run.py` logic, imported rather than reimplemented) on it; no report/second schema implementation. A failure prints the smoke job id and the first validator error and stops | `6` |
| 6 | production submission | one job per suite, vendor and thread count (above); submits the first production job only after smoke accounting and validation pass; each later production job gets `--dependency=afterok:<previous production job id>` at `sbatch` time. Prints only the smoke and production job id lines on success | `7` |

Smoke failure and production chaining are structural: the script waits for the smoke job, judges
`COMPLETED`/exit 0, validates its output, and only then submits production jobs. Do not use `afterok` on an already-completed
job on evo2; check the smoke exit code with `scontrol show job -o <id>` (when `AccountingStorageType` is disabled, as on evo2) or `sacct` (when accounting storage is enabled). Slurm rejects
`scontrol update JobId=<id> TimeLimit=<time> Dependency=afterok:A:B` in one command.
This script sets time and dependencies in `sbatch`, not `scontrol update`.

## sbatch argv assembly

The core builds the argv from named fields; `run.sbatch` is never invoked by hand, and a missing
required named field exits `2` before `sbatch`. For evo2 the builder produces:

```text
sbatch --parsable --partition=bench --nodes=1 --ntasks=1 --cpus-per-task=16 --exclusive \
  --chdir=<work_root>/<cell>-<vendor> \
  --job-name=<prefix>[-smoke]-<cell>-<vendor>[-<T>t] \
  --time=<HH:MM:SS> [--dependency=afterok:<previous-production-job>] \
  scripts/evo2/run.sbatch <cell> <vendor> -- <smoke grid filters | --threads <T> --regimes <comma-separated regimes> --no-publish>
```

The smoke job uses the same base args, script, checkout, cell/vendor positional pair and builder;
only the walltime, job-name suffix, absence of a dependency and the passthrough
differ. Production jobs after the first add `--dependency=` at submit time. The script requires each requested
checkout directory to exist before calling `sbatch` (fail-closed `2`).

## Walltime estimate and split plan

A record whose declared `run_spec` covers every selected grid unit is preferred, so a newer partial
smoke record does not replace it. Each selected unit that the record declares must have rows in
its `run0-*.csv` files. Unselected units need rows only to qualify as donors. Rows are aggregated by selectable grid unit `(regime, family, shape, dtype, order, threads)` before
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
split_plan suite=<suite> vendor=<vendor> job=<n> cells=<n> imputed=<n> walltime=<HH:MM:SS> keep=<JSON array> defer=<JSON array>
```

and exits `4` without submitting. `keep` lists the exact cells in this chunk (including
all-skipped cells at zero estimated cost); `defer` lists the cells still to assign after it.
A cell that alone exceeds the cap is refused with its identity, required time, and cap, without
emitting a chunk. The other exit `4` cases are listed under
[What a refusal means](#what-a-refusal-means).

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

`tests/test_submit_evo2_preflight.py` fakes `sbatch`, `sacct`, `scontrol` and the validator in a temporary
directory (no real Slurm, no allocation, no network):

| test | case |
| --- | --- |
| `test_scontrol_fallback_when_accounting_storage_disabled_never_calls_sacct` | `scontrol show config` reports `AccountingStorageType = (null)` -> reads `JobState`/`ExitCode` from `scontrol show job -o <id>`, never calls `sacct` |
| `test_scontrol_fallback_fails_closed_on_bad_or_absent_output` | `FAILED`, non-zero/signal exit, absent/purged job, empty/wrong-id/missing-field/malformed `ExitCode` -> exit `5`, no production sbatch, no `sacct` |
| `test_scontrol_show_config_error_fails_closed_before_smoke_sbatch` | failing or incomplete `scontrol show config` -> exit `5` before smoke sbatch |
| `test_scontrol_accounting_enabled_uses_sacct_not_scontrol_show_job` | `AccountingStorageType = accounting_storage/slurmdbd` -> uses `sacct`, skips `scontrol show job` |
| `test_reuse_smoke_job_skips_duplicate_sbatch_and_judges_via_scontrol` | `--smoke-job <id>` reuses existing queued smoke without duplicate sbatch, judges via `scontrol`, validates output, submits production chain |
| `test_reused_smoke_ignores_fresh_manifest_from_another_job` | reused smoke validation uses the manifest for the requested job, not a newer manifest from another job |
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
| `test_default_regimes_apply_without_the_flag_and_refusal_stays` | default set used without `--regimes`, same receipt as naming it; naming an unrecorded regime -> exit `4` |
| `test_default_regimes_must_be_declared_by_the_suite` | a default that is not a list, or names an undeclared regime -> exit `2` |
| `test_evo2_large_default_leaves_out_only_the_adoption_tiers` | the real profile and suite: only `linalg-big` and `gemm-huge` are outside the default |
| `test_scaling_work_is_cubic_for_every_shape_form` | operation counts for square, rectangular and `gemm` shapes |
| `test_bootstrap_scales_a_square_linalg_donor_by_the_cube` | a 32 -> 128 imputation is scaled 64 times |
| `test_only_one_partial_record_is_tried` | the best partial record fails -> exit `4`; a second usable partial is not tried |
| `test_single_imputed_cell_over_limit_says_it_is_an_estimate` | an imputed cell over the cap is named as a bootstrap estimate |
| `test_donor_matches_threads_and_order_before_falling_back` | donor preference by thread count and order; thread-ratio slowdown |
| `test_all_skipped_donor_group_is_refused_with_the_reason` | only skipped donors -> exit `4` with the reason |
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

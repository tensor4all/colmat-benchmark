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
  suite and vendor, with every production engine for that vendor and run CSV result files
  (`run0-*.csv` when present, falling back to other `runN-*.csv` files when no `run0-*.csv` exists).
- Preferably a record whose declaration covers every selected (regime, family, shape, dtype,
  order, thread count) unit; complete records are tried first, newest first.
- Otherwise, partial records are walked in coverage order (fewest missing selected units first,
  newest first on ties) until one is usable and supplies a measured donor in the same record with
  the same regime, family and dtype for every missing unit. A donor from another regime is never
  used, and preflight refuses only when no candidate record succeeds (reporting only the
  highest-ranked candidate's failure reason).

Among those, donors with the unit's thread count and order are preferred, then donors with its
thread count, then any. A missing unit takes the slowest donor's time, multiplied by the ratio of
operation counts when the unit is larger (never scaled down): `d^3` for a square shape `d`,
`M*N*min(M,N)` for `MxN`, `M*K*N` for a `gemm` triple. A donor on more threads than the unit is also
multiplied by the thread ratio. Skipped rows carry no time, so a regime, family and dtype whose
measured units were all skipped has no donor. Whenever any unit is imputed for a `(suite, vendor)`
pair, preflight prints to stdout (in both `--dry-run` and live submission, and before any
`split_plan` lines on walltime shortage):

```text
bootstrap_estimate suite=<suite> vendor=<vendor> source=<run.yaml> imputed=<N> of <M> walltime=<HH:MM:SS>
```

where `walltime` is the longest per-thread-row estimate for that pair; an over-limit refusal also
states when it rests on imputed units.

An imputed time is a bound for refusing, not a prediction: extrapolating from a small shape by the
cube can be several times too high.

## What a refusal means

Exit `4` means nothing was submitted, including the smoke. The message says which case it is:

| message | meaning | what to do |
| --- | --- | --- |
| `no recorded run ... matches` | no history for this profile, suite and vendor | record one |
| `no usable record covers the production grid; best candidate: ... has no measured donor for (...)` | no candidate record succeeded; reports only the highest-ranked candidate's failure (its first missing timed same-regime donor unit, affected unit counts, and that skipped rows carry no time; lower-ranked candidates may have failed for other reasons and are not listed) | leave the regime out, or record it |
| `no usable record covers the production grid; best candidate: ...` | no candidate record succeeded; reports only the highest-ranked candidate's failure (e.g. missing engine, row, or missing/unreadable CSV, or a failed/invalid timing row; lower-ranked candidates' failures are not listed) | fix or re-record the named record |
| `alone requires` | a single cell alone exceeds the partition maximum (exits `4` and prints no `split_plan` lines; notes when it rests on a bootstrap estimate) | leave the cell/regime out, or record it if imputed |
| `split plan printed` | a thread row's combined estimate exceeds the partition maximum while every individual cell fits (prints `split_plan ...` lines to stdout after any `bootstrap_estimate ...` lines and exits `4`; notes when bootstrap estimates are included) | select fewer regimes; split submission is not implemented |

`--suite` and `--vendor` are required (comma-separated or repeated; `all` expands the host
profile's list). There is no cell option: the smoke cell is selected mechanically from the grid
definition. When bootstrap imputation is used for any `(suite, vendor)`, stdout first prints one
`bootstrap_estimate suite=<suite> vendor=<vendor> source=<run.yaml> imputed=<N> of <M> walltime=<HH:MM:SS>`
line per bootstrapped pair (in `--dry-run`, on submission success, and before any `split_plan` lines
or over-cap refusal). On live submission success stdout then prints the parseable lines
`smoke_job_id=<id>` and one `production_job_id=<id>` per production job (progress goes to stderr).
On `--dry-run` success stdout prints `dry_run smoke=<cell> walltime=<HH:MM:SS>` and one
`dry_run suite=...` line per production job. When a thread row exceeds the partition maximum and
every individual cell fits, preflight prints `split_plan ...` lines to stdout (after any
`bootstrap_estimate ...` lines) and exits `4` before any `sbatch`; when a single cell alone exceeds
the cap, preflight exits `4` with `alone requires` and prints no `split_plan` lines.

## A suite with no recorded run

`grid.suites_order` lists `colmat-kernels-ql-polar`, so `submit-evo2 --suite all` includes it. Until
it has a recorded run for each selected vendor, that invocation stops at the walltime estimate
before any `sbatch`. Use `--suite all --skip-suite colmat-kernels-ql-polar` to plan and submit only
small and large. Repeat `--skip-suite` to exclude multiple suite IDs, and use the same selection
for the dry run and submission. Unknown suite IDs and an empty selection are errors.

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
- `--host` selects a bench host from `campaign_toolkit/hosts.yaml` (default `evo2`); the
  local hostname is checked against that entry and a mismatch fails closed with exit `2`. The
  host table entry takes precedence over any `sbatch.work_root` in the profile. `--work-root` is
  optional and defaults to the host's work root / campaign directory (`$HOME/work/colmat-evo2` on
  `evo2`), refusing any path outside a campaign directory under the host's work root.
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

The six-cell first small set of #84 (`ql`, `rq`, `lq`, `qp3`, `polar_svd`, `polar_qdwh` on the
small square shape `64`, `f64`, `1T`, both orders, one vendor arm) uses
`scripts/evo2/submit_ql_polar_small.py`: one `--exclusive` `scripts/evo2/run.sbatch ql-polar`
job per family, each filtering the existing suite with `--regimes ql-polar-square --shapes 64
--dtypes f64 --threads 1 --families <family> --no-publish`. `--dry-run` validates the suite,
profile, pins and checkout, then runs `sbatch --test-only` for all six jobs; `--submit` repeats
that dry run and chains the six jobs with `afterany` (never `afterok`). The checkout lives under
`--work-dir` (`ql-polar-<vendor>`) and writes its results there.

```sh
python3 scripts/evo2/submit_ql_polar_small.py --work-dir ~/work/p14.23-colmat84 --vendor mkl --dry-run
python3 scripts/evo2/submit_ql_polar_small.py --work-dir ~/work/p14.23-colmat84 --vendor mkl --submit
```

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

The jobs form one `afterany` chain (never `afterok`) across every selected suite and vendor, ordered
by suite, vendor, thread count. Its length is the number of production dry-run lines: the large
suite at 4/8/16T has three jobs per vendor arm, and the full small suite has four. An invalid or
refused cell is recorded as `"not run"` in the chain run record (`--run-record`, defaulting on live
submission to `<dry-run-receipt>.run.json`) and never stalls unrelated cells; a multi-cell overnight
chain requires at least two valid cells to stay queued (`--min-queued`, default `2`).

The dry run prints the estimated `--time` for each job. Preflight sums the model for the selected
regimes in that thread row before applying overhead, safety factor, and rounding once. It reads
one history record (see [What the preflight needs](#what-the-preflight-needs)), using its `run0-*.csv`
files (or falling back to other `runN-*.csv` files when no `run0-*.csv` exists) to model the
production repeats; it does not join separate records.

Every split job records with `--no-publish`: its run covers part of the declaration, and published
by itself it would take the page path of the run before it. The per-job runs are not published one
by one: `scripts/publish_report.py` takes several run directories and joins them into one page
(the pinned toolkit's multi-run joiner), and the evo2 `colmat-kernels-ql-polar` pages
(`result/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/7b9ad9af145a-0539947ffb75-{mkl,aocl}-timing-v2.md`)
were published that way from the archived 1/4/8/16T runs (j1932–j1935 for MKL, j1940–j1943 for
AOCL). The OpenBLAS arm has no joined page: the pinned joiner refuses its runs because
`vendor.procs` is 8 at 1/4/8T and 16 at 16T.

`scripts/evo2/estimate_leftover.py <directory of run*.csv>` prints a per-thread-count, per-size
estimate from the CSVs a timed-out job left behind. For job 1015 each surviving pair has one
`run0` CSV, extrapolated to three repeats. Its per-size limits are diagnostic, not the grouped
production `--time`; missing sizes are not estimated. Give it one job's own run
directory: the `observed` column is the gap between successive CSV mtimes in the whole directory,
so files from several jobs make it include the time between them.

Every row runs in this order. Any failure exits non-zero immediately and no later `sbatch` runs.

| # | check | what the script does automatically | failure exit |
| --- | --- | --- | --- |
| 0 | CLI arguments & ambient environment | loads the host profile, requires `--suite`, `--vendor`, and `--dry-run-receipt`, refuses unknown suites/vendors or invalid `--smoke-job` ids, and refuses ambient checkout/path overrides listed in `sbatch.refuse_env` | `2` |
| 1 | campaign pin reachability | checks the harness `HEAD`, `pins/colmat.rev`, `pins/upstream-faer.rev`, and the toolkit commit in `requirements.txt`. For each checkout uses its GitHub `origin` (for the upstream baseline, the GitHub materialization made by `scripts/setup_extern_deps.sh`); for the toolkit uses the URL in `requirements.txt`. Reads the default branch with `gh api repos/<owner>/<repo> --jq .default_branch`, explicitly runs `git fetch --no-tags <url> <branch>`, checks the resolved pin's type with `git cat-file -t`, then runs `git merge-base --is-ancestor <pin> FETCH_HEAD`. A feature-branch-only commit or unrecognized origin fails closed. | `3` |
| 2 | `campaign_toolkit` import / placement gate | runs the placement-resolution probe (`campaign_toolkit.descriptor` + `allocation.PLACEMENTS`) under the target interpreter before any per-job checks or `sbatch`; an interpreter that cannot import the toolkit or resolve placement stops the run; the exact interpreter path is exported as `EVO2_PYTHON` to both smoke and production (launch the preflight from the environment installed from `requirements.txt`) | `8` |
| 3 | host profile, suite grid & regimes | requires `sbatch.script` (the host table supplies `sbatch.work_root`), and each selected suite's metadata (`cell`, grid `file`, and valid `default_regimes` list if declared); rejects unknown cells, loads the suite YAML grid, and verifies that every requested or default regime is declared by the suite | `2` |
| 4 | per-job checkout pin reachability | checks each selected `(suite, vendor)` job checkout against `library.job_pin_checks` using the same reachability check as step 1 and verifying that it matches the harness `HEAD` and library/upstream pins | `3` |
| 5 | walltime estimate | reads recorded runs matching profile / suite / vendor under `record_dir.history`: tries complete records newest-first, else walks partial records by fewest missing selected units first (newest first on ties) until one is usable and supplies same-regime donors for every missing unit; aggregates `run0-*.csv` rows (falling back to other `runN-*.csv` files when no `run0-*.csv` exists) into selectable grid units using the production timing budget (`safety/fixed/round_up` and `production_timing`), prints `bootstrap_estimate ...` to stdout when imputation is used, and checks the partition maximum. No usable record or no candidate with donors stops with only the highest-ranked candidate's failure reason; a cell that alone exceeds the cap exits `4` with `alone requires` and prints no `split_plan` lines; an oversized thread row whose cells fit individually prints `split_plan ...` lines and exits `4`. Stops before any `sbatch` | `4` |
| 6 | production observer CPUs, sbatch arguments & checkouts | resolves each production thread row's observer CPUs (`EVO2_RECORDER_TASKSET`) from `benchmarks/profiles.yaml`, validates every production job's named sbatch fields (`cell`, `vendor`, `suite`, `checkout`, `walltime`, `script`, `job_name`), allowed cells/vendors, and `--exclusive` in `sbatch.base_args`, and requires every job checkout directory to exist | `2` |
| 7 | smoke cell selection & smoke arguments | from the selected suite YAML grid declarations, evaluates every `(regime, family, shape n, dtype, order, threads)` cell, sorts by work (`m*n*k`; square non-`gemm` families `n^2`) then threads then job/declaration order, takes the literal minimum (no hard-coded cell id; no CLI cell option), validates its layout (`c`/`f`), passes its filters (`--layout --regimes --families --shapes --dtypes --threads --no-publish`) to the **same** `scripts/evo2/run.sbatch` command builder used for production with the short smoke walltime, checks `record_dir.job_template`, and derives the smoke recorder's observer CPUs from `benchmarks/profiles.yaml` (`EVO2_RECORDER_TASKSET`; 1T smoke recorder pinned to CPUs 8-15 on evo2, applied only to the recorder by `scripts/evo2/common.sh`). The recorder shim checks `--layout` against the suite, requires `--no-publish`, sets `FBENCH_ORDER` to that single layout, and records it as the run's `run_spec.order` (with `covers_declared_suite: false`), so the declared grid is the one the verification census ran | `2` |
| 8 | dry-run receipt | hashes the full preflight state and per-job production sbatch argvs. In `--dry-run`, writes `--dry-run-receipt`, prints `dry_run smoke=...` and `dry_run suite=...` lines, and exits `0` without calling Slurm. In live submission, requires every production job to have a matching line in `--dry-run-receipt` before probing Slurm or calling `sbatch` (and re-checks each job's line immediately before submitting it) | `2` |
| 9 | Slurm accounting storage probe | before smoke `sbatch` (or `--smoke-job` polling), inspects `scontrol show config` for `AccountingStorageType` to choose between `scontrol show job -o <id>` (when disabled: `(null)` / `none` / `accounting_storage/none`) and `sacct`. Fails closed before `sbatch` if `scontrol show config` fails or omits `AccountingStorageType` | `5` |
| 10 | smoke submission & accounting verdict | submits the smoke job (or reuses `--smoke-job <id>` without calling `sbatch`), then judges it with the backend chosen in step 9: reads `JobState` and `ExitCode` from `scontrol show job -o <id>` when accounting storage is disabled (jobs remain visible for `MinJobAge`, 86400 s on evo2) and never calls `sacct`; otherwise reads `sacct -j <id> --format=JobID,State,ExitCode -P -X -n`. Requires terminal state `COMPLETED` and exit code `0:0` (pending/running states wait inside the script; unparseable/absent output or any non-zero exit fails closed) | `7` (`sbatch`) / `5` (accounting) |
| 11 | smoke output validation | requires exactly one `run.yaml` under the smoke checkout's record directory in a directory ending with `-j<smoke_id>` (new for a freshly submitted job; existing output is allowed for `--smoke-job`) and calls the existing `campaign_toolkit.validate_run.validate` (the repo's `scripts/validate_run.py` logic, imported rather than reimplemented) on it; no report/second schema implementation. A failure prints the smoke job id and the first validator error and stops | `6` |
| 12 | production submission & reconciliation | one job per suite, vendor and thread count (above); re-checks each job's dry-run receipt line immediately before submitting; submits the first valid production job only after smoke accounting and validation pass; each later valid production job gets `--dependency=afterany:<previous valid production job id>` at `sbatch` time (never `afterok`) so a single refused, cancelled, missing, or failed cell does not block subsequent rows; submit-evo2 is not covered by the jobs.tsv runtime guard below (its chain is tracked in the JSON run record rather than a jobs.tsv ledger). Enforces at least `--min-queued` (default `2`) valid cells queued overnight, writes the initial chain run record (`--run-record` / `<dry-run-receipt>.run.json`), then reconciles every submitted production job to a terminal verdict from the backend selected in step 9 (`scontrol show job -o` when accounting storage is disabled, else `sacct`) and to the presence of a row in that job's record `run.yaml`. Any cell that is not running (refused, cancelled, missing, or ended without producing a row) is recorded as `"not run"` in the chain run record, never `"failed"` and never silently dropped; if any submitted production cell ends abnormal (non-zero Slurm state, cancelled, missing, no row, failed row, or reconciliation timeout), the reconciled run record is written and the command exits `9`. Otherwise prints `smoke_job_id=<id>`, one `production_job_id=<id>` per submitted production job, and `not_run_cell=<id>` for any refused cell (preceded by any `bootstrap_estimate ...` lines already emitted in step 5 when a partial record was bootstrapped) | `7` (`sbatch` / `--min-queued`) / `2` (receipt) / `9` (abnormal production cell) |

Smoke failure and production chaining are structural: the script waits for the smoke job, judges
`COMPLETED`/exit 0, validates its output, and only then submits production jobs. Do not use `afterok` on an already-completed
job on evo2; check the smoke exit code with `scontrol show job -o <id>` (when `AccountingStorageType` is disabled, as on evo2) or `sacct` (when accounting storage is enabled). Slurm rejects
`scontrol update JobId=<id> TimeLimit=<time> Dependency=afterok:A:B` in one command.
This script sets time and dependencies in `sbatch`, not `scontrol update`.

### Runtime chain stop on a repeated failure (owner instruction 2026-12-29 10:15 JST)

A cell that fails twice for the same reason stops the chain. Because evo2 chains are submitted up
front with `afterany`, the rule acts at cell runtime: every per-cell sbatch wrapper sources
`common.sh`, which sources the shared helper `submit_guard_common.sh` and installs an exit hook when
`EVO2_CHAIN_JOBS_TSV` names the campaign `jobs.tsv` (all shell `submit_*.sh` scripts and
`submit_ql_polar_small.py` / `submit-evo2-new-suite` pass it through `--export` or the job env).
Manual `sbatch` calls, dry runs and jobs without that variable are unchanged. The generic
`submit-evo2` entry point keeps its chain in the JSON run record (`--run-record`) rather than a
`jobs.tsv` ledger, so this jobs.tsv-based hook does not apply to it.

On a non-zero cell exit the hook writes its failure signature (exit code plus a normalized
one-line stderr reason) to `<jobs.tsv>.failures.tsv` next to `jobs.tsv` and compares it with the
immediately preceding cell row in `jobs.tsv`. If the signature is identical (same exit code and
same normalized reason), the hook runs `scancel` on every remaining downstream job id recorded in
`jobs.tsv` and appends a comment line to `jobs.tsv`:

```text
# chain stopped: repeat failure job=<id> prev=<id> next=<id>... reason=<one-line reason>
```

A chain that stopped therefore shows that line in its `jobs.tsv` (the downstream rows stay as
submitted ids, now cancelled) and the failed signatures in `jobs.tsv.failures.tsv`. A clean exit 0
records nothing and cancels nothing; two different failures (different reason or exit code) only
record their own signatures and let the chain continue. `tests/test_evo2_chain_stop.py` exercises
this with fake `sbatch`/`scancel`/`scontrol` binaries and no Slurm or evo host.

## sbatch argv assembly

The core builds the argv from named fields; `run.sbatch` is never invoked by hand, and a missing
required named field exits `2` before `sbatch`. For evo2 the builder produces:

```text
sbatch --parsable --partition=bench --nodes=1 --ntasks=1 --cpus-per-task=16 --exclusive \
  --chdir=<work_root>/<cell>-<vendor> \
  --job-name=<prefix>[-smoke]-<cell>-<vendor>[-<T>t] \
  --time=<HH:MM:SS> [--dependency=afterany:<previous-production-job>] \
  scripts/evo2/run.sbatch <cell> <vendor> -- <smoke grid filters | --threads <T> --regimes <comma-separated regimes> --no-publish>
```

The smoke job uses the same base args, script, checkout, cell/vendor positional pair and builder;
only the walltime, job-name suffix, absence of a dependency and the passthrough
differ. Production jobs after the first add `--dependency=` at submit time. The script requires each requested
checkout directory to exist before calling `sbatch` (fail-closed `2`).

## Walltime estimate and split plan

Records whose declared `run_spec` covers every selected grid unit are tried first (newest first),
so a newer partial smoke record does not replace a usable complete record. If no complete record is
usable, partial records are walked from fewest missing selected units to most (newest first on
ties) until one is usable and supplies same-regime donors for every missing unit, printing a
`bootstrap_estimate ...` line to stdout. Each selected unit that the record declares must have rows
in the selected run CSV files (`run0-*.csv` when present, falling back to other `runN-*.csv` files
when no `run0-*.csv` exists). Unselected units need rows only to qualify as donors. Rows are
aggregated by selectable grid unit `(regime, family, shape, dtype, order, threads)` before
splitting, and the production timing budget is used:

```text
timing       = walltime.production_timing ({aa: 3, reps: 5, prime_ms: 250} on evo2)
unit_seconds = timing.aa * (timing.prime_ms / 1000 + timing.reps * total_ms / 1000)
required     = round_up(fixed_overhead_sec + safety_factor * sum(unit_seconds), round_up_sec)
```

Defaults in `scripts/submit/hosts/evo2.json`: `safety_factor=2.0`, `fixed_overhead_sec=3600`,
`round_up_sec=300`, `max_sec=43200` (12 h), `smoke_sec=3600`. If `required > max_sec`, preflight
first checks every individual cell in the oversized thread row: a cell that alone exceeds `max_sec`
exits `4` immediately with `alone requires` (naming its identity, required time, bootstrap-estimate
note if imputed, and cap) and prints no `split_plan` lines. Otherwise, the script greedily chunks
the ordered grid units into jobs that fit, prints one line per chunk with the full boundary
identity:

```text
split_plan suite=<suite> vendor=<vendor> job=<n> cells=<n> imputed=<n> walltime=<HH:MM:SS> keep=<JSON array> defer=<JSON array>
```

and exits `4` without submitting. `keep` lists the exact cells in this chunk (including
all-skipped cells at zero estimated cost); `defer` lists the cells still to assign after it.
The other exit `4` cases are listed under
[What a refusal means](#what-a-refusal-means).

Plans are diagnostic only. Split-chunk submission with distinct job, log, and result paths
and `afterany` chaining is not implemented (the size and thread-count split above is separate and
is submitted). The pinned campaign-toolkit lacks an exact cell
selector over `(regime, family, shape, dtype, order, threads)` for arbitrary subsets.

No live evo2 smoke was run: the previously attempted pin `a7fa1245` was not reachable from
campaign-toolkit `main`. That blocked attempt is distinct from this head's `requirements.txt`
toolkit pin. The rows are fixture evidence only.

## Exit codes

| code | meaning |
| --- | --- |
| `0` | `--dry-run`: static preflight passed and the dry-run receipt was written without calling Slurm; live submission: smoke passed validation and all submitted production jobs reconciled to `completed` with a row in their record `run.yaml` |
| `2` | usage / missing required argument / missing or mismatched dry-run receipt / invalid host profile or grid |
| `3` | harness or pin is not a commit reachable from the freshly fetched default branch, or its repository/default branch cannot be verified |
| `4` | walltime cannot be estimated from records, a single cell alone exceeds the partition maximum (exits with `alone requires` and prints no `split_plan` lines), or a thread row exceeds the partition maximum (`split_plan` lines printed) |
| `5` | Slurm accounting storage probe failed before smoke `sbatch`, or smoke job failed accounting (`FAILED`, timeout, non-zero exit, accounting error) |
| `6` | smoke job COMPLETED but produced no new run or its output failed the validator |
| `7` | `sbatch` failed, returned no/invalid job id, or left fewer than `--min-queued` valid cells queued |
| `8` | campaign_toolkit import / placement-resolution gate failed under the target interpreter |
| `9` | one or more submitted production jobs ended abnormal (failed, cancelled, missing/purged, no row in `run.yaml`, failed row, or reconciliation timeout); every submitted cell is reconciled and recorded in the chain run record before exiting |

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
| `test_bootstrap_estimator_ratios_for_cubic_and_rectangular_doubling` | exact estimator ratios for `linalg-big` `2048 -> 4096` (`8x`), `linalg-boundary` `255 -> 513` (`(513^3)/(255^3)`), rectangular `m*n*min(m,n)` (`256x128 -> 512x256` at `8x`, `256x128 -> 256x256` at `4x`, `256x128 -> 384x192` at `3.375x`, and `256x192 -> 384x256` at `8/3`), and GEMM `1024^3 -> 2048^3` (`8x`) |
| `test_bootstrap_scales_a_square_linalg_donor_by_the_cube` | a 32 -> 128 imputation is scaled 64 times |
| `test_partial_records_walk_past_unusable_and_missing_donor_candidates` | walks past a failed record or a wider partial missing a regime donor to the next usable partial record; fails with `EXIT_WALLTIME` only when no partial record can serve as a donor |
| `test_unreadable_csv_falls_back_to_lower_ranked_record_or_exits_4` | invalid UTF-8 / unreadable CSV in a higher-ranked record falls back to a usable lower-ranked record, or exits `4` with the highest-ranked failure reason and no traceback when none is usable |
| `test_single_imputed_cell_over_limit_says_it_is_an_estimate` | an imputed cell over the cap is named as a bootstrap estimate |
| `test_donor_matches_threads_and_order_before_falling_back` | donor preference by thread count and order; thread-ratio slowdown |
| `test_all_skipped_donor_group_is_refused_with_the_reason` | only skipped donors -> exit `4` with the reason |
| `test_record_missing_production_engine_stops_before_sbatch` | record omits a production engine -> exit `4`, no sbatch |
| `test_failed_timing_row_stops_before_sbatch` | a failed/invalid timing row in the record -> exit `4`, no sbatch |
| `test_missing_required_argument_exits_2_without_sbatch` | missing `--vendor` and missing profile `cell` -> exit `2`, no sbatch |
| `test_validator_failure_blocks_production_submission` | smoke COMPLETED but validator NG -> exit `6`, prints smoke job id and first validator error, no production sbatch |
| `test_failed_smoke_job_blocks_production_submission` | smoke `FAILED` -> exit `5`, prints failing job id, no production sbatch |
| `test_happy_path_smoke_is_smallest_auto_cell_and_production_chains_afterany` | auto-selected smallest grid cell; completed smoke ID never used as a dependency; later production jobs chained `afterany` (never `afterok`); same argv builder for smoke/production |
| `test_five_cell_chain_*` (fake-Slurm chain resilience suite) | 5-cell chains with an invalid/refused/cancelled/missing/no-row cell in the middle: `afterany` only, `"not run"` in the run record (never `"failed"` or dropped), unrelated cells advance and finish, and `>= 2` valid cells stay queued overnight while work remains |

| `tests/test_evo2_chain_stop.py` | runtime chain stop with fake `sbatch`/`scancel`/`scontrol`: two consecutive identical failures `scancel` all downstream ids and append `chain stopped: repeat failure` to `jobs.tsv`; two different failures and a clean success do not stop; comma/whitespace `jobs.tsv` paths are refused before sbatch and all six submit scripts export `EVO2_CHAIN_JOBS_TSV` |

Existing gates remain unchanged: `python3 -m unittest discover -s tests -v`,
`tests/test_evo2_sbatch.py`, and the other repository test suites.

## Local verification commands

- `python3 -m unittest tests/test_submit_evo2_preflight.py -v` (offline)
- `python3 -m unittest tests/test_evo2_chain_stop.py -v` (runtime chain stop, fake Slurm binaries)
- `python3 -m unittest tests/test_evo2_sbatch.py -v` (existing evo2 wrapper suite)
- `python3 -m unittest tests/test_submit_evo2_preflight.py tests/test_evo2_sbatch.py tests/test_ohtaka_campaign.py tests/test_pre_commit.py -q` (focused regression suite)
- `python3 -m py_compile scripts/submit/preflight_core.py scripts/submit/submit-evo2 tests/test_submit_evo2_preflight.py`
- `bash -n scripts/evo2/run.sbatch scripts/evo2/common.sh`
- `git diff --check`
- Full `python3 -m unittest discover -s tests -v` is left to CI.

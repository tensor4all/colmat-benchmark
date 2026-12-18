# Tuning harness (stage 1): per-primitive candidate sweep

Stage 1 of the tuning harness ([`colmat-benchmark#152`](https://github.com/tensor4all/colmat-benchmark/issues/152)) measures **one BLAS-like primitive across declared candidates** and saves every raw sample so that an offline analysis script can derive per-CPU kernel/schedule crossovers from saved data alone.

This is separate from the publication suites under `benchmarks/suites/`. The sweep runner writes its run to `$PROBE_RESULTS_BASE/<grid-id>/<UTC-timestamp>/` (or to the directory `--out` names) and never into the harness checkout, so nothing lands in `data/` or `result/`; a recorded tuning result page is committed by hand under `data/tuning/<grid-id>/<date>/` (the canonical location, alongside `data/probes/` and `data/results/` evidence), and `scripts/tune_report.py` regenerates its `cells.csv`, `passes.csv` and `REPORT.md` tables from the committed per-job evidence. `result/` and `result/INDEX.md` are reserved for publication-suite pages under `benchmarks/suites/`; tuning pages are not publication-suite cells and are intentionally not indexed by `scripts/gen_index.py` (which keys on declared suites and the pins), so `data/tuning/<grid-id>/<date>/REPORT.md` and this guide are their entry points. It reuses the repository's existing infrastructure: `pins/colmat.rev`, `benchmarks/campaign.yaml`, `benchmarks/profiles.yaml`, `scripts/cpu_sets.py`, `benchmarks/scripts/pinned.sh`, `scripts/build_for_faer_rev.sh`, `scripts/pair_feature_arms.py`'s pairing rule, and `campaign_toolkit`.

## Files

| Path | Role |
|---|---|
| `benchmarks/tuning/gemm-f64.yaml` | Declared stage 1 grid for `colmat` `f64` GEMM |
| `fbench/src/bin/tune_gemm.rs` | Measurement binary (`colmat::linalg::matmul::matmul` with held team, pre-timing reference check, JSONL emitter) |
| `scripts/tune_sweep.py` | Sweep runner: parses the YAML grid, resolves CPU sets, builds via `build_for_faer_rev.sh`, runs through `pinned.sh`, writes `manifest.json` + `samples.jsonl` + `dropped.jsonl` |
| `scripts/tune_analyze.py` | Offline analyzer: computes per-cell winners under the pairing rule and prints crossovers per axis with deciding cells |
| `scripts/tune_report.py` | Regenerates a committed tuning result page (`cells.csv`, `passes.csv`, marked `REPORT.md` tables) from its committed `manifest.json`/`analysis.json`/`freq-*.csv`/`scontrol` evidence; `--write` or `--check` |

Stage 1 candidates are forced team widths (`kind: forced_width` only — `team-1`, `team-2`, `team-4`, `team-8`) through public `colmat::linalg::matmul::matmul` with a held `threadteam` team at `pins/colmat.rev`. Any other candidate `kind` (including `candidate_build`, or candidate-level `checkout`/`extra_features` keys) is refused by the stage 1 validator; a candidate build with `colmat-rs`'s tile-split ceiling disabled requires a `colmat-rs` revision and is a follow-up.

## Declared grid YAML format

Declared grids live under `benchmarks/tuning/<id>.yaml` (outside `benchmarks/suites/`, which is reserved for publication suites). A cell that is not declared is never timed.

Top-level keys:

- `schema_version`: `1`
- `id`: grid identifier (e.g. `gemm-f64`)
- `primitive`: primitive name (`gemm`)
- `dtype`: scalar type (`f64`)
- `default_profile`: hardware profile name from `benchmarks/profiles.yaml` (e.g. `evo2-zen5-16c`)
- `orders`: list of layout/stride specs (`f`/`c`, or `{name, order, ld_pad}` where `ld_pad` pads the leading dimension)
- `team_widths`: requested thread budgets (e.g. `[1, 2, 4, 8]`)
- `shapes`: mapping of group name -> list of `{m, n, k}` entries (`C[m,n] = A[m,k] * B[k,n]`)
- `candidates`: list of `{name, kind, forced_width, description}`. Stage 1 accepts only `kind: forced_width` (built from the single pinned binary); `kind: candidate_build` and candidate-level `checkout`/`extra_features` keys are refused until a candidate-build path is implemented as a follow-up. For a cell with `width_requested = W`, only candidates with `forced_width <= W` run (never oversubscribing the pinned CPU set)
- `repetitions`: `{sets, prime_ms, samples, min_sample_ms, max_samples, interleave}` (`rotate`, `abba`, or `fixed`)
- `noise_rule`: validated against the implemented pairing rule — `rule` must be `pair_feature_arms_v1`, `set_statistic` must be `median` or `min`, `spread` must be `range_over_median`, `require_non_overlapping_ranges` must be a boolean, `min_sets` must be an integer >= 1, and `min_ratio_margin` must be a finite number >= 0.0 (any other value is refused)
- `correctness`: validated against the implemented correctness gate — `reference` must be `naive_f64_gemm`, `tolerance_formula` must be `"tol * max(m, n, k) * max(frob(c_ref), 1.0)"`, `tol` must be a finite number > 0, and `on_failure` must be `drop_candidate_from_cell` (any other value is refused)

## How to run

Validate the grid and inspect the resolved CPU sets without building or measuring:

```bash
python3 scripts/tune_sweep.py --grid benchmarks/tuning/gemm-f64.yaml --profile evo2-zen5-16c --dry-run
```

Run a sweep on the target measurement host (after `./scripts/setup_extern_deps.sh`):

```bash
export PROBE_RESULTS_BASE=/path/outside/the/checkout/results
python3 scripts/tune_sweep.py \
  --grid benchmarks/tuning/gemm-f64.yaml \
  --profile evo2-zen5-16c
```

Optional filters (every filter value must be declared in the grid; overrides are recorded in `manifest.json`):

```bash
python3 scripts/tune_sweep.py \
  --grid benchmarks/tuning/gemm-f64.yaml \
  --profile evo2-zen5-16c \
  --widths 4,8 --groups square-small --orders f \
  --out /path/to/run-dir
```

Analyze saved data alone (no re-measurement):

```bash
python3 scripts/tune_analyze.py "$PROBE_RESULTS_BASE/gemm-f64/<timestamp>"
python3 scripts/tune_analyze.py "$PROBE_RESULTS_BASE/gemm-f64/<timestamp>" --json /tmp/analysis.json
```

Validate a saved run directory:

```bash
python3 scripts/tune_sweep.py --validate "$PROBE_RESULTS_BASE/gemm-f64/<timestamp>"
```

## Where data goes and raw schema

A run is written to `$PROBE_RESULTS_BASE/<grid-id>/<UTC-timestamp>/`: `--out` names the run directory directly, and without `--out` the results base must be set. Both follow the same rule as `scripts/probe_runner.py` - a run directory inside the harness checkout is refused, so a direct sweep never writes into `target/` (a recorded page is committed separately under `data/tuning/<grid-id>/<date>/`, the canonical location described above):

- `manifest.json` (`colmat-tune-manifest/1`): the full declared grid and its sha256, host record (`campaign_toolkit.hostinfo.collect()`), profile/placement/CPU sets and observed affinity, per-width `frequency` summary (an aggregate over the `(width, rep)` passes, not a per-cell value; sampled from the observer CPUs over `observed_cpus` from `Cpus_allowed_list` strictly during active cell execution — after `pinned.sh`'s pre-run idle gate plus a 50 ms settle and stopped on cell exit before `srun` teardown and `pinned.sh`'s post-run idle gate, at 50 ms intervals — recording `freq_khz.min`/`median`/`mean`, `below_floor` reps/cells, and `below_floor_count` against the profile's `min_freq_khz` recording threshold; drops below `min_freq_khz` emit a single `WARNING:` line to stderr and do not fail the job or validator), `colmat` + harness revisions (and whether `colmat` matches `pins/colmat.rev`), compiler target, binary sha256 hashes, overrides, counts, and any dropped candidates. When `--binary` is supplied without `--colmat-rev` or a git `--checkout`, `revisions.colmat.commit` (and every sample's `revisions.colmat`) is recorded as `"unknown"` with `matches_pin: false` rather than attributing the prebuilt binary to `pins/colmat.rev`.
- `samples.jsonl` (`colmat-tune/1`): one JSON object per timed sample containing `primitive`, `dtype`, `m`, `n`, `k`, `shape_group`, `row_stride`, `col_stride`, `strides` (`a`/`b`/`c`), `flags`, `candidate`, `width_requested`, `width_effective`, `isa`, `toolchain`, `binary_sha256`, `revisions` (`colmat`, `harness`, dirty flags), `scratch_bytes` (`null` when not exposed by the public API), `residual`, `rep`, `sample`, `ns`, and per-pass sampled `freq_khz_min`, `freq_khz_median`, `freq_khz_mean`, and `temp_max_c`.
- `dropped.jsonl` (`colmat-tune-drop/1`): one JSON object per candidate dropped by the pre-timing correctness gate, carrying cell/stride/flag/candidate metadata plus `isa`, `toolchain`, `binary_sha256`, `revisions` (`colmat`, `harness`, dirty flags — used by the analyser's mixed-run refusal), `rep`, `residual`, `tolerance`, `non_finite`, and `reason`. A failing candidate is never primed or timed on that cell.
- `guard-<W>T-rep<R>.log`, `affinity-<W>T-rep<R>.txt`, and `freq-<W>T-rep<R>.csv`: `pinned.sh` idle-guard logs, `/proc/self/status` `Cpus_allowed_list` sidecars, and per-pass `scaling_cur_freq`/hwmon temperature samples. The frequency and temperature measurements belong to the `(width, rep)` pass (`freq-<W>T-rep<R>.csv`, `manifest.frequency.sampling_rule`); every cell timed in that pass shares them, so they are not per-cell measurements.

## Pairing rule and crossovers

`scripts/tune_analyze.py` keeps sample loading (`load_run_data`) separate from manifest provenance (`load_run_provenance` / `RunProvenance`):

- Every sample and drop record is validated through `validate_sample_record` / `validate_drop_record`, including cross-checking `row_stride`, `col_stride`, and `strides.{a,b,c}` against `(m, n, k, order, ld_pad)`.
- Cell identity keys include `(revisions.colmat, isa, toolchain, binary_sha256)` (folding `binaries.pinned.sha256` from provenance), and inputs mixing records from different runs, multiple binaries in provenance, or `revisions.colmat == "unknown"` without a binary sha256 are refused so different revisions/ISAs/toolchains/binaries cannot silently produce a winner.
- Provenance (`manifest.json`: grid, host, revisions, binary hashes) is loaded only from `manifest.json` and never inferred from sample records; a missing or invalid manifest is reported explicitly in both the text report and the structured JSON output.

For each valid cell, `scripts/tune_analyze.py` reduces each `(cell, candidate, rep)` to one per-set time (`set_statistic`, `median` or `min`, default `median`) and applies `scripts/pair_feature_arms.py`'s rule across outer sets:

- `spread = (max - min) / median`
- Candidate A decisively beats B only when their `[min, max]` set ranges do not overlap and `median(B) / median(A) - 1 > max(spread(A), spread(B))`.
- A candidate wins a cell only if it decisively beats every other surviving candidate; otherwise the cell is `flat` (or `single` / `insufficient` / `all_dropped`).

Crossovers are reported along every applicable axis (`square_n`, `m`, `n`, `k`, `width_requested`, `order`), listing the deciding cells immediately before and after each winner transition plus any intervening flat cells.

# Probe harness: `colmat-probe/1` record schema and declared YAML grids

Implements [colmat-benchmark#267](https://github.com/tensor4all/colmat-benchmark/issues/267) on top
of the stage-1 tuning harness ([`docs/tuning-harness.md`](tuning-harness.md), #152) and the design
in `tensor4all/tensor4all-meta` `docs/design/colmat-benchmark-probes.md` §3–§4 and
`colmat-next-rs` `docs/design/kernel-selection.md` §6 and §8.2.

Every probe class shares **one flat record schema** (`colmat-probe/1`, a superset of
`colmat-tune/1`) and **one declared YAML grid schema** (`colmat-probe-grid/1`), reusing #152
(`scripts/tune_sweep.py`) and `campaign_toolkit` (`descriptor`, `hostinfo`, `frequency`,
`benchmarks/scripts/pinned.sh`).

## Files

| Path | Role |
|---|---|
| `scripts/probe_record.py` | `colmat-probe/1` schema, per-class validator, and read-only legacy readers for `colmat-tune/1` (#152) and `driver-bench/1` (#224) |
| `scripts/probe_grid.py` | `colmat-probe-grid/1` parser/validator, execution planner (reusing `tune_sweep` and `campaign_toolkit`), and `check_record_against_grid` verifier |
| `benchmarks/probes/*.yaml` | Declared YAML grids covering all 21 probe classes (`M`, `K1`–`K3`, `S1`–`S2`, `B1`–`B2`, `F1`–`F3`, `T1`, `T1c`, `T2`, `T3`, `T4`, `T4p`, `D`, `O`, `C`, `V`) |
| `tests/test_probe_harness.py` | Fixed-input tests for schema validation, legacy readers, counting-probe CI discipline, and grid membership enforcement |

## Record schema: `colmat-probe/1`

One flat JSON object per record (no per-class schema forks; class-specific requirements live in
`probe_record.CLASS_RULES`):

- **Identity & experiment:** `schema` (`"colmat-probe/1"`), `class` (one of the 21 classes),
  `probe`, `knob`, `knob_value`, `held_fixed` (mapping of pinned knobs).
- **Target & problem:** exactly one of `primitive` or `driver` (mutually exclusive), `dtype`, `m`,
  `n`, `k` (`null` allowed for 2D drivers/leaves), `strides` (`{operand: [row_stride, col_stride]}`),
  optional `row_stride` / `col_stride`, `layout_class` (cross-checked against `strides`,
  `row_stride`/`col_stride`, and `flags`), `width_requested`, `width_effective`
  (`<= width_requested`).
- **Environment & provenance:** `placement` (`{mode, cpus, l3_domain, node, ...}`), `host_class`
  (mandatory canonical lowercase slug on every record; never absent, `"unknown"`, or `"native"`),
  `isa`, `kernel` (required for `K1`–`K3`, `S1`, `S2`), `revisions` (`harness` plus `colmat` or
  paired `base` and `candidate`, all 40-character lowercase hex SHAs; short SHAs, `"unknown"`,
  uppercase hex, `*_dirty: true` on native records, and missing keys are refused), `toolchain`
  (`-C target-cpu=native` in `rustc`, `target_cpu`, `rustflags`, etc. is refused),
  `binary_sha256` (required 64-char hex on native records; `null` is only permitted on legacy
  imports unless `--strict-sha` is set). For K1, `revisions.colmat` is campaign context from
  `pins/colmat.rev`, not the measured kernel's provenance: use `kernel_crate` for the
  `t4a-private-gemm-x86` version and checksum.
- **Measurement gate evidence (fail closed on timing records):**
  - `slurm_job_id` (or `slurm.job_id`): required positive Slurm job id (e.g. `"4242"` or `"4242_1"`)
    naming the `sbatch` allocation that produced the measurement.
  - `freq_active_peak_min_khz` (present and `>= 2850000`) and `freq_active_core_ok` (`true`):
    required active-core frequency evidence (top-level or under `frequency`); missing, below floor,
    or `false` is an error.
  - Row/run status: `status` / `row_status` of `failed` or `superseded` (or any non-passing status),
    or a non-empty `failed_cells` list on either a record or its run manifest (`manifest.json` /
    `run.yaml`), is an error.
- **Timing (`timing`):** `{median_ns, iqr_ns, min_ns, rep_medians_ns, sample_count, order}` (plus
  optional `q25_ns`, `q75_ns`, and required `stages_ns` for class `O`). Required for timing
  classes; **must be `null`** for counting classes (`S1`, `F1`, `C`).
- **Counters (`counters`):** `{calls, plan_builds, scratch_queries, validations, dispatches,
  allocations, scratch_bytes, scratch_high_water_bytes}` (plus optional `routes` map on `S1`).
  Required with class-specific keys for `S1`, `F1`, `C`, and `F3`.

All `colmat-tune/1` fields (`shape_group`, `row_stride`, `col_stride`, `flags`, `candidate`,
`scratch_bytes`, `residual`, and single-sample `rep`/`sample`/`ns`) remain valid on
`colmat-probe/1`.

## Producer wiring status (`producer:` marker)

Every declared YAML grid under `benchmarks/probes/` declares a `producer:` mapping:

- **`producer.status: wired`** with `entrypoint:` (and optional `grid:`): the repository can produce
  records for this grid end-to-end today in its declared environment. Currently **2 grids** are wired:
  - `T3-width-choice.yaml` (`probe: gemm-f64`, entrypoint `scripts/tune_sweep.py`,
    `benchmarks/tuning/gemm-f64.yaml`)
  - `V-driver-validation.yaml` (`probe: driver-bench`, entrypoint `driver-bench/run.sh`)
- **`producer.status: pending`** with `tracking_issue:` and `needed:`: the remaining **19 classes**
  (`M`, `K1`–`K3`, `S1`–`S2`, `B1`–`B2`, `F1`–`F3`, `T1`, `T1c`, `T2`, `T4`, `T4p`, `D`, `O`, `C`)
  are tracked in [tensor4all/colmat-benchmark#281](https://github.com/tensor4all/colmat-benchmark/issues/281).
  `scripts/probe_grid.py` (`check_record_against_grid`) **fails closed** and refuses any record for
  a grid whose `producer.status != "wired"`.

## K1 producer (`scripts/probe_k1.py`)

K1 declares `producer.requires: [slurm_job_id]` because timing requires a valid `SLURM_JOB_ID`,
so the grid remains pending while its only declared profile (`evo2-zen5-16c-smt-off`) is non-Slurm.

`scripts/probe_k1.py` expands `benchmarks/probes/K1-register-tile.yaml`, runs `fbench`'s
`probe_k1` binary (built with `--locked` and the default compiler target, no `-C target-cpu`),
and writes `records.jsonl` plus `manifest.json`. The binary picks AVX-512F or AVX2+FMA kernels
of `t4a-private-gemm-x86` at run time and times one microkernel call on pre-packed A and B at
`l1`, `l2`, `cstream` and `ccold` (the residencies of `colmat-rs#278`) for `f64`, `f32` and
`c64`; these values supersede §3 of the design for K1 residency only. Besides the standard timing block each record carries `flop_per_cycle` (median/Q1/Q3
from the cycle counter samples), `cycles_source`, `kc`, `mr`, `ldc` and the kernel table/crate
identity. Sets must use the same cycle source to be pooled; `cycle_measurements_by_set`
records each set's source and before/after calibration in GHz (null for PMU samples).
Active-core frequency is sampled during the measurement from the profile's observer CPUs, records
are written under `attempts/` and promoted only after `pinned.sh` accepts the run, and the
`target/campaign.lock` is held across the build and timing.
`python3 scripts/probe_k1.py --dry-run` prints the plan without building or measuring.

## Counting probes (`S1`, `F1`, `C`)

Counting probes carry deterministic counters and **no timing** (`timing: null`), declare
`idle_gate: skip` with no `repetitions` or `noise_rule`, and require no hardware profile, Slurm
job id, frequency floor, or `pinned.sh` so they can run on any host and in CI.

## Reading legacy records without rewriting old data

Legacy `#152` (`colmat-tune/1`) and `#224` (`driver-bench/1`) files are detected from the on-disk
schema (a native `colmat-probe/1` file cannot bypass fail-closed checks by setting `source_schema`):

- `#152` (`colmat-tune/1` JSONL or run directory): read as class `T3` (forced-width `team-*`
  candidates, `probe: gemm-f64`) or `B1` (override with `--class B1`), computing `timing` from the
  raw samples and preserving all original fields.
- `#224` (`driver-bench/1` raw `samples.jsonl` or `manifest.json` + `summary.md` directory):
  read as class `V`. `driver-bench/run.sh` writes `provenance: {width_requested, width_effective,
  layout_class, reps, order}` into `manifest.json` for new runs; the readers take width, layout,
  and order from the manifest or sample records and refuse (rather than invent) any missing field,
  including earlier provenance-free summaries under `driver-bench/results/`.

```bash
# Validate legacy #152 records as colmat-probe/1
python3 scripts/probe_record.py validate \
  tests/fixtures/tuning_gemm_f64_fixture.jsonl

# Validate all declared YAML probe grids (and class coverage)
python3 scripts/probe_grid.py validate

# Check that records belong strictly to a declared grid (nothing timed that is not declared)
python3 scripts/probe_grid.py check-records \
  --grid benchmarks/probes/T3-width-choice.yaml \
  tests/fixtures/tuning_gemm_f64_fixture.jsonl
# For a #224 driver-bench run whose manifest.json records `provenance`:
python3 scripts/probe_grid.py check-records \
  --grid benchmarks/probes/V-driver-validation.yaml \
  <driver-bench-run-dir>
```

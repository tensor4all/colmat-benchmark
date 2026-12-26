ebac44063cd95bf2a701f29536fe10fb1c409b8e

# p239.2 — colmat-rs#464 GEVD reduction vs whole solve

Measured library: `tensor4all/colmat-rs` `ebac44063cd95bf2a701f29536fe10fb1c409b8e`.
Harness: `tensor4all/colmat-benchmark` branch `p274.1-gevd-comparison-driver`
`cbf187d6a3e200f7abbc3cca94d3d2eaa7540b17` (not merged to `main`; `main` is
`bb94d6fa42d24042bb49a4455042845ffb3b4e51` and has no `driver-bench/gevd`).

## Recorded row

The only recorded cell is the width-64 `f64` `n=256` `1T` pilot, job `4144` on `EVO-X2`
(`bench` partition, requested walltime `00:30:00`, cell wall `11.836` s, `nproc=16`, measured
CPU set `0`, observer `8-15`, median MHz `2974.909`, frequency verdict `PASS`). Its two rows
(reduction alone and whole solve) are in [rows.tsv](rows.tsv); the cell metadata is
[pilot-4144-cell.json](pilot-4144-cell.json). Raw samples remain on `evo2` under
`~/work/p239.2-gevd/results/4144/`.

No job was submitted from this slot. The pilot cell was already recorded before this slot
started and was not duplicated.

## Cells not run and why

The requested grid is `f64`/`c64` x `n=256/1024/2048` x threads `1`/`16` at width 64, plus
width `32` and `128` diagnostics at `n=1024`. Every cell except the recorded `f64 256 1T`
pilot did not run because the available driver does not support it without a source edit:

- **All non-pilot timing cells:** `driver-bench/gevd/src/main.rs` allows timing only for
  `args == ["f64", "256", "1"]` with `GEVD_RECORDED=1` and a positive `SLURM_JOB_ID`; every
  other timing invocation aborts in `main`.
- **All 16T cells:** the driver accepts only threads `1` or `8`
  (`assert!([256, 1024, 2048].contains(&n) && [1, 8].contains(&threads))`).
- **Width 32/128 diagnostics:** the driver has no block-width argument. The width is the
  private constant `BLOCK_SIZE: usize = 64` in colmat-rs
  `faer/src/linalg/gevd/to_standard.rs` at `ebac4406`, so it cannot be selected from the
  driver at the pinned revision.

These code limits agree with `docs/preflight/p274.1-gevd-driver.md` (width diagnostics not
implemented; 16T blocked) and `docs/preflight/p239.2-gevd.md` (16T not L3-local), but not with
the lead brief's requirement to pass block width as a driver argument and run 16T.

harness `c7ea0f076e3f49725bdd926510a75b5e9afcad9d` (`dirty: false`); host Apple M1 Pro (`arm64`, 8 CPUs), macOS 27.3.1; governor none (macOS exposes none); load average `1.90 3.63 9.29` at start, `1.07 2.11 6.91` at end; unpinned (macOS has no affinity control).
colmat-next revision `00e48c9575e272853510a1635369df6f6c271ddd`, colmat-rs revision `55bf149f2270cbb0434610b5b892678ae1d982ad`; `rustc 1.96.0`.

The M1 Pro run of #272: `BENCH_PREDICT=1 driver-bench/run.sh`, defaults otherwise, one run, started 2026-12-23T04:00:33Z, 5 min 4 s.

- Idle check: the host had been restarted about 30 minutes earlier. The run started after three samples in a row, about 18 s apart, with the CPU at least 90 % idle (98.4, 97.2, 98.2 %) and a one-minute load below 2.5. The 5 and 15 minute loads at the start are left from the builds and the restart. All binaries were built before the wait. macOS recorded no thermal or performance warning. Nothing watched the host during the run.
- **CPU frequency: not recorded (no MHz min / median / max).** The harness has no frequency sampler, and macOS gives none without root (`powermetrics` refuses to run otherwise). It cannot be recovered for this run, so the run does not show at which clock its cells were timed.
- Input cases: `llt` and `lu`, f64, column-major with `col_stride = n`, one thread, n = 16, 24, 32, 48, 64, 96, 128, 192, 256: 18 cells, 3 sets each. One fixed input per cell, the same for both libraries (`driver-bench/common.rs`): for `llt` a Hermitian, diagonally dominant matrix, for `lu` hashed entries in [-1, 1].
- Flags in `summary.md`: a cell is flagged (`yes`) when the [min, max] of its 3 per-set measured medians and the [min, max] of its 3 per-set predictions do not overlap. All 18 cells are flagged.
- `samples.jsonl.gz` and `components/` are the run's own files; `summary.md` and `manifest.json` are as `run.sh` wrote them. `python3 driver-bench/summarize.py <this directory>` gives `summary.md` again.
- The timer ticks in 41.7 ns steps and a driver sample is one call, so the residuals of 47 to 72 ns of `llt` at n = 16 to 32 are one or two ticks.
- Combination rule: provisional, pending #272 (`RULE` in `driver-bench/predict.py`).

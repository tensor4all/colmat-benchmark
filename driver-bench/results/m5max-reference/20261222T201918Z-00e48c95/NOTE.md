harness `4f050d6c023c8b64dd072a6cfa8d743279132d2e` (`dirty: false`); host Apple M5 Max (`arm64`); governor none (macOS exposes none); load average `7.09 6.99 5.83` at start, end not recorded; unpinned.
colmat-next revision `00e48c9575e272853510a1635369df6f6c271ddd`.

**参考値 (reference only): every row in this directory.** This is not the M1 Pro of #272; that requirement is open.

- `manifest.json` is as the run wrote it. Its `host.model` is empty and the records' `isa` lacks SME (the host has it) because `sysctl` was not on `PATH` (fixed in `run.sh` since). `manifest.reference.json` records both.
- `samples.jsonl.gz` and `components/` (calls, per-set F2 and kernel records) are the run's own files. `python3 driver-bench/predict.py <this directory>` recomputes the tables.
- `summary.md` was regenerated from these files with the `summarize.py` / `predict.py` of the commit that last changed it. The harness that measured is older than the one that formats: between `4f050d6c` and the head of #344, `run.sh` changed (PATH, host model), and `predict.py` changed how it reports.
- Combination rule: provisional, pending #272 (`RULE` in `driver-bench/predict.py`).

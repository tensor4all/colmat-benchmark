colmat-next revision: 00e48c9575e272853510a1635369df6f6c271ddd

**参考値 (reference only): Apple M5 Max, not the M1 Pro of #272, with other processes loading the host (load average about 6 to 7), unpinned.**

- `manifest.json` is as the run wrote it. Its `host.model` is empty because `sysctl` was not on `PATH` (fixed in `run.sh` since); for the same reason the records' `isa` lacks the SME flag. The model was read on the host with `/usr/sbin/sysctl`.
- `summary.md` was regenerated from the run's saved data with the `summarize.py` / `predict.py` of the commit that adds it; the run itself was made at harness `4f050d6c`.
- `calls.tsv` lists every call with its shape (`driver order role primitive m n k flag rs cs start end len`). `samples.jsonl` and the per-set F2 and kernel records are not committed.

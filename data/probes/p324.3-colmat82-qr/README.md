# p324.3: colmat-rs#82 `qr_factor` evo2 rows

- Measured `colmat-rs` full SHA: `1e5771e63b0e86a581743ff19c12836ff6454781`
  (measured commit on `main`, after `#518`; `faer/Cargo.toml` at that commit still
  declares version `0.37.0` — `0.37.2` is a tag, not on `main`, and all provenance
  artifacts record `0.37.0`)
- Upstream `faer` full SHA: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- Harness (`colmat-benchmark`) full SHA: `69f26d08c64947c4faadda122f41af7881ad0bbc`
- Campaign toolkit full SHA used: `6184315c529b7661fc01479972c6ab5035bcf428`
  (note: `requirements.txt` at harness `69f26d08c64947c4faadda122f41af7881ad0bbc` pins
  `6ec21845029aa16175571ac07501bbb1abbbc5e3`; this run used the older
  `6184315c529b7661fc01479972c6ab5035bcf428` checkout)
- Host / profile: `EVO-X2`, `nproc=16`, `evo2-zen5-16c-smt-off`, MKL `2026.2`
  (`MKLROOT=/opt/intel/oneapi/mkl/2026.2`,
  `MKL_THREADING_LIB=/opt/intel/oneapi/compiler/2026.2/lib/libiomp5.so`, shared, LP64)
- Measured binary (`fbench`, MKL arm) SHA-256:
  `abc74112b906d0c737b9c23783206a2c44bd0f7e7795e2f3347193710e914497`

## Jobs

| Job | Name | Nice | Time limit | State | ExitCode | RunTime |
|---:|---|---:|---|---|---|---:|
| 10674 | `A-p324.3-colmat82-qr-build` | 14500 | 00:45:00 | COMPLETED | 0:0 | 00:01:46 |
| 10675 | `A-p324.3-colmat82-qr-cell` | 16000 | 01:00:00 | COMPLETED | 0:0 | 00:03:38 |

Job 10674 built and verified the MKL `fbench` binary; job 10675 ran the measurement cell
(`afterok:10674`). Both jobs ran on `EVO-X2`, partition `perf`, `--exclusive -c 16`.

## Protocol as run

- Cell: `qr_factor`, `4096x256`, `f64`, F (column-major) order, threads `1, 4, 8`, engines
  `colmat,lapack-mkl`, MKL arm.
- One cell job (10675) ran all three thread counts in the same job, with `--reps 5 --aa 6
  --prime-ms 250` and engine-order rotation over the 6 process sets.
- Measured / observer CPU sets per profile: 1T measured CPU `0`, 4T `0-3`, 8T `0-7`;
  observer CPUs `8-15`; recorder launched with `taskset -c 8-15`.
- Vendor (MKL) workers pinned to the cell's thread count on the measured CPUs: guard logs
  show `vendor_workers=...` on `0` / `0-3` / `0-7`; `threads.allocation` is `allocated`
  and matches the declaration.
- Clock: per-row MHz recorded in the raw CSVs; run medians `2968.1` / `2970.9` / `2976.4`
  MHz for 1T/4T/8T, minimum sampled `2956.4` MHz (floor `2850.0` MHz).
- Verification passed for all three thread counts (`colmat` and `lapack-mkl`,
  `all comparisons within tolerance`); `record_run`'s internal rehearsal passed (60.1 s).

### Deviations from the p324.3 brief

Stated plainly, because the brief asked for a different schedule:

- the brief asked for one job per thread count (1T, 4T and 8T as separate jobs); this run
  used one cell job (10675) for all three thread counts;
- the brief asked for colmat and MKL alternating ABBA, >= 3 rounds; this run used
  `--aa 6` engine-order rotation (`colmat,lapack-mkl` rows rotated across the 6 process
  sets), not literal ABBA arm scheduling;
- the brief's local-evo rehearsal step is not recorded in the work folder; the rehearsal
  present is `record_run`'s internal rehearsal inside job 10675;
- the toolkit checkout is `6184315c529b7661fc01479972c6ab5035bcf428`, not the
  `6ec21845029aa16175571ac07501bbb1abbbc5e3` pinned in `requirements.txt` at harness
  `69f26d08c64947c4faadda122f41af7881ad0bbc`.

The completed run was adopted as the p324.3 result of record by the lead; no rerun was
requested.

## Results

Milliseconds, median of the 6 recorded process medians per engine.

| threads | colmat (ms) | lapack-mkl (ms) | colmat/MKL |
|---:|---:|---:|---:|
| 1 | 10.270727 | 18.673485 | 0.5500 |
| 4 | 4.818140 | 6.704137 | 0.7187 |
| 8 | 3.928018 | 3.818782 | 1.0286 |

The full table with measured CPUs, MHz and job is in [table.md](table.md).

## Decision rule and outcome

Rule on `tensor4all/colmat-rs#82` (issue comment 2027-01-01): if 8T `colmat/MKL <= 1.00`
with no regression at 1T/4T, the issue closes with the table; otherwise the numbers go to
the owner.

Outcome: 8T `colmat/MKL = 1.0286 > 1.00`, while 1T (`0.5500`) and 4T (`0.7187`) show no
regression against the last pinned rows (`0.5551` and `0.7197`) at baseline commit
`e54107a19fd79b6852746f2c92adef765d2fb941` ([docs/qr-rebaseline-82/](../../../docs/qr-rebaseline-82/)),
whose 8T ratio was `1.0410`. **`#82` stays open and the numbers go to the owner.**

## Files

- [table.md](table.md): result table and outcome.
- [harvest.py](harvest.py): reads the raw run directory and prints medians and ratios
  (`python3 harvest.py [RUN_BASE]`; default `~/work/p324.3-colmat82-qr/runs/p324-82-qr-mkl`).
- [jobs.tsv](jobs.tsv), [dry-runs.tsv](dry-runs.tsv), [dry/](dry/), [cells/10675.tsv](cells/10675.tsv):
  submission records and `sbatch --test-only` checks.
- [build/](build/): build provenance, `fbench info` and build pin environment.
- [logs/](logs/): Slurm job logs (sanitized of absolute home paths and user names).
- [runs/p324-82-qr-mkl/20270101T001811Z-p324.3-82-qr-mkl-p324-82-qr-mkl-t1_4_8-j10675/](runs/p324-82-qr-mkl/20270101T001811Z-p324.3-82-qr-mkl-p324-82-qr-mkl-t1_4_8-j10675/):
  raw run directory (`run.yaml`, `run*.csv`, affinity/frequency sidecars, guard logs,
  verification files, report, build/link provenance), sanitized of absolute home paths and
  user names; no binaries.
- [run.sbatch](run.sbatch), [submit.py](submit.py), [rehearse_record.py](rehearse_record.py):
  the scripts used for this run. `submit.py` is the archived as-run record; its
  sanitized `~/...` paths are not passed through `.expanduser()`.

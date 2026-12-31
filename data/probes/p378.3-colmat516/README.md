# p378.3: colmat-rs#516 recursion_threshold sweep on evo2

Before (base) = `460d103b6dafff60850a99233decaecf7a1550cf`.
After (candidate) = `2f16396586eb49a95a3a065826f73734696ce4cb`.
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
Harness = `a5295a04167f058429b92d047168e0f8ea4c0345`; campaign-toolkit =
`4d1ddd57e37a5748c0761515bbd9e92e73308748`.

Status: the sweep is complete. All six jobs (10494-10499) are COMPLETED with exit
code 0:0. Harvest produced 480 probe rows and 80 summary cells; the trace sweep
produced 80 cells. The build job ran the focused `short_f64` tests (6 passed,
0 failed, 0 skipped) and `fbench verify` at 1 thread for both arms (90 ok lines,
20 skipped lines, all comparisons within tolerance for each arm).

## Jobs

| Job | Step | Threshold | Dependency | Nice | Time limit | State | ExitCode | RunTime |
|---:|---|---:|---|---:|---|---|---|---|
| 10494 | build | - | - | 15900 | 00:59:00 | COMPLETED | 0:0 | 00:12:58 |
| 10495 | cell | 8 | afterok:10494 | 11500 | 00:15:00 | COMPLETED | 0:0 | 00:00:45 |
| 10496 | cell | 12 | afterok:10494,afterany:10495 | 11500 | 00:15:00 | COMPLETED | 0:0 | 00:00:45 |
| 10497 | cell | 16 | afterok:10494,afterany:10496 | 11500 | 00:15:00 | COMPLETED | 0:0 | 00:00:45 |
| 10498 | cell | 24 | afterok:10494,afterany:10497 | 11500 | 00:15:00 | COMPLETED | 0:0 | 00:00:44 |
| 10499 | cell | 32 | afterok:10494,afterany:10498 | 11500 | 00:15:00 | COMPLETED | 0:0 | 00:00:44 |

`jobs.tsv` also records submitted/start/end times. Nice class A = 10000 + 100 x
time-limit minutes: 15900 for the 59-minute build and 11500 for the 15-minute
cells. Every cell job emitted 96 probe records (8 shapes x 2 alignments x 6
arm-rounds); each job ended with `rc=0` and the power check before/after passed.

## Host and environment

Host EVO-X2, AMD Ryzen AI MAX+ 395 w/ Radeon 8060S, 16 CPUs (nproc 16), SMT off,
profile `evo2-zen5-16c-smt-off`, Slurm partition `perf`, node EVO-X2, 16 CPUs
allocated (0-15), observer CPUs 8-15. Boost disabled, governor `performance`,
`scaling_max_freq=3000000` kHz (3.0 GHz cap); `/proc/cpuinfo` sampled 2988.194 MHz.
OpenBLAS 0.3.32 (static, Cooperlake, 16 procs) was linked for the verify runs;
the timing probe is colmat-only. All measurements are 1 thread, F order, f64;
Slurm nice class A is described under Jobs.

## Method

- Probe `probe/main.rs` measures one column-major (F order) f64 `lu_in_place`
  factorization with an explicit `recursion_threshold` and explicit page alignment.
  `page_start` places the matrix start on a 4 KiB page (asserted
  `start_mod_4096=0`); `page_end` places the matrix end on a 4 KiB page (asserted
  `end_mod_4096=0`). Both moduli are recorded in every row.
- Revisions: before `460d103b6dafff60850a99233decaecf7a1550cf` and after
  `2f16396586eb49a95a3a065826f73734696ce4cb`. Both arms were run at every
  threshold (8, 12, 16, 24, 32), on 8 shapes (38x8, 39x8, 34x16, 36x16, 39x16,
  50x50, 64x64, 128x128) and both alignments.
- Each threshold was one cell job (10495-10499). In each job the 8 shapes x 2
  alignments were measured in three ABBA rounds per arm (before, after, after,
  before, before, after). Each probe call runs 5 reps after 250 ms priming on
  CPU 0, giving 15 samples per arm per cell; summary medians pool those 15
  samples. `base8` is before at threshold 8; `after/before` compares both arms
  at the same threshold and `after/base8` compares after at that threshold with
  the baseline default.
- The untimed trace sweep ran in the build job on the after revision with the
  `p378_trace` instrumentation only (same head `2f16396586eb49a95a3a065826f73734696ce4cb`).
  It records the leaf widths and the kernel dispatch counters (`eligible_count`,
  `kernel_ran`, `eligible_declined`, `kernel_declined`) for every alignment,
  shape and threshold.
- Build job 10494 built both fbench binaries and the before/after/trace probes
  (provenance and SHA-256 in `build/build-provenance.json`), ran the focused
  `short_f64` tests, and ran `fbench verify` at 1 thread for both arms.

## Leaf-table cross-check and alignment

`crosscheck.tsv` compares all 80 trace cells with the author's leaf table: 0
discrepancies. Leaf widths match the author's table for every shape and
threshold in both alignments. On `page_start`, the specialized kernel ran for
38x8 and 39x8 at every threshold; 64x64 and 128x128 never used it in either
alignment. On `page_end`, 38x8 and 39x8 declined at every threshold, and 64x64
and 128x128 still never used the specialization. Threshold 12 produced the same
leaves and kernel counters as threshold 8 for every shape and alignment.

## Tables

All times are milliseconds, median over 15 samples per arm per cell. `elig` is
the number of eligible leaves; `ran/declined` is the special-kernel counter.
`table.md` carries the same tables and `crosscheck.tsv` the per-cell check.

### page_start (start_mod_4096 = 0)

#### threshold 8

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 0/2432 | 0.000520 | 0.000520 | 0.000600 | 1.154 | 1.154 | 8 | 1 | 1/0 |
| 39x8 | 0/2496 | 0.000540 | 0.000540 | 0.000630 | 1.167 | 1.167 | 8 | 1 | 1/0 |
| 34x16 | 0/256 | 0.001350 | 0.001350 | 0.001360 | 1.007 | 1.007 | 8,8 | 1 | 1/1 |
| 36x16 | 0/512 | 0.001400 | 0.001400 | 0.001400 | 1.000 | 1.000 | 8,8 | 1 | 1/1 |
| 39x16 | 0/896 | 0.001400 | 0.001400 | 0.001430 | 1.021 | 1.021 | 8,8 | 1 | 1/1 |
| 50x50 | 0/3616 | 0.008880 | 0.008880 | 0.008759 | 0.986 | 0.986 | 8,8,8,8,8,8,2 | 3 | 3/4 |
| 64x64 | 0/0 | 0.013199 | 0.013199 | 0.012930 | 0.980 | 0.980 | 8,8,8,8,8,8,8,8 | 0 | 0/8 |
| 128x128 | 0/0 | 0.053319 | 0.053319 | 0.053128 | 0.996 | 0.996 | 8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8 | 0 | 0/16 |

#### threshold 12

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 0/2432 | 0.000520 | 0.000520 | 0.000600 | 1.154 | 1.154 | 8 | 1 | 1/0 |
| 39x8 | 0/2496 | 0.000540 | 0.000570 | 0.000600 | 1.053 | 1.111 | 8 | 1 | 1/0 |
| 34x16 | 0/256 | 0.001350 | 0.001330 | 0.001350 | 1.015 | 1.000 | 8,8 | 1 | 1/1 |
| 36x16 | 0/512 | 0.001400 | 0.001430 | 0.001410 | 0.986 | 1.007 | 8,8 | 1 | 1/1 |
| 39x16 | 0/896 | 0.001400 | 0.001450 | 0.001450 | 1.000 | 1.036 | 8,8 | 1 | 1/1 |
| 50x50 | 0/3616 | 0.008880 | 0.008859 | 0.008769 | 0.990 | 0.988 | 8,8,8,8,8,8,2 | 3 | 3/4 |
| 64x64 | 0/0 | 0.013199 | 0.013180 | 0.012960 | 0.983 | 0.982 | 8,8,8,8,8,8,8,8 | 0 | 0/8 |
| 128x128 | 0/0 | 0.053319 | 0.053558 | 0.053358 | 0.996 | 1.001 | 8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8 | 0 | 0/16 |

#### threshold 16

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 0/2432 | 0.000520 | 0.000540 | 0.000600 | 1.111 | 1.154 | 8 | 1 | 1/0 |
| 39x8 | 0/2496 | 0.000540 | 0.000550 | 0.000640 | 1.164 | 1.185 | 8 | 1 | 1/0 |
| 34x16 | 0/256 | 0.001350 | 0.001340 | 0.001040 | 0.776 | 0.770 | 16 | 1 | 1/0 |
| 36x16 | 0/512 | 0.001400 | 0.001410 | 0.001190 | 0.844 | 0.850 | 16 | 1 | 1/0 |
| 39x16 | 0/896 | 0.001400 | 0.001430 | 0.001460 | 1.021 | 1.043 | 16 | 1 | 1/0 |
| 50x50 | 0/3616 | 0.008880 | 0.008739 | 0.007310 | 0.836 | 0.823 | 16,16,16,2 | 3 | 3/1 |
| 64x64 | 0/0 | 0.013199 | 0.013029 | 0.012940 | 0.993 | 0.980 | 16,16,16,16 | 0 | 0/4 |
| 128x128 | 0/0 | 0.053319 | 0.053538 | 0.053038 | 0.991 | 0.995 | 16,16,16,16,16,16,16,16 | 0 | 0/8 |

#### threshold 24

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 0/2432 | 0.000520 | 0.000510 | 0.000600 | 1.176 | 1.154 | 8 | 1 | 1/0 |
| 39x8 | 0/2496 | 0.000540 | 0.000520 | 0.000610 | 1.173 | 1.130 | 8 | 1 | 1/0 |
| 34x16 | 0/256 | 0.001350 | 0.001320 | 0.001110 | 0.841 | 0.822 | 16 | 1 | 1/0 |
| 36x16 | 0/512 | 0.001400 | 0.001400 | 0.001270 | 0.907 | 0.907 | 16 | 1 | 1/0 |
| 39x16 | 0/896 | 0.001400 | 0.001440 | 0.001430 | 0.993 | 1.021 | 16 | 1 | 1/0 |
| 50x50 | 0/3616 | 0.008880 | 0.008100 | 0.006450 | 0.796 | 0.726 | 16,16,18 | 3 | 3/0 |
| 64x64 | 0/0 | 0.013199 | 0.012930 | 0.012869 | 0.995 | 0.975 | 16,16,16,16 | 0 | 0/4 |
| 128x128 | 0/0 | 0.053319 | 0.053468 | 0.052948 | 0.990 | 0.993 | 16,16,16,16,16,16,16,16 | 0 | 0/8 |

#### threshold 32

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 0/2432 | 0.000520 | 0.000510 | 0.000600 | 1.176 | 1.154 | 8 | 1 | 1/0 |
| 39x8 | 0/2496 | 0.000540 | 0.000540 | 0.000630 | 1.167 | 1.167 | 8 | 1 | 1/0 |
| 34x16 | 0/256 | 0.001350 | 0.001320 | 0.001050 | 0.795 | 0.778 | 16 | 1 | 1/0 |
| 36x16 | 0/512 | 0.001400 | 0.001430 | 0.001200 | 0.839 | 0.857 | 16 | 1 | 1/0 |
| 39x16 | 0/896 | 0.001400 | 0.001410 | 0.001440 | 1.021 | 1.029 | 16 | 1 | 1/0 |
| 50x50 | 0/3616 | 0.008880 | 0.009020 | 0.006230 | 0.691 | 0.702 | 32,18 | 2 | 2/0 |
| 64x64 | 0/0 | 0.013199 | 0.014690 | 0.014260 | 0.971 | 1.080 | 32,32 | 0 | 0/2 |
| 128x128 | 0/0 | 0.053319 | 0.059748 | 0.059888 | 1.002 | 1.123 | 32,32,32,32 | 0 | 0/4 |

### page_end (end_mod_4096 = 0)

#### threshold 8

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 1664/0 | 0.000520 | 0.000520 | 0.000520 | 1.000 | 1.000 | 8 | 1 | 0/1 |
| 39x8 | 1600/0 | 0.000570 | 0.000570 | 0.000500 | 0.877 | 0.877 | 8 | 1 | 0/1 |
| 34x16 | 3840/0 | 0.001340 | 0.001340 | 0.001340 | 1.000 | 1.000 | 8,8 | 1 | 1/1 |
| 36x16 | 3584/0 | 0.001420 | 0.001420 | 0.001420 | 1.000 | 1.000 | 8,8 | 1 | 1/1 |
| 39x16 | 3200/0 | 0.001470 | 0.001470 | 0.001450 | 0.986 | 0.986 | 8,8 | 1 | 1/1 |
| 50x50 | 480/0 | 0.008819 | 0.008819 | 0.008710 | 0.988 | 0.988 | 8,8,8,8,8,8,2 | 3 | 3/4 |
| 64x64 | 0/0 | 0.013249 | 0.013249 | 0.012990 | 0.980 | 0.980 | 8,8,8,8,8,8,8,8 | 0 | 0/8 |
| 128x128 | 0/0 | 0.053519 | 0.053519 | 0.052879 | 0.988 | 0.988 | 8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8 | 0 | 0/16 |

#### threshold 12

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 1664/0 | 0.000520 | 0.000510 | 0.000490 | 0.961 | 0.942 | 8 | 1 | 0/1 |
| 39x8 | 1600/0 | 0.000570 | 0.000530 | 0.000500 | 0.943 | 0.877 | 8 | 1 | 0/1 |
| 34x16 | 3840/0 | 0.001340 | 0.001380 | 0.001360 | 0.986 | 1.015 | 8,8 | 1 | 1/1 |
| 36x16 | 3584/0 | 0.001420 | 0.001410 | 0.001430 | 1.014 | 1.007 | 8,8 | 1 | 1/1 |
| 39x16 | 3200/0 | 0.001470 | 0.001460 | 0.001470 | 1.007 | 1.000 | 8,8 | 1 | 1/1 |
| 50x50 | 480/0 | 0.008819 | 0.008790 | 0.008739 | 0.994 | 0.991 | 8,8,8,8,8,8,2 | 3 | 3/4 |
| 64x64 | 0/0 | 0.013249 | 0.013149 | 0.013110 | 0.997 | 0.990 | 8,8,8,8,8,8,8,8 | 0 | 0/8 |
| 128x128 | 0/0 | 0.053519 | 0.053248 | 0.053178 | 0.999 | 0.994 | 8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8 | 0 | 0/16 |

#### threshold 16

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 1664/0 | 0.000520 | 0.000520 | 0.000510 | 0.981 | 0.981 | 8 | 1 | 0/1 |
| 39x8 | 1600/0 | 0.000570 | 0.000540 | 0.000510 | 0.944 | 0.895 | 8 | 1 | 0/1 |
| 34x16 | 3840/0 | 0.001340 | 0.001320 | 0.001290 | 0.977 | 0.963 | 16 | 1 | 0/1 |
| 36x16 | 3584/0 | 0.001420 | 0.001420 | 0.001390 | 0.979 | 0.979 | 16 | 1 | 0/1 |
| 39x16 | 3200/0 | 0.001470 | 0.001410 | 0.001370 | 0.972 | 0.932 | 16 | 1 | 0/1 |
| 50x50 | 480/0 | 0.008819 | 0.008580 | 0.007160 | 0.834 | 0.812 | 16,16,16,2 | 3 | 3/1 |
| 64x64 | 0/0 | 0.013249 | 0.013139 | 0.012850 | 0.978 | 0.970 | 16,16,16,16 | 0 | 0/4 |
| 128x128 | 0/0 | 0.053519 | 0.053628 | 0.053198 | 0.992 | 0.994 | 16,16,16,16,16,16,16,16 | 0 | 0/8 |

#### threshold 24

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 1664/0 | 0.000520 | 0.000510 | 0.000490 | 0.961 | 0.942 | 8 | 1 | 0/1 |
| 39x8 | 1600/0 | 0.000570 | 0.000540 | 0.000500 | 0.926 | 0.877 | 8 | 1 | 0/1 |
| 34x16 | 3840/0 | 0.001340 | 0.001350 | 0.001340 | 0.993 | 1.000 | 16 | 1 | 0/1 |
| 36x16 | 3584/0 | 0.001420 | 0.001410 | 0.001350 | 0.957 | 0.951 | 16 | 1 | 0/1 |
| 39x16 | 3200/0 | 0.001470 | 0.001410 | 0.001380 | 0.979 | 0.939 | 16 | 1 | 0/1 |
| 50x50 | 480/0 | 0.008819 | 0.008039 | 0.007080 | 0.881 | 0.803 | 16,16,18 | 3 | 2/1 |
| 64x64 | 0/0 | 0.013249 | 0.013150 | 0.012820 | 0.975 | 0.968 | 16,16,16,16 | 0 | 0/4 |
| 128x128 | 0/0 | 0.053519 | 0.053648 | 0.053449 | 0.996 | 0.999 | 16,16,16,16,16,16,16,16 | 0 | 0/8 |

#### threshold 32

| Shape | start/end mod 4096 | base8 ms | before ms | after ms | after/before | after/base8 | Leaf widths | elig | kernel ran/declined |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 38x8 | 1664/0 | 0.000520 | 0.000520 | 0.000510 | 0.981 | 0.981 | 8 | 1 | 0/1 |
| 39x8 | 1600/0 | 0.000570 | 0.000500 | 0.000500 | 1.000 | 0.877 | 8 | 1 | 0/1 |
| 34x16 | 3840/0 | 0.001340 | 0.001330 | 0.001310 | 0.985 | 0.978 | 16 | 1 | 0/1 |
| 36x16 | 3584/0 | 0.001420 | 0.001420 | 0.001410 | 0.993 | 0.993 | 16 | 1 | 0/1 |
| 39x16 | 3200/0 | 0.001470 | 0.001410 | 0.001360 | 0.965 | 0.925 | 16 | 1 | 0/1 |
| 50x50 | 480/0 | 0.008819 | 0.009029 | 0.006840 | 0.758 | 0.776 | 32,18 | 2 | 1/1 |
| 64x64 | 0/0 | 0.013249 | 0.014530 | 0.014610 | 1.006 | 1.103 | 32,32 | 0 | 0/2 |
| 128x128 | 0/0 | 0.053519 | 0.059848 | 0.059588 | 0.996 | 1.113 | 32,32,32,32 | 0 | 0/4 |

## Files

- `rows.tsv`, `rows.csv`: 480 probe rows (label, alignment, start/end mod 4096,
  m, n, threshold, round, job, median/min/max ms, samples, residual, isa, leaf
  widths, leaf count).
- `summary.tsv`, `summary.json`: 80 summary cells with base8 and equal-threshold
  comparisons, spread, leaf widths and kernel counters; verify summary.
- `table.md`: the same per-cell tables and cross-check note.
- `crosscheck.tsv`: trace vs author leaf table, 0 discrepancies.
- `jobs.tsv`: job ids, dependencies, nice, time limits, states, exit codes and
  run times.
- `probe/`: raw probe JSONL per cell job and `main.rs`.
- `trace/`: `observed.tsv`, per-cell trace JSON/log files.
- `cells/`: per-job cell record TSVs.
- `logs/`: Slurm stdout/stderr and submission logs verbatim.
- `build/`: build provenance, fbench info, verify outputs, short_f64 test output,
  pin env files and sanity probes.
- `run.sbatch`, `submit.py`, `harvest.py`: job driver, submission and harvest
  scripts verbatim.

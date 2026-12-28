54ab1f080431b31f670b0c3ee62e0d9bdc46dee3

# p284.3: Pfaffian quiet-host validation on evo2 for `tensor4all/colmat-rs#80`

Status: complete — **10 of 10 timed cells COMPLETED** on `evo2` (cell jobs `8627`–`8636`, with
`f64/1024` and `c64/64` re-run as `8686` and `8687`; build-verify job `8626`). All 80 recorded
implementation rows have `affinity_ok=true`, `pre_idle_ok=true`, `post_idle_ok=true`,
`simd_ok=true`, `match_fortran=true`, `freq_below_2850_count=0` and `freq_sample_count >= 20`.
Team32 scaling cells were skipped (held per owner: `evo2` has 16 physical cores).

## Pinned revisions

- Measured library (`tensor4all/colmat-rs`): `54ab1f080431b31f670b0c3ee62e0d9bdc46dee3`.
- Branch-vs-main note: the pinned `colmat-rs` revision `54ab1f080431b31f670b0c3ee62e0d9bdc46dee3`
  (the `main` head when the p284.3 probe was initialized) is 23 commits behind `colmat-rs` `main`
  (`55f1b7752f9982662053ae572452309cb17a929a`) (does not contain `main`).
- PfaPack reference source: `5ad8a9b11020db5ac6acc9705408213ee67a1294`.
- `mvmc-rs` public API: `74b157fd6f330abed6b86f92f43f96fc8419919f`.
- Harness: this directory's `harness/` at the branch head (the run used the dry-run-capable
  `build_and_verify.sbatch` / `cell.sbatch` and `submit_chain_p305.sh` copied here from
  `~/work/p284.3-colmat80/harness/` on `evo2`). `run_cell.py` sources the repository copies
  `scripts/evo2/common.sh` and `benchmarks/scripts/idle_cpus.py` into `scripts/` on the work host.
- Toolchain: `rustc 1.96.0 (ac68faa20 2026-05-25)` / `cargo 1.96.0 (30a34c682 2026-05-25)`;
  `RUSTFLAGS` and `CARGO_ENCODED_RUSTFLAGS` empty, no `target-cpu=native`.
- Builds: default features (`pulp::x86::v3::V3`, f64/c64 lanes 4/2) and default `+ x86-v4`
  (`pulp::x86::v4::V4`, lanes 8/4). Binary SHA-256 values are in `results/binaries.sha256`.

## Hardware and timing

- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395, Zen 5, 16 physical / 16 logical
  CPUs, `nproc=16`, SMT off, `l3_cpu0=0-7`, `l3_cpu8=8-15`, governor `performance`,
  `scaling_max_freq=3000000`, `cpufreq/boost=0` on every CPU). Full raw state:
  `results/host-facts.txt`.
- Placement: Slurm `--exclusive` on partition `perf`; each arm is launched via
  `srun --ntasks=1 --cpus-per-task=<threads> --exact` (`allocated`), and the harness records the
  `Cpus_allowed_list` it observed (`0` for 1T/Seq, `0-3` for Team4, `0-7` for Team8). The
  observer/sampler runs on CPUs `8-15`.
- Timing: one cell job at a time, `PRIME_MS=2500`, `SAMPLE_MS=500`, 10 samples per arm, median
  reported, active-only `scaling_cur_freq` sampling, 3 s idle gate before and after each arm
  (`max_busy=0.05`). All arms passed the idle and frequency checks in the retained rows.

## Job chain and the 03:13 idle gate

`submit_chain_p305.sh` submitted `build-verify` `8626` behind `afterany:8592`, then the ten
`afterany` cell jobs `8627`–`8636`. The first pass failed two consecutive jobs at 03:13:

- `8631` (`f64-1024`) ran all 8 arms, but its last arm (`colmat-x86-v4-Team8`) failed the **post-run**
  idle gate: `cpu3 busy=0.090`, `cpu5 busy=0.107`, `idle_cpus: busy CPUs [3, 5]`; the job exited 1.
- `8632` (`c64-64`) then failed its **pre-run** idle gate before any arm ran (exit 75), on the same
  two CPUs: `cpu3 busy=0.470`, `cpu5 busy=0.086 (cache peer)`, `idle_cpus: busy CPUs [3, 5]`.
- `8633` (`c64-128`) and `8634` (`c64-256`) passed every gate and completed normally.
- The two affected cells were re-run as `8686` (`f64-1024`) and `8687` (`c64-64`), both COMPLETED
  with all 8 arms `affinity_ok=true`, `pre_idle_ok=true`, `post_idle_ok=true`, `match_fortran=true`.

The logs attribute the 03:13 idle-check failure to CPU 3 and CPU 5 being busy in both consecutive
3 s windows (they show the busy fractions and CPU ids, but do not name a process; the gate calls in
`run_cell.py` did not pass `--own`, and the observer was confined to CPUs 8–15). The final rows in
`results/cell-f64-1024.jsonl` and `results/cell-c64-64.jsonl` are from jobs `8686` and `8687`.

## Correctness and AVX-512 checks (job 8626)

Both builds passed the same checks on `EVO-X2`:

| check | default | `x86-v4` |
| --- | --- | --- |
| `cargo test -p colmat --profile ci [--features x86-v4] --test pfaffian --test no_step_alloc` | 21 + 1 passed | 21 + 1 passed |
| `cargo test -p colmat --profile ci [--features x86-v4] --lib linalg::pfaffian` | 5 passed | 5 passed |
| `cargo test -p colmat --profile ci --features bench-internals[,x86-v4] --test pfaffian_dispatch_avx512` | 1 passed | 1 passed |

Untimed smoke correctness (`results/smoke-correctness.csv`, 96 rows = 12 seeded matrices ×
{Fortran reference, mvmc-rs, colmat default, colmat x86-v4} across the tested widths): every
colmat row matched the PfaPack Fortran reference within `5e-10 * max(|got|, |ref|)`; maximum
absolute difference `7.271960811294775e-15`. Runtime lanes/lane counts reported by the probes were
`pulp::x86::v3::V3` (4/2) for default and `pulp::x86::v4::V4` (8/4) for `x86-v4`.

## Timed cells (80 rows = 10 cells × 8 implementations/widths)

Numbers are the recorded medians (`median_seconds` × 1000) from `results/cell-<dtype>-<n>.jsonl`;
machine-readable rows are in `rows.tsv`. `Team8` rows use CPUs `0-7`; `Team4` rows use `0-3`.

### f64 (ms, median)

| n | job | Fortran 1T | mvmc 1T | colmat default Seq | colmat x86-v4 Seq | default Team4 | x86-v4 Team4 | default Team8 | x86-v4 Team8 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | `8627` | 0.011652 | 0.020342 | 0.012921 | 0.012233 | 0.011819 | 0.011370 | 0.011699 | 0.011208 |
| 128 | `8628` | 0.076870 | 0.135693 | 0.069829 | 0.066854 | 0.050931 | 0.049432 | 0.048120 | 0.045655 |
| 256 | `8629` | 0.874594 | 1.257033 | 0.457518 | 0.436791 | 0.235202 | 0.223844 | 0.193605 | 0.180941 |
| 512 | `8630` | 6.884360 | 10.198290 | 3.510054 | 3.281005 | 1.410537 | 1.320788 | 0.967183 | 0.913333 |
| 1024 | `8686` | 43.144849 | 69.115594 | 27.427548 | 24.680777 | 8.612969 | 8.074907 | 5.512596 | 5.168059 |

### c64 (ms, median)

| n | job | Fortran 1T | mvmc 1T | colmat default Seq | colmat x86-v4 Seq | default Team4 | x86-v4 Team4 | default Team8 | x86-v4 Team8 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | `8687` | 0.039936 | 0.074327 | 0.027278 | 0.022397 | 0.023187 | 0.018866 | 0.022824 | 0.018437 |
| 128 | `8633` | 0.344159 | 0.603882 | 0.147918 | 0.125477 | 0.103623 | 0.087161 | 0.094978 | 0.079953 |
| 256 | `8634` | 2.155450 | 4.860902 | 0.898179 | 0.833521 | 0.464984 | 0.406604 | 0.381255 | 0.324891 |
| 512 | `8635` | 16.797404 | 37.465415 | 6.376398 | 6.031656 | 2.530393 | 2.324932 | 1.846964 | 1.618004 |
| 1024 | `8636` | 147.876598 | 290.286158 | 48.177274 | 47.990820 | 15.819559 | 14.786964 | 10.078582 | 9.148293 |

## Campaign bars and default-vs-x86-v4 ratios

`best 1T` below is the faster of the two colmat `Seq` builds at the same `n`/dtype (which is also
faster than both `Fortran 1T` and `mvmc 1T` for every `n >= 256`).

| dtype | n | Seq default / Fortran 1T | Seq x86-v4 / Fortran 1T | Team8 default speedup vs best 1T | Team8 x86-v4 speedup vs best 1T | default / x86-v4 Seq | default / x86-v4 Team8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `f64` | 64 | 1.1089 | 1.0499 | 1.0456 | 1.0914 | 1.0563 | 1.0438 |
| `f64` | 128 | 0.9084 | 0.8697 | 1.3893 | 1.4643 | 1.0445 | 1.0540 |
| `f64` | 256 | 0.5231 | 0.4994 | 2.2561 | 2.4140 | 1.0475 | 1.0700 |
| `f64` | 512 | 0.5099 | 0.4766 | 3.3923 | 3.5923 | 1.0698 | 1.0590 |
| `f64` | 1024 | 0.6357 | 0.5720 | 4.4772 | 4.7756 | 1.1113 | 1.0667 |
| `c64` | 64 | 0.6830 | 0.5608 | 0.9813 | 1.2148 | 1.2179 | 1.2379 |
| `c64` | 128 | 0.4298 | 0.3646 | 1.3211 | 1.5694 | 1.1788 | 1.1879 |
| `c64` | 256 | 0.4167 | 0.3867 | 2.1863 | 2.5655 | 1.0776 | 1.1735 |
| `c64` | 512 | 0.3796 | 0.3591 | 3.2657 | 3.7278 | 1.0572 | 1.1415 |
| `c64` | 1024 | 0.3258 | 0.3245 | 4.7617 | 5.2459 | 1.0039 | 1.1017 |

- `Seq <= 1.05 * Fortran 1T`: met by `x86-v4` Seq at every cell (worst `f64/64` 1.0499); default
  Seq meets it at 9 of 10 cells and misses `f64/64` at 1.1089.
- `Team8 >= 4x best 1T at n >= 256`: met at `n=1024` only (`f64` 4.4772 default / 4.7756 x86-v4;
  `c64` 4.7617 / 5.2459); `n=256` is 2.1863–2.5655x and `n=512` is 3.2657–3.7278x, below 4x.
- `x86-v4` is faster than default in all 30 timed `(dtype, n, width)` pairs (`default/x86-v4`
  1.0039–1.2379).
- `Team32` scaling was not measured (held per owner; 16 physical cores on `evo2`).

## Files

- `README.md`: this record.
- `harness/`: the evo2 probe sources and Slurm scripts used for the run (including the
  dry-run-capable `build_and_verify.sbatch` / `cell.sbatch` and `submit_chain_p305.sh`).
- `results/`: `cell-<dtype>-<n>.jsonl` (10 files, 80 rows total), `freq/` (active-only MHz CSVs),
  `host-facts.txt`, `matrices-manifest.json`, `smoke-correctness.csv`, `binaries.sha256`,
  `jobs.tsv` (chain `8626`–`8636` plus re-runs `8686`, `8687`).
- `logs/`: final build/verify/test logs (`8626`), cell job logs (`8627`–`8636`, `8686`, `8687`),
  the idle-gate failures (`slurm-8631-f64-1024.out`, `slurm-8632-c64-64.out`), dry-run logs and
  `dryrun-requeue-8631-8632.log`.
- `rows.tsv`: all 80 timed rows with identity, affinity/idle/SIMD/match flags, medians, quartiles,
  Pfaffian value and frequency summary.

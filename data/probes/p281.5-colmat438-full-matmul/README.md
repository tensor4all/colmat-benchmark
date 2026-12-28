7b9ad9af145a9ee61eff22def10fdc9453562398

# p281.5: before/after `colmat::matmul` over the colmat-benchmark set (`colmat-rs#438`)

Status: complete — all 12 cells (before `7b9ad9af145a9ee61eff22def10fdc9453562398` and after
`8b04bff659eb62fd895f97126b6db6ca30f26ef3`) are recorded under
`data/results/evo2-zen5-16c-smt-off/colmat-kernels/` (24 run directories, 12 cells × 2 arms).
`colmat-rs#490` (the PATCHSET docs entry) merged later (2026-12-26T14:22Z) and is not contained in
`8b04bff6`.

Scope decisions:

- Before revision: `7b9ad9af145a9ee61eff22def10fdc9453562398` is the last certified pin on colmat-rs main
  before `8b04bff6` (`pins/colmat.rev`, colmat 0.35.0) and the revision the last merged weekly record
  (colmat-benchmark#365) used. `67eb1322` is not used: colmat-benchmark#392 carries a PIN WARNING that a
  row at that revision measures the bisected regression, not the gate.
- After revision: `8b04bff659eb62fd895f97126b6db6ca30f26ef3` (colmat-rs#478, `colmat-rs#438`).
  `colmat-rs#490` (the PATCHSET docs entry) merged later (2026-12-26T14:22Z) and is not contained in
  `8b04bff6`.
- The full set, from `docs/benchmark-set.md`: the evo2 row lists only the `small` suite
  (`colmat-kernels`) with vendor arms OpenBLAS, MKL and AOCL and thread rows 1, 4, 8, 16; the same file
  explicitly places `colmat-kernels-large` on evo2 outside the set. The `small`/`large`/`c64` suites of
  `ohtaka-cpu` and `ohtaka-fat` are not reachable from an evo slot (no host key), so the full set
  measurable here is evo2's `small` share. `colmat-kernels.yaml` declares dtypes
  `f64, c64, f32, c32`, orders `c, f`, family `gemm`, and gemm regimes `gemm-small`, `gemm-mid`,
  `gemm-tall`, `gemm-wide`; all are measured. OpenBLAS's `vendor_families` includes `gemm`.
- Host: `evo2` (`EVO-X2`, profile `evo2-zen5-16c-smt-off`, `nproc=16`, SMT off, boost=0, governor
  `performance`, 3.0 GHz cap). `exclusive_machine` is not declared: evo2 is isolated by Slurm.
- One cell = one `(suite, vendor, thread row)` exclusive `perf` Slurm job (12 cells); each job measures
  the before revision then the after revision back-to-back with the campaign recorder
  (`scripts/record_run.py`, `--reps 5 --aa 3 --prime-ms 250`, `--no-publish --allow-local-commits`).
  Every row carries host, measured active-only MHz (in-cell sampler, idle 2,000,000 kHz samples
  excluded), nproc, threads and the job id, with the full 40-hex before revision in column 0
  (`rows.tsv`; per-case ratios in `case-ratios.tsv`).

Earlier pending submissions (jobs 4517-4557, 21 cells, and 4571-4593, 12 cells with comma-separated
`--export` lists truncated by Slurm) were cancelled before any job ran and replaced by the chain below.
The first had included `colmat-kernels-large` on evo2 (outside the set) and only `f64,c64` (not the
suite's full declared dtype grid); the submitter now encodes comma-separated dtype/regime lists with
`+` for `--export` and `run.sbatch` decodes them.

## Submission

The 12 cells are submitted as one `afterany` chain on the evo2 `perf` partition (`jobs.tsv`), each after
a passing `sbatch --test-only` dry run. Results root on evo2: `~/work/p281.5/` (`results/`, `logs/`,
`jobs.tsv`).

The original aocl-16t job `4629` recorded 3 failed `gemm-small` timing cells and is not part of the
record. The retry job `8738` failed in the recorder's rehearsal before timing:
`threads.allocation.ok is false: 16T: 4 of 16 cells reported no Cpus_allowed_list`. That was a recorder
gap in `campaign-toolkit`: the verify path merged hidden part CSVs but did not move their `.affinity`
sidecars to `verify-*.csv.affinity`, so 4 of the 16 cells (the 4 verify cells) had no sidecar while the
allocation judge itself was correct. `campaign-toolkit#209`
(`35278e70fc23344d17043a7528b4e31fd6e709d4`) fixes the verify path and adds the rehearsal test; it is
in `campaign-toolkit` main `4d1ddd57e37a5748c0761515bbd9e92e73308748`. The cell was requeued as job
`8740` (`afterany:8738`) with the branch's toolkit pin
`764e66540baf6577ccf2da340e620173637961b9` and harness
`eb5509c3976afe7b48d8090cf6605e40765cc2b8`, and completed both arms. `jobs.tsv` and `jobs-retry.tsv`
carry the submission and retry records.

## Results

Host `EVO-X2`, profile `evo2-zen5-16c-smt-off`, nproc 16, SMT off, boost=0, governor `performance`,
`scaling_max_freq=3000000` kHz. Every run's `threads.allocation.ok` and `threads.frequency.ok` are true
and no run has `failed_cells`; the 4T, 8T and 16T runs record below-floor frequency samples (1T runs
have none; per-run `below_floor_count` in `run.yaml` is 19-96 at 4T/8T and 23-176 at 16T). Every
below-floor sample across all 24 runs is an exact 2,000,000 kHz idle P-state dip, and no active sample
is below 2,850,000 kHz; active-only MHz median is ~2.97 GHz (idle 2,000,000 kHz samples excluded from
`rows.tsv`). 22 of the 24 runs used harness
`8237bb8201f196ad799a0f0598a8930057ef8da7` (the branch base); the aocl-16t before/after pair used harness
`eb5509c3976afe7b48d8090cf6605e40765cc2b8` (p276.2, whose pinned-workers change is needed for aocl-16t
`gemm-small`). All 24 runs used toolkit `764e66540baf6577ccf2da340e620173637961b9`; see the
`TOOLKIT-NOTE.md` in the aocl-16t directories.

Per-cell totals: for each engine, sum the 104 gemm case process times within each round and take
the median of those three `aa` round totals (`median_r(sum_c total_ms)`); after/before, positive
means slower after. (Sums of per-case medians, as derivable from `case-ratios.tsv`, differ slightly.)

| cell | job | colmat before → after (ms) | colmat | faer | vendor | 3% band |
|---|---:|---|---:|---:|---:|---|
| `small-mkl-1t` | 4607 | 242.863115 → 243.470989 | +0.25% | +0.30% | +0.18% | inside |
| `small-mkl-4t` | 4609 | 61.854165 → 61.880561 | +0.04% | +0.06% | +0.11% | inside |
| `small-mkl-8t` | 4611 | 31.999993 → 32.092791 | +0.29% | +0.24% | -0.05% | inside |
| `small-mkl-16t` | 4613 | 22.895983 → 23.775228 | **+3.84%** | -0.83% | -1.62% | **outside** |
| `small-openblas-1t` | 4615 | 243.264846 → 242.787802 | -0.20% | -0.07% | -0.08% | inside |
| `small-openblas-4t` | 4617 | 61.819746 → 61.954890 | +0.22% | +0.04% | -0.13% | inside |
| `small-openblas-8t` | 4619 | 31.940965 → 32.043857 | +0.32% | +0.41% | +0.06% | inside |
| `small-openblas-16t` | 4621 | 22.865188 → 23.812570 | **+4.14%** | -0.35% | +0.06% | **outside** |
| `small-aocl-1t` | 4623 | 243.329417 → 243.258579 | -0.03% | +0.07% | -0.23% | inside |
| `small-aocl-4t` | 4625 | 61.878397 → 61.894961 | +0.03% | +0.02% | -0.54% | inside |
| `small-aocl-8t` | 4627 | 31.993958 → 32.005917 | +0.04% | +0.12% | +0.28% | inside |
| `small-aocl-16t` | 8740 | 22.937347 → 23.732508 | **+3.47%** | -0.43% | +1.02% | **outside** |

The three 16T cells are outside the 3% acceptance band: colmat is +3.84% (mkl), +4.14% (openblas) and
+3.47% (aocl), while the unchanged faer controls move -0.83%/-0.35%/-0.43% and the vendor arms
-1.62%/+0.06%/+1.02%. All 1/4/8T cells are within ±0.4% for colmat (faer and vendor controls within
±0.6%). Per-benchmark-case ratios for all 12 cells and all three engines are in `case-ratios.tsv`
(3,744 rows; case shifts beyond 3% occur mostly in sub-20 µs dispatch-dominated shapes and in the 16T
arm). `rows.tsv` holds one row per cell with the job id, host, nproc, active MHz min/median/mean,
allocation/frequency verdicts and the per-cell ratios.

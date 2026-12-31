# p378.1: colmat-rs#516 short f64 LU panels (AVX-512F) evo2 before/after rows

Before = `460d103b6dafff60850a99233decaecf7a1550cf` (merge-base of colmat-rs `main` and PR #516 head).
After  = `61c0d883cf7136b6ee652a2a534ac361fc388966` (colmat-rs#516 head measured here).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
Harness = `a5295a04167f058429b92d047168e0f8ea4c0345`; campaign-toolkit = `4d1ddd57e37a5748c0761515bbd9e92e73308748`.

Status: rows for colmat-rs#516 are complete on evo2. The final chain is
`10278`-`10282` plus the continuation job `10291`; all three rounds of both arms
(six arm-runs per cell: before r1-r3, after r1-r3) are present for every cell.

## Jobs

- Build `10272`: COMPLETED, exit 0. Built the before/after fbench binaries and the
  four probe binaries (`build/build-provenance.json`).
- Attempt 1 cells `10273`-`10277`: produced no complete rows (the 1T pilot `10273`
  exited 1 and the chain stopped). Their logs are in `logs/`, cell records in
  `cells/`, and the incomplete 1T directory in `runs/`.
- Final chain:
  - `10278` (1T): COMPLETED, exit 0, all three rounds of both arms, plus the
    408-row short-LU probe.
  - `10279` (4T square): TIMEOUT at the 00:59:00 limit (exit 0:15), after rounds
    1-2 of both arms and round 3 before.
  - `10280` (4T rectangular): COMPLETED, exit 0, all three rounds of both arms.
  - `10281` (8T square): TIMEOUT at the 00:59:00 limit (exit 0:15), after rounds
    1-2 of both arms and round 3 before.
  - `10282` (8T rectangular): COMPLETED, exit 0, all three rounds of both arms.
  - `10291` (part 2): COMPLETED, exit 0, ran the missing round 3 after for 4T
    square and 8T square.
- Host / profile: EVO-X2, `evo2-zen5-16c-smt-off`, 16 CPUs, SMT off, boost 0,
  governor `performance`, 3.0 GHz cap; `--exclusive -c 16`, `-t 00:59:00`.

## Protocol

- Three ABBA rounds per arm (`before, after, after, before, before, after`) in one
  job per cell set; each arm-round invokes `scripts/record_run.py` with
  `--reps 5 --aa 3 --prime-ms 250 --no-publish --allow-local-commits`, so a cell
  has 9 samples per arm across the three rounds.
- Suite `p378-516-1t`: 1T, f64, F order, `lu`/`full_piv_lu`/`solve`; 62
  `(family, m, n)` cells (23, 23x8, 32, 33-47, 38x8, 39x8, 39x16, 50).
- Suite `p378-516-grid`: 4T and 8T, dtypes f64/c64/f32/c32, both orders,
  `lu`/`full_piv_lu`/`solve`; 26 `(family, m, n)` cells: squares
  32/64/96/128/256/512 for all three families, plus `lu`/`full_piv_lu` on
  1024x64, 4096x256, 64x1024, 256x4096.
- Short-LU probe (`probe/main.rs`, 1T job `10278`): 34 `(m, n, threshold)` cells
  at thresholds 8 and 24 on standard and 64-byte loop-aligned builds of before
  and after.
- Vendor arm: OpenBLAS (`lapack-openblas`). All rows report
  `allocation_ok=True`.

## Results

- `rows.tsv`: 37044 fbench rows over 30 complete run directories (6 for 1T, 24
  for the 4T/8T grid; 3 rounds x 2 arms x 3 AA samples per cell/backend/variant).
  Run directories are stored verbatim under `runs/`; two additional directories
  are the incomplete round-3 attempts of `10279` and `10281`.
- `summary.tsv` / `summary.json`: 2058 summary cells (colmat, faer and
  lapack-openblas, both default and api-inclusive variants), each with
  `before_n=after_n=9`; no cell is missing a before or after median.
- `probe_rows.tsv`: 408 probe rows (34 cells x 2 arms x 2 variants x 3 rounds).
- `compare/`: `candidate_compare.py` output for `10278` 1T r1-r3, `10280` 4T
  rectangular r1-r3 and `10282` 8T rectangular r1-r3. The compare files for
  `10279` (4T square) and `10281` (8T square) are missing because both jobs hit
  the time limit before their compare block; the missing round-3 after runs were
  completed by `10291`, which did not invoke `candidate_compare.py`.

## Files

- `run.sbatch`, `run.part2.sbatch`: build / cell / part-2 scripts.
- `submit.py`, `submit_cells.py`, `rehearse_record.py`: submission and rehearsal helpers.
- `harvest.py`: harvests `rows.tsv`, `probe_rows.tsv`, `summary.tsv` and `summary.json`.
- `jobs.tsv`, `jobs.attempt1.tsv`, `dry-runs.tsv`, `dry/`, `dry-toolkit/`: submission and preflight records.
- `build/`: build provenance, fbench info and sanity probes.
- `cells/`, `logs/`, `compare/`, `probe/`, `rehearsal/`, `failed-evidence/`: per-job records and raw evidence.
- `runs/`: raw recorder outputs for the two suites.

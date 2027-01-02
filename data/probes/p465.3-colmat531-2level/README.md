# p465.3 / p1180.1: flat vs two-level GEMM grid at 12T and 16T (evo2)

One exclusive perf Slurm job (`A-p465.3-2level-grid`, 00:45:00, nice 14500)
measures six cells in one allocation on evo2 (`evo2-zen5-16c-smt-off`, 16 CPUs,
SMT off, boost 0, governor performance): 384^3 c64, 768^3 f64, 1024^3 f64, each
at 12 and 16 threads, both orders c and f. Two arms: `1454351` (colmat-rs
`30a3836e`, threadteam 0.7.3 flat) and `165e24d` (colmat-rs `835ada38`,
threadteam 0.7.3 two levels). Three rounds alternate `1454351 165e24d /
165e24d 1454351 / 1454351 165e24d`, each with `--aa 3`, so nine process sets
per arm per cell. Each arm-round records the three declared engines (`colmat`,
`faer`, `lapack-mkl`).

Harness commit `f8e9bd10c66202f1aeb0912470510698eae676cb` is the pinned harness
`8237bb8201f196ad799a0f0598a8930057ef8da7` plus two local commits
(`harness-12t.patch`):

- `d09926b6` adds a 12T row to `evo2-zen5-16c-smt-off` (both colmat-kernels
  suites and `profiles.yaml`): 12 threads on `0-15` with no observer CPU,
  because 12 measured CPUs span both L3 domains and leave no observer CPU
  outside them; the recorder records the unobserved-row caveat exactly as for
  16T.
- `f8e9bd10` makes `fbench`'s vendor placement select the first `workers` CPUs
  of a wider allowed mask for the MKL child (`0-11` for 12 threads on `0-15`),
  so the 12T `lapack-mkl` row runs 12 threads pinned to 12 CPUs; the `colmat`
  and `faer` rows keep the harness's existing rule and stay unpinned on `0-15`
  when the mask is wider than the thread budget.

Toolkit `764e66540baf6577ccf2da340e620173637961b9`, upstream faer
`0539947ffb757a739d7e703a7d2fa0c792a909c1`, vendor MKL.

`165e24d` fbench was built on the evo worker host with rustc/cargo 1.99.0 and
the same recipe as the other arms (mkl vendor, profile `evo2-zen5-16c-smt-off`,
`CARGO_BUILD_JOBS=4`); binary sha256 and the arm `Cargo.lock` sha256 are in
`binaries.sha256` and `locks.tsv`. The staged evo2 job rebuilds both arm
binaries with its own rustc/cargo 1.100.0. A rehearsal on the evo worker host
(`P465_REHEARSE=1 bash run.sbatch rehearse mid-384-c64-12 1`, 8T on the 8-CPU
worker, one round, both arms, all three engines) returned rc=0 for each arm;
the rehearsal results are not measurements and are not committed.

Harvest:

```sh
cd ~/work/p465.3-colmat531-2level
python3 harvest.py --work-root . --out harvest
```

`harvest.py` is the p465.3 strict harvester with base arm `1454351` and harness
pin `f8e9bd10...`; it writes `rows.tsv` and `case-ratios.tsv` with the ratio
`165e24d vs 1454351`.

## Jobs

| cell | job | dependency | time limit | nice | state |
|---|---:|---|---|---|---|
| all six (grid) | 11542 | none | 00:45:00 | 14500 | FAILED before measuring: 12T `lapack-mkl` row refused (`vendor placement needs 12 distinct CPUs, got [0..15]`) |
| all six (grid) | 11544 | none | 00:45:00 | 14500 | submitted, PENDING (Resources) at the single queue check; harness `f8e9bd10` |

11542 was submitted at 2027-01-02T19:07:21Z from
`~/work/p465.3-colmat531-2level` and failed in its first arm-round
(`1454351` round 1, `mid-384-c64-12`) because the declared 12T CPU set `0-15`
has 16 CPUs while the MKL vendor child required exactly 12 allowed CPUs; its
partial evidence is kept on evo2 as `failed-11542-results/` and
`jobs-11542.tsv`.

The submit script runs the recorder's own clean-source check on the toolkit and
harness copies before `sbatch`:

```sh
PYTHONPATH="$TOOLKIT" P465_HARNESS="$HARNESS" P465_TOOLKIT="$TOOLKIT" python3 -c 'import os,pathlib,sys; from campaign_toolkit import record_run as r, descriptor; d=descriptor.set_root(pathlib.Path(os.environ["P465_HARNESS"])); tk=r.toolkit_identity(pathlib.Path(os.environ["P465_TOOLKIT"])); h={"commit": r.git(d.root,"rev-parse","HEAD"), **r.harness_source_state(d)}; bad=tk["dirty"] or h["dirty"]; print("ERROR: v2 requires clean, committed toolkit and harness source" if bad else "source check ok: toolkit=%s harness=%s" % (tk["commit"], h["commit"])); sys.exit(1 if bad else 0)' || exit 1
```

Output before submitting:

```
source check ok: toolkit=764e66540baf6577ccf2da340e620173637961b9 harness=f8e9bd10c66202f1aeb0912470510698eae676cb
```

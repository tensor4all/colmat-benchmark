# p465.3: colmat-rs#531 / threadteam-rs#159 threadteam bisection (evo2, 16T)

Bisection rehearsal of the colmat 0.37.0 16T GEMM regression (colmat-rs#531,
threadteam-rs#159) on evo2. Each arm is colmat 0.37.0 (base
`c9ed26208a4e87d12a0484ddf15a4975c38f4d78`, the `v0.37.0` tag) with
`faer/Cargo.toml`'s `threadteam` dependency pinned to one threadteam-rs
revision (a `bisect/531-tt-<short-sha>` branch of tensor4all/colmat-rs) and
`Cargo.lock` resolving that same git rev. Three primary arms are active;
four optional arms are recorded in `arms.tsv` with `active=no` and the
condition "only if unsettled".

One cell (`mid-384-c64` at 16 threads: `gemm-mid/gemm/384x384x384/c64/{c,f}/16`)
in one exclusive `perf` Slurm job. The job alternates the active arms
`1e6a9ce 0bbd67a 1454351 / 1454351 0bbd67a 1e6a9ce / 1e6a9ce 0bbd67a 1454351`
(three arm-rounds, each with `--aa 3` process sets), so nine process sets per
arm. Vendor arm MKL, upstream faer
`0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`), harness
`8237bb8201f196ad799a0f0598a8930057ef8da7`, campaign-toolkit
`764e66540baf6577ccf2da340e620173637961b9`.

## Arms

All seven `refs/heads/bisect/531-tt-*` branches exist on tensor4all/colmat-rs
(`git ls-remote origin 'refs/heads/bisect/531-tt-*'`):

| arm (threadteam short sha) | colmat-rs branch | colmat-rs commit (parent `c9ed2620`) | threadteam rev in `faer/Cargo.toml` and `Cargo.lock` | threadteam version | active |
|---|---|---|---|---|---|
| `1e6a9ce` | `bisect/531-tt-1e6a9ce` | `b67914b92291776b700c62cbb44f75880d043895` | `1e6a9ce8c963510ad18111b7d3c2b7cec94e8002` | 0.6.1 | yes (parent baseline) |
| `0bbd67a` | `bisect/531-tt-0bbd67a` | `dd717bc8754717528455c6eb0964884d0235af5a` | `0bbd67a4054ae3671e6bea77c5284ca74a465d5b` | 0.6.1 | yes (candidate "Publish and join wide team sections in two levels", threadteam-rs#99, merged 218dfad) |
| `1454351` | `bisect/531-tt-1454351` | `30a3836e76339ca6c25580a10f19222a15f53147` | `14543514857f2d55d689d96cdd2521e51ff0ad5d` | 0.7.3 | yes (flat control, threadteam-rs branch `bisect/159-flat-073`, not for merge) |
| `218dfad` | `bisect/531-tt-218dfad` | `1dfd1817e0d316a6eb5a8b52557773c5673a1ec6` | `218dfad62f7d3758676693671eb28cc51f7e215c` | 0.6.1 | no (only if unsettled) |
| `83b8c24` | `bisect/531-tt-83b8c24` | `7751b2426b92378a3ee6ed0bc9a24bd88036e7f6` | `83b8c24210e0fb64f60b91a14c64283179b08047` | 0.7.0 | no (only if unsettled) |
| `1e106ff` | `bisect/531-tt-1e106ff` | `bb1e0638ec1b3361d4e8316047989eae4b7bd736` | `1e106ff3fdb71b77494e213691e369ec552cd225` | 0.7.0 | no (only if unsettled) |
| `165e24d` | `bisect/531-tt-165e24d` | `835ada38c3e85f3c90aa36eeaad54e4949f0eb58` | `165e24df64b9bab285c895e3993259a86a2d5818` | 0.7.3 | no (only if unsettled) |

Every branch declares colmat `version = "0.37.0"` in `faer/Cargo.toml`; the
only difference from base `c9ed2620` is the pinned threadteam revision.

## Method

One cell = one exclusive `perf` Slurm job, job name `A-p465.3-mid-384-c64`,
submitted from `~/work/p465.3-colmat531-bisect`. Each arm-round invokes
`record_run_p465.py` (the probe-owned v2 verify-CSV sidecar fix; the check stays
active), with `--reps 5 --aa 3 --prime-ms 250 --no-publish --allow-local-commits`
and the two cell selectors. `--aa 3` is the recorder's v2 minimum (colmat,
faer, lapack-mkl); three arm-rounds give nine process sets per arm and the
harvest takes the median over all process sets. Power state and the idle gate
are checked around every arm-round; `run.sbatch` re-verifies the active arms'
commits, parent, colmat version and pinned threadteam rev in `Cargo.toml` and
`Cargo.lock` before measuring.

## Build and rehearsal on evo

Each active arm was cloned from the tensor4all/colmat-rs branch at the commit
above. The binaries measured in job 11540 were rebuilt inside the evo2 job with
its own rustc/cargo 1.100.0 (`build_for_faer_rev.sh --vendor mkl`), not built on
the evo worker; `binaries.sha256` lists those measured evo2-job binaries
(`2c964783...` for `1e6a9ce`, `b752141a...` for `0bbd67a`, `39420f0e...` for
`1454351`), and `locks.tsv` lists each arm's `Cargo.lock` sha256. Every arm's
`Cargo.lock` resolves its branch's threadteam rev and colmat 0.37.0. The
evo-worker rehearsal built its own fbench binaries (rustc/cargo 1.99.0) and
those are not the measured binaries. A rehearsal
(`P465_REHEARSE=1 bash run.sbatch rehearse mid-384-c64 1`, one arm-round, all
three active arms, 8T on the evo worker) returned rc=0 for each arm with
`run.yaml` ok, `library.dirty=false`, `allocation_ok=True`,
`frequency_ok=True`, `cells=2`, `aa=3`, no failed cells. The evo rehearsal
results are not measurements and are not committed.

## Staging and submission on evo2

Results root on evo2: `~/work/p465.3-colmat531-bisect/` (`harness/`, `toolkit/`,
`upstream/`, `1e6a9ce/`, `0bbd67a/`, `1454351/`, `results/`, `logs/`,
`arms.tsv`, `cells.tsv`, `jobs.tsv`, `run.sbatch`, `submit_p465_3.sh`,
`harvest.py`, `record_run_p465.py`, `rehearse_record.py`, `README.md`).
The job script begins with `cd "$SLURM_SUBMIT_DIR"` and is submitted from that
folder.

```sh
cd ~/work/p465.3-colmat531-bisect
bash submit_p465_3.sh --work-root ~/work/p465.3-colmat531-bisect --dry-run
bash submit_p465_3.sh --work-root ~/work/p465.3-colmat531-bisect --submit
```

## Jobs

| cell | job | dependency | time limit | nice | state at single post-submission check |
|---|---:|---|---|---|---|
| `mid-384-c64` | 11539 | none | 00:30:00 | 13000 | failed before measuring (dirty harness/toolkit staging) |
| `mid-384-c64` | 11540 | none | 00:30:00 | 13000 | COMPLETED (exit 0) |

11539 was submitted at 2027-01-02T18:03:10Z and failed on its first arm
(`1e6a9ce` round 1) with `ERROR: v2 requires clean, committed toolkit and
harness source`: the staged harness and toolkit checkouts were missing tracked
files under `data/` and `tests/fixture/data/` (staging prune), so the v2 clean
source check refused before any measurement. Both checkouts were restored with
`git checkout -- .` (clean status verified) and the cell was resubmitted as
11540 at 2027-01-02T18:16:30Z; the failed job's table is preserved on evo2 as
`jobs-11539.tsv`. At the single post-submission check 11540 was PENDING
(Resources); it completed with exit 0 and its sanitized log is
`logs/mid-384-c64-11540.out` (the failed job's log is
`logs/mid-384-c64-11539.out`).

## Harvest

After the job finishes:

```sh
cd ~/work/p465.3-colmat531-bisect
python3 harvest.py --work-root . --out harvest
```

`harvest.py` is strict: it exits non-zero on missing metadata, a revision/dirty
or failed_cells mismatch against the probe pins, a missing arm or round, a
non-ok timing row, zero frequency samples, or a sampled CPU set that differs
from the declared set. It writes `rows.tsv` (one row per cell) and
`case-ratios.tsv` (per-case per-engine medians for the active arms), with the
ratios `0bbd67a vs 1e6a9ce` and `1454351 vs 1e6a9ce` (colmat and faer).

Harvest results (job 11540, medians over nine process sets per arm; all
`affinity_status=ok`, `allocation_ok=True`, `frequency_ok=True`, below_floor=0).
In `rows.tsv`, `colmat_ms` and `faer_ms` are the c+f sum per process set, taken
as the median over the nine process sets:

| arm | role | `colmat_ms` (c+f sum) | vs `1e6a9ce` | `faer_ms` (c+f sum) | faer vs `1e6a9ce` |
|---|---|---:|---:|---:|---:|
| `1e6a9ce` | parent baseline | 1.139481 | — | 1.866990 | — |
| `0bbd67a` | two-level candidate | 1.314669 | +15.37 % | 1.864910 | -0.11 % |
| `1454351` | flat control | 1.140732 | +0.11 % | 1.868252 | +0.07 % |

Per-case `case-ratios.tsv` (384x384x384 c64 16T): colmat order c 0bbd67a
+15.51 % / 1454351 +0.26 %, order f +14.75 % / -0.15 %; faer and lapack-mkl
stay within ±0.5 %. The regression is colmat-only and reproduced by the
two-level candidate `0bbd67a`, not by the flat 0.7.3 control `1454351`.

`submit_p465_3.sh` and `submit_p465_1.sh` run the recorder's own clean-source
check (`campaign_toolkit.record_run.toolkit_identity` and
`harness_source_state`) on the toolkit and harness copies before any `sbatch`
and exit non-zero when either is dirty.

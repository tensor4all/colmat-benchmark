# p467.1: `tensor4all/colmat-rs#532` (Closes `#40`, row-split repair) on keyaki

Three-arm keyaki scaling verification (`householder_apply`, `linalg-tall`, `order=f`) comparing:

- **baseline** (column-only): `6a3d1a0b4e7421d7ce98393b365f69a30c4f912f` (reused 19149 binary `9a79a254716d499b7dad1cfe3cbca4f30ee976b74546fb130cb57a2956531d42`, lock `37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da`)
- **main** (row-split): `1e5771e63b0e86a581743ff19c12836ff6454781` (reused 19149 binary `3fc2c1d6101d44c8b027da7a644a48b4f3a53bbcd9dc95b11dc84376b5e629e4`, lock `37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da`)
- **branch** (`perf/40-row-split-task-limit`, PR `#532`): `4f3bd8da57a2558d0593d9066ec1eba14343ad4e`
- **upstream faer** (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- **harness** (`colmat-benchmark`): `bcc3c8086d659fb5485741ed7e9e37ce4ba03b2e`
- **toolkit** (`campaign-toolkit`, pinned by harness `requirements.txt`): `6ec21845029aa16175571ac07501bbb1abbbc5e3`

Merge gate: no cell > 3% slower than column-only baseline `6a3d1a0b`, and `16384x256` keeps its win.

> Note on PR `#532` remote tip: `origin/perf/40-row-split-task-limit` subsequently advanced 1 commit
> beyond `4f3bd8da57a2558d0593d9066ec1eba14343ad4e` to `7de57a46e827efb5c5f5112546cf194fa1229cf1`
> (`fix(householder): guard row-split team tests with threadteam and qualify uninit docs`). That
> delta touches only `#[cfg(test)]` attributes in `faer/src/linalg/householder.rs`, a
> `#[cfg(not(feature = "threadteam"))]` unused-variable binding in `faer/src/utils/cost.rs`, and
> Markdown docs (`CHANGELOG.md`, `PATCHSET.md`, worklog). This run pins the requested commit
> `4f3bd8da57a2558d0593d9066ec1eba14343ad4e`.

## Grid and Build Recipe

- Host: `keyaki` (`keyaki-zen2-60c-smt-off`, `-p cpu -w keyaki -n 1 -c 60 -t 45 --nice=14500`, class A)
- Family / regime / order: `householder_apply` / `linalg-tall` / `f` only
- Shapes: `4096x96`, `4096x256`, `16384x256`
- Dtypes: `f64`, `c64`
- Variants: `block`, `sequence`
- Threads: `16`, `32`, `60` (36 cells total)
- Backends: `colmat`, `faer` (control), `lapack-openblas`
- Interleaving: 3 rounds `(baseline, main, branch)` / `(branch, main, baseline)` / `(baseline, main, branch)`, `reps=5`, `prime_ms=250`
- Build recipe (exact 19149 recipe, executed inside the class A job with `CARGO_BUILD_JOBS=48`):
  `BENCH_VENDOR=openblas src/harness/scripts/build_for_faer_rev.sh --checkout "$PWD/src/colmat-branch" --upstream "$PWD/src/upstream-faer" --vendor openblas --out "$PWD/build/pin-openblas-branch.env" --bin fbench --target-cpu default --target-features default`
  Records `results/binaries_sha256.tsv` and `results/pin-openblas-branch.env`.

## Pre-submit Source Check (`submit.sh`)

`submit.sh` runs the recorder's own v2 clean-source check (`campaign_toolkit.record_run.toolkit_identity` and `campaign_toolkit.record_run.harness_source_state`) on `$WORK/src/toolkit` and `$WORK/src/harness` before `sbatch` and exits non-zero (`ERROR: v2 requires clean, committed toolkit and harness source`) if either copy is dirty or not a clean git checkout:

```bash
PYTHONPATH="$WORK/src/toolkit" python3 -B -c "import pathlib, sys; from campaign_toolkit import descriptor, record_run; d = descriptor.set_root(sys.argv[1]); tk = record_run.toolkit_identity(pathlib.Path(record_run.__file__).resolve().parent.parent); hs = {'commit': record_run.git(d.root, 'rev-parse', 'HEAD'), **record_run.harness_source_state(d)}; sys.exit('ERROR: v2 requires clean, committed toolkit and harness source') if (tk['dirty'] or hs['dirty']) else print(f\"SOURCE_CHECK_OK toolkit={tk['commit']} dirty={tk['dirty']} harness={hs['commit']} dirty={hs['dirty']}\")" "$WORK/src/harness"
```

Verified output before submission:

```text
SOURCE_CHECK_OK toolkit=6ec21845029aa16175571ac07501bbb1abbbc5e3 dirty=False harness=bcc3c8086d659fb5485741ed7e9e37ce4ba03b2e dirty=False
```

## Superseded Record: Job `19164` (`76e01a0511c1981bdcc50a1e324e3d869b0b06aa`)

> **SUPERSEDED — NOT the p467.1 table.** Job `19164` (`A-p467-1-colmat532`, `-n 1 -c 60 -t 45 --nice=14500`)
> measured the earlier PR `#532` head `76e01a0511c1981bdcc50a1e324e3d869b0b06aa`, which was replaced by
> `4f3bd8da57a2558d0593d9066ec1eba14343ad4e`.

- Slurm state: `COMPLETED`, ExitCode `0:0`, Start `2027-01-03T02:42:05`, End `2027-01-03T03:11:39`, Elapsed `00:29:34`, Node `keyaki`
- Superseded branch binary: `fbench-branch` sha256 `c5e66486a468199b87fda63e2835fd50e0867e395daa55e0b219506bb691851c`, `Cargo.lock` sha256 `37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da`, build time `400s` (`BUILD_VENDOR=openblas`, `BUILD_TARGET_CPU=default`, `BUILD_TARGET_FEATURES=default`, `BUILD_FORK_API=parshape`, `BUILD_TEAM_API=threadteam`, `BUILD_SYLVESTER_API=present`)
- Fetched from `keyaki` via `fetch.sh` and preserved locally under `harvested-19164-superseded-76e01a05/` (metadata archived in `superseded-19164-76e01a05/`).

## Active Job (`4f3bd8da57a2558d0593d9066ec1eba14343ad4e`)

- Slurm job ID: `19169`
- Job name: `A-p467-1-colmat532`
- Partition / node / allocation: `cpu` / `keyaki` / `-n 1 -c 60`
- Time limit: `45` min (`45:00`)
- Nice: `14500` (class A)
- Submitted at: `2027-01-03T04:04:29+09:00`
- Queue state (single post-submit check): `RUNNING` on `keyaki` (`TIME 0:03`, `CPUS 60`)
- Work folder (relative to home on primerose & keyaki): `lab-jobs-local/p467-1-colmat532/`
- Fetch command (run once `19169` is `COMPLETED` and `keyaki` is idle): `./fetch.sh` from `lab-jobs-local/p467-1-colmat532/`
- `fbench-branch` (`4f3bd8da57a2558d0593d9066ec1eba14343ad4e`) binary sha256 and `Cargo.lock` sha256 are recorded by `run.sh` into `results/binaries_sha256.tsv` and `results/pin-openblas-branch.env` during job `19169` and will be harvested upon completion.

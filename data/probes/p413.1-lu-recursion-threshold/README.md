# p413.1: wider colmat-rs LU recursion-threshold sweep (prepared, not submitted)

Status: **preparation only**. Nothing here has been submitted to Slurm. Do not submit
until hz-xiaxz's colmat-rs LU recursion-threshold change is pushed and core/owner names
the pin (`before` = its base on main, `after` = the named pushed commit).

## Pin to wait for

- `after` = the colmat-rs commit hz-xiaxz pushes for the LU recursion-threshold change,
  named by core/owner at submission time.
- `before` = its base on colmat-rs `main` (the merge-base of `before` and `after`).
- Fill `P413_BEFORE_SHA`, `P413_AFTER_SHA` and `P413_SLOT_DIR` in `pins.env` in the
  work folder (or export them) before running `submit.py dry` / `submit.py submit`.
- The threshold is `PartialPivLuParams::recursion_threshold` set through
  `Spec::new(params)` on `colmat::linalg::lu::partial_pivoting::factor::lu_in_place`
  (the same field the p378.3 colmat-rs#516 probe varied). `--threshold default` leaves
  `Auto<f64>::auto()` untouched and records the effective default threshold.

## Sweep

- Types: **f64 only**. The existing recursion-threshold probe (p378.3) covers f64 only,
  and the owner's list does not name a type; c64 would double the cells and the c64
  threshold is a separate constant (`C64_RECURSION_THRESHOLD`), so it is out of scope.
- Shapes (10): squares `24x24`, `40x40`, `48x48`, `56x56`, `96x96`, `256x256`; tall
  `1024x64`, `4096x64`, `4096x128`, `4096x256`. `1024x64` and `4096x256` are the
  existing `linalg-tall` LU benchmark shapes; `4096x64` and `4096x128` are the tall
  small-k shapes named in the brief, covering k=64 and k=128 beside k=256.
- Threads: **1** and **8**. On evo2 the 8T cells are measured on CPUs 0-7 (one L3
  domain) with the observing side pinned to 8-15; 1T is measured on CPU 0 with the
  observing side pinned outside CPU 0's L3 domain (8-15 on evo2, 4-11 on evo). The
  observer is derived from sysfs L3 topology at run time, never from a hardcoded host
  list; CPU 1 is not used as observer because it shares CPU 0's L3 domain.
- Thresholds: explicit **8, 16, 24** plus **default** as the reference. The default
  row is what the crate's `Auto<f64>::auto()` uses in that revision (8 in the current
  main); it is kept separate from explicit 8 because hz-xiaxz's change may move the
  default. `summarize.py` pairs records by `(threads, m, n, threshold_mode,
  requested_threshold)` so a default change keeps one paired default row per
  `(threads, m, n)`, with `before_threshold`/`after_threshold` (and per-arm leaf
  widths) recorded on the row.
- Alignment: fixed to `page_start` (`start_mod_4096 = 0`), the primary alignment of
  p378.3. The alignment dimension of p378.3 is not in the owner's list and would
  double the cells; both moduli are still recorded in every row.
- Protocol: each cell job runs all cells of its thread count with the arms alternating
  ABBA over three rounds (`before, after, after, before, before, after`), all in the
  same job. Threshold order alternates too (forward on rounds 1 and 3, reversed on
  round 2). Each probe invocation runs 5 reps after 250 ms priming on the measured
  CPU set, checks the page-start modulus, and records the LU residual. Each cell has
  15 pooled samples per arm.
- Cells: `cells.tsv` has **80 summary cells** (2 thread counts x 10 shapes x 4
  thresholds), 40 per cell job. With 2 arms x 3 rounds that is **480 probe records**
  (240 per cell job).

## Jobs and submission

Three jobs, all Class B nice `20000 + 100 * minutes` and job names prefixed `B-`:

| Job | Mode | Time limit | Nice | Dependency |
|---|---|---:|---:|---|
| `B-p413.1-lu-build` | `build` | 00:30:00 | 23000 | - |
| `B-p413.1-lu-t1` | `cell 1` | 00:20:00 | 22000 | `afterok` build |
| `B-p413.1-lu-t8` | `cell 8` | 00:20:00 | 22000 | `afterok` build, `afterany` 1T |

The build job builds the probe against `before` and `after`, runs 1T/8T sanity probes
at 24x24 threshold 8 and default, checks residuals and writes `build/build-provenance.json`.
Both cell jobs depend on the build with `afterok`; the 8T job follows the 1T job with
`afterany`. Each cell job checks the evo2 power state before/after each arm-round and
runs the evo2 idle gate before each arm-round through `$W/harness/scripts/evo2/common.sh`.

Setup (placeholders, on the submission slot):

```sh
W=~/work/p413.1-lu-recursion-threshold
S=~/projects/workers/<slot>/p413.1-lu-recursion-threshold
mkdir -p "$W" "$S"
cp -a data/probes/p413.1-lu-recursion-threshold/. "$W"/
git clone https://github.com/tensor4all/colmat-benchmark.git "$W/harness"
git clone https://github.com/tensor4all/colmat-rs.git "$S/colmat-before"
git clone https://github.com/tensor4all/colmat-rs.git "$S/colmat-after"
git -C "$S/colmat-before" checkout <named-before-sha>
git -C "$S/colmat-after" checkout <named-after-sha>
cat > "$W/pins.env" <<EOF
P413_BEFORE_SHA=<named-before-sha>
P413_AFTER_SHA=<named-after-sha>
P413_SLOT_DIR=$S
EOF
```

Submit (from the work folder; `submit.py` runs `sbatch` with its working directory
set to the work folder and passes `--chdir=<work folder>`, so `SLURM_SUBMIT_DIR` is
the work folder):

```sh
cd "$W"
python3 submit.py dry
python3 submit.py submit
```

Harvest (on the submission host, after the three jobs finish):

```sh
cd "$W"
python3 summarize.py --work "$W" --out "$W"
```

`summarize.py` reads `$W/probe/*.jsonl` and writes `rows.tsv`, `summary.tsv` and
`summary.json` (before/after medians, ratios, spreads, residuals, effective
thresholds and leaf widths per arm, and the default-threshold reference of the same
thread count and shape).

## Rehearsal on evo

The rehearsal ran locally on evo (worker slot affinity CPUs 4-11, boost on, shared
host; not a published measurement) with the existing p378.3 stand-in pins
`before = 460d103b6dafff60850a99233decaecf7a1550cf` and
`after = 2f16396586eb49a95a3a065826f73734696ce4cb`, because hz-xiaxz's pin is not
pushed yet. It built both probe binaries, passed the build sanity checks (4 records
per arm, residuals < 1e-8, `start_mod_4096 = 0`), and ran one shape (`24x24`) at
thresholds 8, 16 and default, 1T and 8T, before and after:

```sh
P413_REHEARSE=1 ... bash run.sbatch rehearse-build
P413_REHEARSE=1 ... bash run.sbatch rehearse 24 24 8,16,default
```

Result: 12 probe records, all rc=0 (`rehearsal/rehearsal.jsonl`,
`rehearsal/rehearsal.tsv`, `rehearsal/rehearsal.log`, `rehearsal/summary.tsv`,
`rehearsal/summary.json`). Every record has `start_mod_4096 = 0`, residuals
6.67e-16 to 8.89e-16, and leaf widths matching the threshold: explicit 8 and
default (effective threshold 8 in this pin) -> `8,8,8`; explicit 16 -> `16,8`.
Median 24x24 LU times in the rehearsal were 0.0018-0.0030 ms (5 reps after 250 ms
priming); 1T ran on CPU 4 and 8T on CPUs 4-11 because the slot itself is pinned
to 4-11, so no observer CPU was available outside that L3 domain during the
rehearsal (the real evo2 job fails closed if no observer CPU is available). The
cell-loop path was also rehearsed in a scratch copy with a 2-cell subset (12
records, rc=0) and summarized with `summarize.py`.

## Wall-time estimate

`rehearsal/estimate.tsv` is a quick after-arm timing pass on evo (5 reps after
250 ms priming per shape, default threshold): 10 shapes x 2 thread counts took
3.51 s (1T) and 4.71 s (8T), largest single invocation 0.97 s (1T 4096x256) and
1.48 s (8T 4096x256). With 4 thresholds and 6 arm-rounds, a cell job is about
1.4 min (1T) and 1.9 min (8T) of probe compute, so roughly 3-5 min each including
startup, idle gates and power checks, and the build job about 3-5 min. The
20-minute cell limits (nice 22000) and 30-minute build limit (nice 23000) are
comfortable and the two cell jobs stay far below the 60-minute ceiling; no split
is needed. Total expected wall time for the chain: about 10-15 min.

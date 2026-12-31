#!/usr/bin/env python3
"""Submit the five p378.1 cell jobs on evo2 (no build gate, no hold).

The build job 10272 is already complete and kept. #519 is done, so the chain
starts without an external dependency; each cell gates the next with afterany.
"""
import datetime
import pathlib
import shutil
import subprocess
import sys

W = pathlib.Path("/home/shinaoka/work/p378.1-colmat516")
S = pathlib.Path("/home/shinaoka/projects/workers/evo-w13/p378.1-colmat516")
H = W / "harness"
LOGS = W / "logs"
SCRIPT = W / "run.sbatch"
JOBS = W / "jobs.tsv"
MKLROOT = "/opt/intel/oneapi/mkl/2026.2"

SPEC = [
    ("p378-516-1t", ["cell", "1t"]),
    ("p378-516-4t-sq", ["cell", "grid", "sq", "4"]),
    ("p378-516-4t-rect", ["cell", "grid", "rect", "4"]),
    ("p378-516-8t-sq", ["cell", "grid", "sq", "8"]),
    ("p378-516-8t-rect", ["cell", "grid", "rect", "8"]),
]

if JOBS.exists() and not (W / "jobs.attempt1.tsv").exists():
    shutil.copy2(JOBS, W / "jobs.attempt1.tsv")

rows = ["step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tsubmitted_at"]
prev = None
for name, args in SPEC:
    dep = f"afterany:{prev}" if prev else "-"
    cmd = [
        "env", f"PYTHONPATH={S / 'toolkit'}", f"MKLROOT={MKLROOT}",
        "sbatch", "--parsable", "--time=00:59:00", f"--job-name={name}",
        f"--chdir={H}", "--nodes=1", "--ntasks=1", "--cpus-per-task=16",
        "--exclusive", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
        f"--export=ALL,P378_WORK_DIR={W},P378_SLOT_DIR={S},PYTHONPATH={S / 'toolkit'},MKLROOT={MKLROOT}",
    ]
    if prev:
        cmd.append(f"--dependency=afterany:{prev}")
    cmd += [str(SCRIPT), *args]
    res = subprocess.run(cmd, text=True, capture_output=True)
    (LOGS / f"submit2-{name}.log").write_text(
        f"$ {' '.join(cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
    if res.returncode != 0:
        sys.exit(f"submit failed for {name}: {res.stderr}")
    jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not jid.isdigit():
        sys.exit(f"no numeric job id for {name}: {res.stdout!r} {res.stderr!r}")
    prev = jid
    now = datetime.datetime.now().isoformat(timespec="seconds")
    rows.append("\t".join([name, name, jid, dep, " ".join(args), "00:59:00", now]))
    print(f"submitted {name} job {jid} dep {dep} hold=no", flush=True)

JOBS.write_text("\n".join(rows) + "\n")

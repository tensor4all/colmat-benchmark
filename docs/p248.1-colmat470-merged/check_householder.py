#!/usr/bin/env python3
import csv, subprocess, pathlib, os
W = pathlib.Path("/home/shinaoka/work/p248.1-colmat470/merged-4a5347fb")
R = W / "harness/data/results/evo2-zen5-16c-smt-off/colmat-470-merged"
rows = list(csv.DictReader(open(W / "jobs.tsv"), delimiter="\t"))
for j in rows:
    if j["family"] != "householder_apply":
        continue
    cell = f'{j["family"]}-{j["shape"]}-{j["dtype"]}-{j["threads"]}T-r{j["run"]}'
    bs = sorted(R.glob(f'*baseline-{cell}-{j["job_id"]}'))
    ms = sorted(R.glob(f'*merged-{cell}-{j["job_id"]}'))
    if len(bs) != 1 or len(ms) != 1:
        print(j["cell_id"], j["run"], j["job_id"], "missing dirs", len(bs), len(ms))
        continue
    env = {**os.environ, "PYTHONPATH": str(W / "toolkit")}
    res = subprocess.run(["python3", "harness/scripts/candidate_compare.py",
                          "--baseline", str(bs[0]), "--candidate", str(ms[0]),
                          "--checkout", str(W / "merged"),
                          "--merged-commit", "4a5347fb7a30fb629a918afb8969e2ac08be2b80",
                          "--cells", "block("],
                         text=True, capture_output=True, cwd=str(W), env=env)
    out = res.stdout.strip().splitlines()
    ctrl = [l for l in out if "faer control" in l]
    fork = [l for l in out if "block(" in l and l.strip().startswith("(")]
    print(j["cell_id"], j["run"], j["job_id"], j["shape"], j["dtype"], j["threads"],
          "rc", res.returncode, "|", ctrl[-1] if ctrl else (res.stdout[-100:] or res.stderr[-100:]),
          "|", fork[-1].strip() if fork else "")

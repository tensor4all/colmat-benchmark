#!/usr/bin/env python3
"""Dry-run and submit one repeat for p248.1 cell-runs whose comparison gate refused."""
import csv
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path("/home/shinaoka/work/p248.1-colmat470/merged-4a5347fb")
SCRIPT = W / "run.sbatch"
JOBS = W / "jobs.tsv"
ROWS = W / "rows.tsv"
RETRY_JOBS = W / "retry-jobs.tsv"
RETRY_DRY = W / "retry-dry-runs.tsv"
CANDIDATE = "4a5347fb7a30fb629a918afb8969e2ac08be2b80"
BASELINE = "9ed2c94a669eeec703c35748b3cac72fa9327b68"


def load():
    jobs = {(r["cell_id"], r["run"]): r for r in csv.DictReader(JOBS.open(), delimiter="\t")}
    rows = list(csv.DictReader(ROWS.open(), delimiter="\t"))
    refused = []
    for r in rows:
        if r["compare_gate"] != "accepted":
            j = jobs[(r["cell_id"], r["run"])]
            refused.append(j)
    return refused


def cmd_for(j, extra):
    cell_key = f'{j["family"]}-{j["shape"]}-{j["dtype"]}-{j["threads"]}T-r{j["run"]}'
    cmd = ["sbatch", "--parsable", "-p", "bench", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", "--time=01:15:00", f"--chdir={W}",
           f'--job-name=p248-{j["cell_id"]}r{j["run"]}-rep',
           f"--output={W}/logs/%j.out", f"--error={W}/logs/%j.err"] + extra + [
           str(SCRIPT), j["family"], j["shape"], j["dtype"], j["threads"], j["regime"],
           j["cell_id"], j["run"]]
    return cmd, cell_key


def main():
    mode = sys.argv[1]
    refused = load()
    if mode == "dry":
        lines = ["candidate_rev\tbaseline_rev\tcell_id\trun\tfamily\tshape\tdtype\tthreads\tregime\tstatus\tmessage"]
        failed = []
        for j in refused:
            cmd, _ = cmd_for(j, ["--test-only"])
            res = subprocess.run(cmd, text=True, capture_output=True)
            (W / "logs" / "dry" / f'sbatch-test-only-{j["cell_id"]}r{j["run"]}-rep.log').write_text(
                f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
            ok = res.returncode == 0
            msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
            if not ok:
                failed.append(f'{j["cell_id"]}r{j["run"]}')
            lines.append("\t".join([CANDIDATE, BASELINE, j["cell_id"], j["run"], j["family"],
                                    j["shape"], j["dtype"], j["threads"], j["regime"],
                                    "PASS" if ok else "FAIL", msg]))
            print(f'dry-run {"PASS" if ok else "FAIL"} cell {j["cell_id"]} run {j["run"]}: {msg}', flush=True)
        RETRY_DRY.write_text("\n".join(lines) + "\n")
        if failed:
            sys.exit(f"refusing: retry dry-run failed for {failed}")
        return
    if mode == "submit":
        after = sys.argv[2]
        rows = RETRY_DRY.read_text().splitlines()
        if any("\tFAIL\t" in r for r in rows) or len(rows) != len(refused) + 1:
            sys.exit("refusing: retry dry runs not all PASS")
        if RETRY_JOBS.exists():
            sys.exit("refusing: retry-jobs.tsv already exists")
        RETRY_JOBS.write_text("cell_id\trun\tjob_id\tdependency\tfamily\tshape\tdtype\tthreads\tregime\toriginal_job_id\tsubmitted_at\n")
        prev = after
        for j in refused:
            dep = f"afterany:{prev}"
            cmd, _ = cmd_for(j, [f"--dependency={dep}"])
            res = subprocess.run(cmd, text=True, capture_output=True)
            if res.returncode != 0:
                sys.exit(f'submit failed for cell {j["cell_id"]} run {j["run"]}: {res.stderr}')
            jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
            if not jid.isdigit():
                sys.exit(f'no numeric job id: {res.stdout!r} {res.stderr!r}')
            with RETRY_JOBS.open("a") as fh:
                fh.write("\t".join([j["cell_id"], j["run"], jid, dep, j["family"], j["shape"],
                                    j["dtype"], j["threads"], j["regime"], j["job_id"],
                                    datetime.datetime.now().isoformat(timespec="seconds")]) + "\n")
            print(f'submitted retry cell {j["cell_id"]} run {j["run"]} job {jid} dep {dep}', flush=True)
            prev = jid
        return
    sys.exit("usage: retry_p248.py dry|submit <after_jobid>")


if __name__ == "__main__":
    main()

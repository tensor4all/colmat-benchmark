#!/usr/bin/env python3
"""Record the width-64, f64/256/1T evo2 pilot inside its exclusive job."""
import hashlib
import json
import os
from pathlib import Path
import socket
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from cpu_sets import derive_row, l3_domains
from p100.measure import DEFAULT_PROFILE, run_guarded


def main():
    job = os.environ.get("SLURM_JOB_ID", "")
    if not job.isdecimal() or int(job) <= 0:
        raise SystemExit("GEVD recorder requires a positive SLURM_JOB_ID")
    binary = Path(sys.argv[1]).resolve(strict=True)
    out = Path(sys.argv[2]).resolve() / job
    out.mkdir(parents=True)
    row = derive_row(1, l3_domains())
    log = out / "guard.log"
    rc, meta = run_guarded(
        ["bash", "-ec", 'echo "measured_nproc=$(nproc)"; exec "$@"', "bash",
         str(binary), "f64", "256", "1"],
        row["measured"], log, profile=DEFAULT_PROFILE, harness=ROOT,
        observer_spec=row["observer"],
        env_extra={"PINNED_RETRIES": "1", "PINNED_WAIT": "0", "GEVD_RECORDED": "1"},
    )
    print(log.read_text(), end="")
    meta.update(observer_cpus=row["observer"], binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(),
                harness_sha=subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip())
    (out / "cell.json").write_text(json.dumps(meta, indent=2) + "\n")
    if rc or meta["freq_verdict"] != "PASS":
        raise SystemExit(f"GEVD recorder: rc={rc} freq_verdict={meta['freq_verdict']}")
    stdout = log.read_text().split("=== stdout ===\n", 1)[1].split("\n=== stderr ===", 1)[0]
    lines = stdout.splitlines()
    nproc, = [int(line.split("=", 1)[1]) for line in lines if line.startswith("measured_nproc=")]
    assert nproc == 1
    samples = [json.loads(line) for line in lines if line.startswith("{")]
    assert {s["primitive"] for s in samples} == {
        "gevd-reduce-old", "gevd-reduce-new", "gevd-solve-old", "gevd-solve-new",
    }
    for sample in samples:
        if (sample["revisions"]["colmat-rs"], sample["dtype"], sample["m"], sample["n"],
            sample["width_requested"], sample["width_effective"]) != (
            "ebac44063cd95bf2a701f29536fe10fb1c409b8e", "f64", 256, 256, 1, 1
        ):
            raise SystemExit("GEVD recorder: sample does not match the pinned pilot")
    with (out / "rows.jsonl").open("x") as rows:
        for sample in samples:
            record = {"sha": sample["revisions"]["colmat-rs"], "host": socket.gethostname(),
                      "nproc": nproc, "cpus": meta["cpus_effective"],
                      "mhz": meta["mhz_median"], "mhz_scope": "cell", "job_id": job,
                      "block_width": 64, **sample}
            print(json.dumps(record), file=rows)


if __name__ == "__main__":
    main()

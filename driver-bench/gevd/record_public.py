#!/usr/bin/env python3
"""Record one base/head public-API GEVD cell inside its exclusive Slurm job.

Usage: record_public.py <base_binary> <head_binary> <base_sha> <head_sha> \
       <out_root> <fmt> <n> <threads> <width>

The existing driver-bench/gevd binary is built once at the base revision and once
at the head revision.  Its `gevd-solve-old` arm calls the public
`Mat::self_adjoint_generalized_eigen` at whichever revision it was built against;
that arm is the gate row.  The other three arms stay in the raw record as
diagnostics.
"""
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

PUBLIC_PRIMITIVE = "gevd-solve-old"
PRIMITIVES = {
    "gevd-reduce-old", "gevd-reduce-new", "gevd-solve-old", "gevd-solve-new",
}


def parse_sha(value: str) -> str:
    if len(value) != 40 or any(c not in "0123456789abcdef" for c in value):
        raise SystemExit(f"GEVD public recorder: expected 40-hex sha, got {value!r}")
    return value


def run_one(role: str, binary: Path, expected_sha: str, out: Path, fmt: str, n: int,
            threads: int, width: int, row: dict, job: str) -> tuple[dict, list[dict]]:
    role_dir = out / role
    role_dir.mkdir()
    log = role_dir / "guard.log"
    rc, meta = run_guarded(
        ["bash", "-ec", 'echo "measured_nproc=$(nproc)"; exec "$@"', "bash",
         str(binary), fmt, str(n), str(threads), str(width)],
        row["measured"], log, profile=DEFAULT_PROFILE, harness=ROOT,
        observer_spec=row["observer"] or None,
        env_extra={"PINNED_RETRIES": "3", "PINNED_WAIT": "10", "GEVD_RECORDED": "1"},
    )
    text = log.read_text()
    print(f"=== {role} ===\n{text}", end="")
    meta.update(
        observer_cpus=row["observer"],
        binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(),
        harness_sha=subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True
        ).strip(),
        role=role,
        expected_colmat_sha=expected_sha,
        l3_local=row["l3_local"],
        l3_domains_spanned=row["l3_domains_spanned"],
        unobserved=(not row["observer"]),
    )
    (role_dir / "cell.json").write_text(json.dumps(meta, indent=2) + "\n")
    if rc or meta["freq_verdict"] != "PASS":
        raise SystemExit(
            f"GEVD public recorder: role={role} rc={rc} freq_verdict={meta['freq_verdict']}"
        )
    stdout = text.split("=== stdout ===\n", 1)[1].split("\n=== stderr ===", 1)[0]
    lines = stdout.splitlines()
    nproc, = [int(line.split("=", 1)[1]) for line in lines if line.startswith("measured_nproc=")]
    assert nproc == threads, f"measured_nproc={nproc} != threads={threads}"
    samples = [json.loads(line) for line in lines if line.startswith("{")]
    assert {s["primitive"] for s in samples} == PRIMITIVES, "unexpected primitive set"
    for sample in samples:
        if (sample["revisions"]["colmat-rs"], sample["dtype"], sample["m"], sample["n"],
            sample["width_requested"], sample["width_effective"]) != (
            expected_sha, fmt, n, n, threads, threads
        ):
            raise SystemExit(
                f"GEVD public recorder: sample does not match requested cell/role={role}"
            )
        if not (isinstance(sample.get("residual"), (int, float))
                and sample["residual"] == sample["residual"]):
            raise SystemExit(f"GEVD public recorder: non-finite residual in role={role}")
    records = []
    for sample in samples:
        records.append({
            "sha": sample["revisions"]["colmat-rs"],
            "role": role,
            "host": socket.gethostname(),
            "nproc": meta["nproc"],
            "measured_nproc": nproc,
            "cpus": meta["cpus_effective"],
            "observer_cpus": row["observer"],
            "l3_local": row["l3_local"],
            "l3_domains_spanned": row["l3_domains_spanned"],
            "unobserved": not row["observer"],
            "mhz": meta["mhz_median"],
            "mhz_min": meta["mhz_min"],
            "mhz_median": meta["mhz_median"],
            "mhz_max": meta["mhz_max"],
            "mhz_scope": "cell",
            "freq_verdict": meta["freq_verdict"],
            "job_id": job,
            "block_width": width,
            "candidate_reduction_variant": "pinned-public-api",
            **sample,
        })
    return meta, records


def main():
    job = os.environ.get("SLURM_JOB_ID", "")
    if not job.isdecimal() or int(job) <= 0:
        raise SystemExit("GEVD public recorder requires a positive SLURM_JOB_ID")
    if len(sys.argv) != 10:
        raise SystemExit(
            "usage: record_public.py <base_binary> <head_binary> <base_sha> <head_sha> "
            "<out_root> <fmt> <n> <threads> <width>"
        )
    base_binary = Path(sys.argv[1]).resolve(strict=True)
    head_binary = Path(sys.argv[2]).resolve(strict=True)
    base_sha = parse_sha(sys.argv[3])
    head_sha = parse_sha(sys.argv[4])
    out = Path(sys.argv[5]).resolve() / job
    fmt, n_arg, threads_arg, width_arg = sys.argv[6:10]
    if fmt not in ("f64", "c64"):
        raise SystemExit(f"GEVD public recorder: expected fmt f64 or c64, got {fmt!r}")
    n = int(n_arg)
    threads = int(threads_arg)
    width = int(width_arg)
    if n not in (256, 384, 512, 768, 1024, 2048):
        raise SystemExit(f"GEVD public recorder: unsupported n={n}")
    if threads not in (1, 2, 4, 8, 16):
        raise SystemExit(f"GEVD public recorder: unsupported threads={threads}")
    if width != 64:
        raise SystemExit(f"GEVD public recorder: expected block width 64, got {width}")
    row = derive_row(threads, l3_domains())
    if not row["l3_local"]:
        # evo2 has two 8-CPU L3 domains and no CPU outside 0-15: the gate's 16T row
        # spans both domains and has no observer.  Record that topology explicitly.
        if threads != 16 or row["observer"]:
            raise SystemExit(
                f"GEVD public recorder: {threads}T is not L3-local on this host "
                f"(spans {row['l3_domains_spanned']} L3 domains, observer "
                f"{row['observer'] or 'empty'})"
            )
    out.mkdir(parents=True)
    metas, records = {}, []
    for role, binary, sha in (
        ("base", base_binary, base_sha),
        ("head", head_binary, head_sha),
    ):
        meta, role_records = run_one(
            role, binary, sha, out, fmt, n, threads, width, row, job
        )
        metas[role] = meta
        records.extend(role_records)
    payload = {
        "job_id": job,
        "fmt": fmt,
        "n": n,
        "threads": threads,
        "block_width": width,
        "row": row,
        "base_sha": base_sha,
        "head_sha": head_sha,
        "base": metas["base"],
        "head": metas["head"],
    }
    (out / "cell.json").write_text(json.dumps(payload, indent=2) + "\n")
    with (out / "rows.jsonl").open("x") as rows:
        for record in records:
            print(json.dumps(record), file=rows)


if __name__ == "__main__":
    main()

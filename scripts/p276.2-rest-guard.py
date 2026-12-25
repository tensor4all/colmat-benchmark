#!/usr/bin/env python3
"""Submit the remaining p276.2 cells one at a time through campaign-submit,
waiting for each job to complete and validate before submitting the next.
No raw sbatch and no afterany chain.  Each cell/vendor gets a build-only job
first (campaign-submit; binary probe placeholder /bin/true because the measured
binary does not exist yet) so no cargo build runs inside a measured cell.
Already-built cell/vendors and already-recorded chunks are skipped on restart.
PENDING time never counts toward a timeout (a queued job is not a slow job);
the guard stops only on a failed terminal state, a nonzero exit code, or a
record that does not validate, writing a GUARD-STOP marker plus a notifier
line when one exists."""
from __future__ import annotations

import datetime
import json
import pathlib
import re
import shutil
import subprocess
import sys
import time
import yaml

ROOT = pathlib.Path("/home/shinaoka/work/tenferro-bench-weekly/p276.2")
CS = ROOT / "bin" / "campaign-submit"
PY = ROOT / "venv-python"
LOG = ROOT / "logs" / "rest-guard.log"
STATE = ROOT / "records" / "rest-guard-state.json"
SUBMIT_RECORD = ROOT / "records" / "submitted-chunks.json"
BUILD_RECORD = ROOT / "records" / "submitted-builds.json"
COLMAT = "7b9ad9af145a9ee61eff22def10fdc9453562398"
HARNESS = "b21e217ba50db8272ba0fc9c7cb542c4bbf1168f"
EXPECTED_CPUS = {
    1: [0],
    4: [0, 1, 2, 3],
    8: list(range(8)),
    16: list(range(16)),
}
TERMINAL = {"COMPLETED", "FAILED", "CANCELLED", "TIMEOUT", "NODE_FAIL", "PREEMPTED",
            "BOOT_FAIL", "DEADLINE", "OUT_OF_MEMORY"}


def now():
    return datetime.datetime.now().astimezone().isoformat()


def log(msg):
    line = f"{now()} {msg}"
    print(line, flush=True)
    with LOG.open("a") as fh:
        fh.write(line + "\n")


def save_state(**kw):
    data = json.loads(STATE.read_text()) if STATE.is_file() else {}
    data.update(kw)
    STATE.write_text(json.dumps(data, indent=2) + "\n")


def stop_guard(job_id, state, reason, stopped_on=None):
    """Record a guard stop in rest-guard.log, a GUARD-STOP marker file, and a notifier if present."""
    line = f"job {job_id} state={state} reason={reason}"
    log(f"STOP: {line}")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    marker = ROOT / f"GUARD-STOP-{stamp}.txt"
    marker.write_text(line + "\n")
    log(f"wrote marker {marker}")
    notifier = next((name for name in ("matrix-send", "agentd-send", "sir-send")
                     if shutil.which(name)), None)
    if notifier:
        try:
            res = run([notifier, line], timeout=30)
            log(f"notified via {notifier} rc={res.returncode}")
        except Exception as exc:  # noqa: BLE001 - notification failure must not hide the stop
            log(f"notify via {notifier} failed: {exc}")
    else:
        log("no notifier found (matrix-send/agentd-send/sir-send absent); marker only")
    save_state(status="stopped", stopped_at=now(), stopped_on=stopped_on or str(job_id),
               stopped_job=str(job_id), stop_reason=line)


def load(path):
    return json.loads(path.read_text()) if path.is_file() else []


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")


def chunk(cell, vendor, threads, tag, regimes=None, families=None):
    label = f"p276.2-{cell}-{vendor}-t{threads}-{tag}"
    extra = []
    if regimes:
        extra += ["--regimes", regimes]
    if families:
        extra += ["--families", families]
    return {"cell": cell, "vendor": vendor, "threads": str(threads), "tag": tag,
            "label": label, "regimes": regimes, "families": families, "extra": extra}


def rest_plan():
    rest = []
    for t in (1, 4, 8, 16):
        rest.append(chunk("small", "mkl", t, "a",
                          regimes="gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide"))
        rest.append(chunk("small", "mkl", t, "b", regimes="linalg-small,linalg-mid"))
    for t in (1, 4, 8, 16):
        rest.append(chunk("small", "aocl", t, "a",
                          regimes="gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide"))
        rest.append(chunk("small", "aocl", t, "b", regimes="linalg-small,linalg-mid"))
    for t in (4, 8, 16):
        rest.append(chunk("large", "openblas", t, "all",
                          regimes="linalg-large,gemm-large,linalg-boundary"))
    for t in (4, 8, 16):
        rest.append(chunk("large", "mkl", t, "a", regimes="linalg-large"))
        rest.append(chunk("large", "mkl", t, "b", regimes="linalg-boundary,gemm-large"))
    for t in (4, 8, 16):
        rest.append(chunk("large", "aocl", t, "a", regimes="linalg-large", families="full_piv_lu"))
        rest.append(chunk("large", "aocl", t, "b", regimes="linalg-large",
                          families="lu,cholesky,solve,qr_factor,qr,svd_values,svd_thin,eigh"))
        rest.append(chunk("large", "aocl", t, "c", regimes="linalg-boundary,gemm-large"))
    return rest


def run(cmd, timeout=None):
    return subprocess.run(cmd, text=True, capture_output=True, timeout=timeout)


def campaign_submit(label, checkout, binary, script, script_args, *, time_limit,
                    threads=None, suite=None, remeasure=None, scan_dir=None,
                    log_tag=None):
    tag = log_tag or label
    cmd = [
        str(CS), "--local", "--submit",
        "--workdir", str(checkout),
        "--toolkit-root", str(ROOT / "toolkit-submit"),
        "--python", str(PY),
        "--binary", str(binary),
        "--profile", "evo2-zen5-16c-smt-off",
        "--record-dir", str(scan_dir or (checkout / "data" / "results")),
        "--link-preflight-config", str(checkout / "benchmarks" / "link-preflight.yaml"),
        "--time", time_limit, "--partition", "perf",
        "--nodes", "1", "--ntasks", "1", "--cpus-per-task", "16",
        "--mem", "29000M", "--exclusive", "--parsable", "--json",
        "--job-name", label,
        "--output", str(ROOT / "logs" / f"{label}-%j.out"),
        "--error", str(ROOT / "logs" / f"{label}-%j.err"),
        "--script", str(script),
    ]
    if threads is not None:
        cmd += ["--threads", str(threads)]
    if suite is not None:
        cmd += ["--suite", suite]
    if remeasure:
        cmd += ["--remeasure", remeasure]
    cmd += ["--", *[str(a) for a in script_args]]
    log(f"campaign-submit {label}: {' '.join(cmd)}")
    res = run(cmd)
    (ROOT / "logs" / f"campaign-submit-{tag}.log").write_text(
        f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
    if res.returncode != 0:
        log(f"campaign-submit FAILED for {label} rc={res.returncode}: {res.stderr.strip()}")
        raise SystemExit(1)
    text = res.stdout.strip()
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        data = json.loads(text[start:]) if start >= 0 else None
    if not isinstance(data, dict):
        log(f"campaign-submit returned non-JSON for {label}: {text[:400]}")
        raise SystemExit(1)
    job_id = str(data.get("job_id") or "").strip()
    if not job_id.isdigit():
        log(f"campaign-submit did not return a numeric job_id for {label}: {job_id!r}")
        raise SystemExit(1)
    log(f"SUBMITTED {label} via campaign-submit job_id={job_id} partition=perf walltime={time_limit}")
    return job_id


def wait_job(job_id):
    # PENDING time never counts toward any timeout: a queued job is not a slow job.
    # Slurm's walltime limit ends a RUNNING job that overruns, so wait for a terminal state.
    last_state = None
    while True:
        res = run(["scontrol", "show", "job", job_id])
        m = re.search(r"JobState=(\S+)", res.stdout)
        state = m.group(1) if m else "UNKNOWN"
        em = re.search(r"ExitCode=(\d+):(\d+)", res.stdout)
        exit_code = f"{em.group(1)}:{em.group(2)}" if em else "0:0"
        if state in TERMINAL:
            log(f"job {job_id} terminal state={state} exit_code={exit_code}")
            return state, exit_code
        if state != last_state:
            log(f"job {job_id} state={state} exit_code={exit_code}; waiting")
            last_state = state
        time.sleep(20)


def validate_build(cell, vendor, quiet_missing=False):
    checkout = ROOT / "checkouts" / f"{cell}-{vendor}"
    fork_rev = run(["git", "-C", str(checkout / "extern" / "colmat"), "rev-parse", "HEAD"]).stdout.strip()
    target = checkout / "target" / "faer-rev" / f"{fork_rev[:12]}-{vendor}"
    bin_path = target / "release" / "fbench"
    sha_file = target / "fbench.sha256"
    pin = checkout / "target" / f"pin-{vendor}.env"
    missing = []
    problems = []
    if not bin_path.is_file() or not bin_path.stat().st_mode & 0o111:
        missing.append(f"binary missing/not executable: {bin_path}")
    if not sha_file.is_file():
        missing.append(f"sha file missing: {sha_file}")
    elif bin_path.is_file():
        actual = run(["sha256sum", str(bin_path)]).stdout.split()[0]
        expected = sha_file.read_text().strip()
        if actual != expected:
            problems.append(f"sha mismatch actual={actual} expected={expected}")
    if not pin.is_file():
        missing.append(f"pin env missing: {pin}")
    if problems or missing:
        if not (quiet_missing and not problems):
            log(f"FAIL build {cell}-{vendor}: " + "; ".join(problems + missing))
        return False
    log(f"VALID build {cell}-{vendor}: bin={bin_path} sha256={sha_file.read_text().strip()}")
    return True


def validate_chunk(rec_label, threads, cell, vendor):
    rec_path = ROOT / "records" / "chunks" / f"{rec_label}.json"
    if not rec_path.is_file():
        log(f"FAIL {rec_label}: missing chunk record {rec_path}")
        return False
    rec = json.loads(rec_path.read_text())
    problems = []
    if rec.get("validated") is not True:
        problems.append("validated is not true")
    if rec.get("measurement_revision") != COLMAT:
        problems.append(f"measurement_revision={rec.get('measurement_revision')}")
    if rec.get("harness_revision") != HARNESS:
        problems.append(f"harness_revision={rec.get('harness_revision')}")
    if rec.get("thread_budgets") != [threads]:
        problems.append(f"thread_budgets={rec.get('thread_budgets')}")
    expected = EXPECTED_CPUS[threads]
    if rec.get("vendor_workers_by_thread", {}).get(str(threads)) != expected:
        problems.append(f"vendor_workers={rec.get('vendor_workers_by_thread', {}).get(str(threads))}")
    if rec.get("worker_workers_by_thread", {}).get(str(threads)) != expected:
        problems.append(f"worker_workers={rec.get('worker_workers_by_thread', {}).get(str(threads))}")
    if not rec.get("ok_rows"):
        problems.append("ok_rows=0")
    run_yaml = pathlib.Path(rec.get("run_yaml", ""))
    if not run_yaml.is_file():
        problems.append(f"missing run.yaml {run_yaml}")
    else:
        manifest = yaml.safe_load(run_yaml.read_text())
        if manifest.get("failed_cells"):
            problems.append(f"failed_cells present: {manifest['failed_cells']}")
        alloc = (manifest.get("threads") or {}).get("allocation") or {}
        if alloc.get("ok") is not True:
            problems.append(f"threads.allocation.ok={alloc.get('ok')}")
        freq = (manifest.get("threads") or {}).get("frequency") or {}
        if freq.get("ok") is not True:
            problems.append(f"threads.frequency.ok={freq.get('ok')}")
        if manifest.get("target_profile") != "evo2-zen5-16c-smt-off":
            problems.append(f"target_profile={manifest.get('target_profile')}")
        tp = manifest.get("timing_policy") or {}
        if int(tp.get("repetitions") or 0) < 2:
            problems.append(f"timing_policy.repetitions={tp.get('repetitions')}")
        report = run_yaml.parent / "report.md"
        if not report.is_file() or "Spread guide" not in report.read_text(errors="replace"):
            problems.append("report.md spread guide missing")
    if problems:
        log(f"FAIL {rec_label}: " + "; ".join(problems))
        return False
    log(f"VALID {rec_label}: vendor_workers={rec['vendor_workers_by_thread'][str(threads)]} "
        f"worker_workers={rec['worker_workers_by_thread'][str(threads)]} "
        f"ok_rows={rec['ok_rows']} skipped_rows={rec['skipped_rows']} "
        f"measured_mhz={rec['measured_mhz']} min_mhz={rec['measured_mhz_min']} run_dir={rec['run_dir']}")
    return True


def main():
    LOG.parent.mkdir(parents=True, exist_ok=True)
    log("rest guard start")
    save_state(started_at=now(), status="running")
    chunks_rec = load(SUBMIT_RECORD)
    builds_rec = load(BUILD_RECORD)
    built = set()
    plan = rest_plan()
    total = len(plan) + len({(c["cell"], c["vendor"]) for c in plan})
    done = 0
    for c in plan:
        cell, vendor = c["cell"], c["vendor"]
        checkout = ROOT / "checkouts" / f"{cell}-{vendor}"
        suite = "colmat-kernels" if cell == "small" else "colmat-kernels-large"
        if (cell, vendor) not in built:
            built.add((cell, vendor))
            if validate_build(cell, vendor, quiet_missing=True):
                log(f"SKIP build {cell}-{vendor}: already built and validated")
                done += 1
                save_state(done=done, total=total)
                blabel = None
            else:
                blabel = f"p276.2-build-{cell}-{vendor}"
                bscript_args = [cell, vendor]
                bid = campaign_submit(
                    blabel, checkout, "/bin/true", ROOT / "scripts" / "p276.2-build.sbatch",
                    bscript_args, time_limit="00:30:00", suite=suite,
                    remeasure="p276.2 build-only job for remeasure of evo2 rows (PR #388)",
                    log_tag=blabel)
                builds_rec = [r for r in builds_rec if r.get("label") != blabel]
                builds_rec.append({
                    "label": blabel, "cell": cell, "vendor": vendor, "job_id": bid,
                    "walltime": "00:30:00", "dependency": "-", "checkout": str(checkout),
                    "log": str(ROOT / "logs" / f"{blabel}-{bid}.out"),
                    "submitted_via": "campaign-submit",
                    "note": "build-only job; /bin/true satisfies campaign-submit binary existence probe",
                })
                save(BUILD_RECORD, builds_rec)
                save_state(current_job=bid, current_label=blabel, current_kind="build")
                state, exit_code = wait_job(bid)
                if state != "COMPLETED" or exit_code != "0:0":
                    stop_guard(bid, state, f"build job {blabel} ended exit_code={exit_code}", stopped_on=blabel)
                    return 1
                if not validate_build(cell, vendor):
                    stop_guard(bid, state, f"build {blabel} did not validate", stopped_on=blabel)
                    return 1
                done += 1
                save_state(done=done, total=total)

        label = c["label"]
        threads = int(c["threads"])
        rec_path = ROOT / "records" / "chunks" / f"{label}.json"
        if rec_path.is_file():
            if validate_chunk(label, threads, cell, vendor):
                log(f"SKIP chunk {label}: already has a valid record")
                done += 1
                save_state(done=done, total=total)
                continue
            stop_guard("-", "RECORD", f"existing chunk {label} did not validate", stopped_on=label)
            return 1
        observer = "8-15" if threads in (1, 4, 8) else "none"
        binary = checkout / "target" / "faer-rev" / f"7b9ad9af145a-{vendor}" / "release" / "fbench"
        script_args = [cell, vendor, threads, label, observer, *c["extra"]]
        jid = campaign_submit(
            label, checkout, binary, ROOT / "scripts" / "p276.2-cell-pinned.sbatch",
            script_args, time_limit="00:55:00", threads=threads, suite=suite,
            remeasure="p276.2 pinned re-record of evo2 rows (PR #388)", log_tag=label)
        chunks_rec = [r for r in chunks_rec if r.get("label") != label]
        chunks_rec.append({
            "label": label, "cell": cell, "vendor": vendor, "suite": suite,
            "threads": str(threads), "tag": c["tag"], "regimes": c["regimes"],
            "families": c["families"], "job_id": jid, "walltime": "00:55:00",
            "dependency": "-", "checkout": str(checkout),
            "log": str(ROOT / "logs" / f"{label}-{jid}.out"),
            "submitted_via": "campaign-submit",
        })
        save(SUBMIT_RECORD, chunks_rec)
        save_state(current_job=jid, current_label=label, current_kind="chunk")
        state, exit_code = wait_job(jid)
        if state != "COMPLETED" or exit_code != "0:0":
            stop_guard(jid, state, f"chunk job {label} ended exit_code={exit_code}", stopped_on=label)
            return 1
        if not validate_chunk(label, threads, cell, vendor):
            stop_guard(jid, state, f"chunk {label} did not validate", stopped_on=label)
            return 1
        done += 1
        save_state(done=done, total=total)
    log(f"rest guard done: all {done} remaining jobs valid")
    save_state(status="done", finished_at=now(), done=done, total=total)
    return 0


if __name__ == "__main__":
    sys.exit(main())

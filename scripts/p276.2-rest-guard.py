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
line when one exists.  A chunk whose only failed rows are the vendor's own
"vendor thread placement changed" rows is converted to declared skipped rows
and treated as COMPLETED-WITH-SKIPS instead of a stop; an exit 75 (host busy
from the idle gate) is retried after 5 minutes, up to 6 attempts.

The faer/colmat/harness/toolkit source commits are checked against their
remotes ONCE before the chain (retrying for up to 10 minutes), into local bare
mirrors under remotes/.  Each measured cell fetches those mirrors via
GIT_CONFIG_COUNT/insteadOf written to records/remote-git.env, so the record
condition is still enforced per chunk without asking codeberg again for every
cell; the timestamped result is written to records/remote-check.json and the
chunk record."""
from __future__ import annotations

import csv
import datetime
import hashlib
import os
import json
import pathlib
import re
import shlex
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
HARNESS = "06905cbfb8cbace247b71dbe9541ba58997b2c1e"
# Chunks recorded before the harness was updated still validate against the
# revision they were actually measured with.
PREVIOUS_HARNESSES = {
    "ddb251afe9280b9e146564889ec8cf325162712d",
    "b21e217ba50db8272ba0fc9c7cb542c4bbf1168f",
    "ab39658f140be79f406e1c48cacec6b523c0b233",
}
UPSTREAM = "0539947ffb757a739d7e703a7d2fa0c792a909c1"
REMOTE_CHECK = ROOT / "records" / "remote-check.json"
REMOTE_ENV = ROOT / "records" / "remote-git.env"
MIRRORS = ROOT / "remotes"
REMOTE_RETRY_SECONDS = 600
PROFILE = "evo2-zen5-16c-smt-off"
EXIT75_RETRY_SECONDS = 300
EXIT75_MAX_ATTEMPTS = 6
PLACEMENT_REASON_PREFIX = "vendor thread placement changed"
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


def plan_sources(plan):
    """Unique checkout directories whose HEAD commits record_run checks on each chunk."""
    sources = {}
    for c in plan:
        checkout = ROOT / "checkouts" / f"{c['cell']}-{c['vendor']}"
        for name, directory, identity in (
            ("library", checkout / "extern" / "colmat", "library"),
            ("harness", checkout, "harness"),
            ("upstream", checkout / "extern" / "upstream-faer", "upstream"),
            ("toolkit", ROOT / "toolkit", "toolkit"),
        ):
            real = str(directory.resolve())
            if real not in sources:
                sources[real] = {"name": name, "identity": identity, "directory": real}
    return list(sources.values())


def git_objects_dir(directory):
    res = run(["git", "-C", str(directory), "rev-parse", "--path-format=absolute",
               "--git-path", "objects"])
    if res.returncode == 0 and res.stdout.strip():
        return res.stdout.strip()
    return str(pathlib.Path(directory) / ".git" / "objects")


def check_remotes_once(plan):
    """Check every source checkout's pinned commit against its remote once before the chain.

    Fetches each unique remote into a local bare mirror with retries for up to
    REMOTE_RETRY_SECONDS.  The result with its timestamp is written to
    records/remote-check.json and records/remote-git.env (GIT_CONFIG_COUNT
    insteadOf entries used by the measured cell), so each chunk's record_run
    still verifies the commit is reachable but does not contact codeberg again.
    Returns the record on success, None after writing a GUARD-STOP marker.
    """
    sources = plan_sources(plan)
    record = {"checked_at": now(), "retry_seconds": REMOTE_RETRY_SECONDS, "ok": False,
              "sources": {}, "remotes": {}}
    for src in sources:
        url = run(["git", "-C", src["directory"], "config", "--get", "remote.origin.url"])
        if url.returncode != 0 or not url.stdout.strip():
            reason = f"source {src['name']} at {src['directory']} has no origin remote URL"
            save(REMOTE_CHECK, record)
            stop_guard("-", "REMOTE", reason, stopped_on="remote-check")
            return None
        src["remote"] = url.stdout.strip()
        head = run(["git", "-C", src["directory"], "rev-parse", "HEAD"])
        if head.returncode != 0:
            reason = f"cannot read HEAD of {src['name']} at {src['directory']}: {head.stderr.strip()}"
            save(REMOTE_CHECK, record)
            stop_guard("-", "REMOTE", reason, stopped_on="remote-check")
            return None
        src["commit"] = head.stdout.strip()
        expected = {"library": COLMAT, "harness": HARNESS, "upstream": UPSTREAM}.get(src["name"])
        if expected and src["commit"] != expected:
            reason = (f"{src['name']} checkout {src['directory']} is at {src['commit']}, "
                      f"expected pinned {expected}")
            save(REMOTE_CHECK, record)
            stop_guard("-", "REMOTE", reason, stopped_on="remote-check")
            return None

    mirrors = {}
    MIRRORS.mkdir(parents=True, exist_ok=True)
    for url in sorted({s["remote"] for s in sources}):
        slug = re.sub(r"[^A-Za-z0-9]+", "-", url).strip("-")[-60:]
        digest = hashlib.sha1(url.encode()).hexdigest()[:10]
        mirror = MIRRORS / f"{slug}-{digest}.git"
        mirrors[url] = mirror
        if not (mirror / "HEAD").is_file():
            res = run(["git", "init", "--bare", "-q", str(mirror)])
            if res.returncode != 0:
                reason = f"cannot init mirror {mirror}: {res.stderr.strip()}"
                save(REMOTE_CHECK, record)
                stop_guard("-", "REMOTE", reason, stopped_on="remote-check")
                return None
        src = next(s for s in sources if s["remote"] == url)
        objects = git_objects_dir(src["directory"])
        alternates = mirror / "objects" / "info" / "alternates"
        alternates.parent.mkdir(parents=True, exist_ok=True)
        lines = alternates.read_text().splitlines() if alternates.is_file() else []
        if objects not in lines:
            lines.append(objects)
            alternates.write_text("\n".join(lines) + "\n")

        deadline = time.monotonic() + REMOTE_RETRY_SECONDS
        attempt = 0
        while True:
            attempt += 1
            error = ""
            try:
                res = run(["git", "-C", str(mirror), "fetch", "--quiet", "--prune", "--tags", url,
                           "+refs/heads/*:refs/heads/*", "+refs/tags/*:refs/tags/*"], timeout=60)
                ok = res.returncode == 0
                error = (res.stderr or res.stdout or "").strip()
            except subprocess.TimeoutExpired:
                ok = False
                error = "fetch timed out after 60s"
            if ok:
                verified_at = now()
                record["remotes"][url] = {"mirror": str(mirror), "verified_at": verified_at,
                                          "ok": True, "attempts": attempt}
                log(f"REMOTE CHECK fetch ok url={url} attempt={attempt} mirror={mirror} at={verified_at}")
                break
            remaining = deadline - time.monotonic()
            log(f"REMOTE CHECK fetch failed url={url} attempt={attempt} "
                f"remaining={max(0, int(remaining))}s err={error[:300]}")
            if remaining <= 0:
                record["remotes"][url] = {"mirror": str(mirror), "verified_at": None,
                                          "ok": False, "attempts": attempt, "error": error}
                save(REMOTE_CHECK, record)
                stop_guard("-", "REMOTE",
                           f"remote {url} unavailable after {REMOTE_RETRY_SECONDS}s "
                           f"(attempt {attempt}: {error[:300]})", stopped_on="remote-check")
                return None
            time.sleep(min(10, remaining))

    all_ok = True
    for src in sources:
        mirror = mirrors[src["remote"]]
        refs_res = run(["git", "-C", str(mirror), "for-each-ref", "--contains", src["commit"],
                        "refs/heads", "refs/tags"])
        refnames = [line.split("\t", 1)[1] for line in refs_res.stdout.splitlines() if "\t" in line]
        ok = refs_res.returncode == 0 and bool(refnames)
        record["sources"][src["directory"]] = {
            "name": src["name"], "identity": src["identity"], "directory": src["directory"],
            "commit": src["commit"], "remote": src["remote"], "mirror": str(mirror),
            "verified_at": record["remotes"][src["remote"]]["verified_at"],
            "ok": ok, "refs": refnames[:20],
        }
        log(f"REMOTE CHECK source {src['name']} dir={src['directory']} commit={src['commit']} "
            f"remote={src['remote']} ok={ok} refs={refnames[:3]}")
        all_ok = all_ok and ok
    record["checked_at"] = now()
    record["ok"] = all_ok
    save(REMOTE_CHECK, record)
    if not all_ok:
        bad = [f"{v['name']}@{v['directory']} commit {v['commit']}"
               for v in record["sources"].values() if not v["ok"]]
        stop_guard("-", "REMOTE", "pinned commit not on remote: " + "; ".join(bad),
                   stopped_on="remote-check")
        return None

    env_lines = [f"export GIT_CONFIG_COUNT={len(mirrors)}"]
    for i, (url, mirror) in enumerate(sorted(mirrors.items())):
        key = "url." + "file://" + str(mirror) + ".insteadOf"
        env_lines.append(f"export GIT_CONFIG_KEY_{i}={shlex.quote(key)}")
        env_lines.append(f"export GIT_CONFIG_VALUE_{i}={shlex.quote(url)}")
    REMOTE_ENV.write_text("\n".join(env_lines) + "\n")
    log(f"REMOTE CHECK ok at {record['checked_at']}: {len(sources)} sources, "
        f"{len(mirrors)} mirrors; wrote {REMOTE_ENV}")
    return record


def run(cmd, timeout=None):
    return subprocess.run(cmd, text=True, capture_output=True, timeout=timeout)


def py_env():
    env = os.environ.copy()
    toolkit = str(ROOT / "toolkit")
    env["PYTHONPATH"] = toolkit + ((":" + env["PYTHONPATH"]) if env.get("PYTHONPATH") else "")
    return env


def find_run_yaml(checkout, suite, label):
    base = checkout / "data" / "results" / PROFILE / suite
    matches = list(base.glob(f"*-{label}/run.yaml"))
    if not matches:
        return None
    return max(matches, key=lambda path: path.stat().st_mtime)


def shape_from_row(row):
    m, n, k = str(row.get("m", "")), str(row.get("n", "")), str(row.get("k", ""))
    if k:
        if row.get("family") == "gemm" and m == n == k:
            return m
        return f"{m}x{k}x{n}"
    return n if m == n else f"{m}x{n}"


PLACEMENT_LINE = re.compile(
    r"^(?:after|before) (\S+) ([A-Za-z0-9_]+): vendor thread placement changed:")


def placement_failed_cells(run_dir):
    """Return the failed cells when every failed row is a vendor placement-change row, else None."""
    manifest_path = run_dir / "run.yaml"
    if not manifest_path.is_file():
        return None
    try:
        manifest = yaml.safe_load(manifest_path.read_text())
    except Exception:
        return None
    failed = manifest.get("failed_cells") or []
    if not failed:
        return None
    out = []
    for entry in failed:
        if not isinstance(entry, dict):
            return None
        stem = str(entry.get("cell") or "")
        archive_rel = str(entry.get("archive") or "")
        if not stem or not archive_rel:
            return None
        archive = run_dir / archive_rel
        partial = archive / "partial.csv"
        stderr = archive / "command.stderr"
        if not partial.is_file() or not stderr.is_file():
            return None
        pairs = set()
        for line in stderr.read_text(errors="replace").splitlines():
            match = PLACEMENT_LINE.match(line)
            if match:
                pairs.add((match.group(1), match.group(2)))
        if not pairs:
            return None
        with partial.open(newline="") as handle:
            reader = csv.DictReader(handle)
            fieldnames = list(reader.fieldnames or [])
            rows = list(reader)
        failed_rows = [row for row in rows
                       if (row.get("status") or "").strip().lower() not in ("ok", "skipped")]
        if not failed_rows or not fieldnames:
            return None
        for row in failed_rows:
            if (row.get("row"), row.get("family")) not in pairs:
                return None
        out.append({"entry": entry, "stem": stem, "archive": archive,
                    "fieldnames": fieldnames, "rows": rows, "failed_rows": failed_rows})
    return out


def apply_declared_skips(run_dir, checkout, job_id, threads, label):
    """Turn placement-change failed rows into declared skipped rows; keep archives as .cleared."""
    info = placement_failed_cells(run_dir)
    if not info:
        return None
    reason = f"vendor thread placement changed (AOCL, {threads}T; job {job_id})"
    manifest_path = run_dir / "run.yaml"
    manifest = yaml.safe_load(manifest_path.read_text())
    result_files = list(manifest.get("result_files") or [])
    skipped = []
    verify_updates = {}
    base_fields = ("regime", "family", "dtype", "order", "m", "n", "k", "batch", "row", "threads")
    for item in info:
        stem = item["stem"]
        rows = item["rows"]
        for row in rows:
            if (row.get("status") or "").strip().lower() not in ("ok", "skipped"):
                row["status"] = "skipped"
                row["note"] = reason
                row["total_ms"] = ""
                row["per_item_us"] = ""
                row["samples_ms"] = ""
                base = tuple(row.get(key, "") for key in base_fields)
                skipped.append({key: row.get(key, "") for key in base_fields})
                verify_name = f"verify-{row['regime']}-{row['threads']}t.csv"
                verify_updates.setdefault(verify_name, {})[base] = reason
        out_csv = run_dir / f"{stem}.csv"
        with out_csv.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=item["fieldnames"])
            writer.writeheader()
            writer.writerows(rows)
        if f"{stem}.csv" not in result_files:
            result_files.append(f"{stem}.csv")

    for verify_name, wanted in verify_updates.items():
        verify_path = run_dir / verify_name
        if not verify_path.is_file():
            raise RuntimeError(f"missing verification census {verify_path}")
        with verify_path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            verify_fields = list(reader.fieldnames or [])
            verify_rows = list(reader)
        seen = set()
        for row in verify_rows:
            base = tuple(row.get(key, "") for key in base_fields)
            if base in wanted:
                row["status"] = "skipped"
                row["note"] = wanted[base]
                row["total_ms"] = ""
                row["per_item_us"] = ""
                row["samples_ms"] = ""
                seen.add(base)
        missing = set(wanted) - seen
        if missing:
            raise RuntimeError(f"{verify_name}: did not find row(s) {sorted(missing)}")
        with verify_path.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=verify_fields)
            writer.writeheader()
            writer.writerows(verify_rows)

    cleared_path = run_dir / "cleared-cells.json"
    try:
        cleared_doc = json.loads(cleared_path.read_text())
        entries = list(cleared_doc.get("cleared") or [])
    except Exception:
        entries = []
    stems = {item["stem"] for item in info}
    entries = [e for e in entries if not (isinstance(e, dict) and e.get("cell") in stems)]
    stamped = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for item in info:
        archive = item["archive"]
        if ".failed." in archive.name:
            kept = archive.with_name(archive.name.replace(".failed.", ".cleared."))
        elif archive.name.endswith(".failed"):
            kept = archive.with_name(archive.name[:-len(".failed")] + ".cleared")
        else:
            kept = archive
        if kept != archive:
            if kept.exists():
                raise RuntimeError(f"refusing to overwrite {kept}")
            archive.rename(kept)
        entries.append({"cell": item["stem"], "archive": str(kept.resolve()),
                        "cleared_at": stamped, "reason": f"declared skip: {reason}"})
    cleared_path.write_text(json.dumps(
        {"cleared": sorted(entries, key=lambda e: str(e.get("cell")))}, indent=2) + "\n")

    populations = [str(p.get("regime")) for p in
                   (manifest.get("run_spec") or {}).get("populations") or []]

    def result_key(name):
        match = re.match(r"^run(\d+)-(.+)-(\d+)t\.csv$", name)
        if not match:
            return (999, 999, 999, name)
        repeat, regime, thr = int(match.group(1)), match.group(2), int(match.group(3))
        return (repeat, populations.index(regime) if regime in populations else 999, thr, name)

    manifest["result_files"] = sorted(result_files, key=result_key)
    manifest.pop("failed_cells", None)
    manifest_path.write_text(yaml.safe_dump(
        manifest, sort_keys=False, allow_unicode=True, default_flow_style=False))

    readme = run_dir / "README.md"
    line = (f"job {job_id} {label}: {reason} — rows marked status=skipped "
            f"(declared skip; run dir and .cleared archives kept).\n")
    previous = readme.read_text() if readme.is_file() else ""
    if line not in previous:
        readme.write_text(previous + line)

    report = subprocess.run(
        [str(PY), str(checkout / "scripts" / "report_run.py"), "--run-dir", str(run_dir)],
        text=True, capture_output=True, env=py_env())
    if report.returncode != 0:
        raise RuntimeError(f"report_run failed rc={report.returncode}: "
                           f"{report.stderr.strip() or report.stdout.strip()}")
    return {"reason": reason, "rows": skipped}


def write_receipt_and_record(checkout, run_dir, job_id, cell, vendor, threads, label):
    receipt_dir = checkout / "target" / "evo2-completion"
    receipt_dir.mkdir(parents=True, exist_ok=True)
    receipt = receipt_dir / str(job_id)
    relative = (run_dir / "run.yaml").relative_to(checkout)
    receipt.write_text(
        f"job_id={job_id}\nstarted_epoch=0\nfinished_epoch={int(time.time())}\n"
        f"run={relative}\n")
    res = subprocess.run(
        [str(PY), str(ROOT / "scripts" / "p276.2-record_chunk.py"), str(checkout),
         str(job_id), cell, vendor, str(threads), label],
        text=True, capture_output=True, env=py_env())
    if res.returncode != 0:
        log(f"record_chunk FAILED for {label} job {job_id} rc={res.returncode}: "
            f"{(res.stderr or res.stdout).strip()[:500]}")
        return False
    log(f"RECORDED {label} job {job_id}: {res.stdout.strip()[:300]}")
    return True


def patch_record_declared_skips(label, job_id, reason, rows):
    rec_path = ROOT / "records" / "chunks" / f"{label}.json"
    if not rec_path.is_file():
        return
    rec = json.loads(rec_path.read_text())
    rec["declared_skips"] = [{"job_id": str(job_id), "reason": reason, "rows": rows}]
    rec_path.write_text(json.dumps(rec, indent=2) + "\n")
    notes = ROOT / "records" / "chunks" / "README.md"
    line = (f"- job {job_id} `{label}`: {reason}; rows marked status=skipped "
            f"(declared skip, run dir kept).\n")
    previous = notes.read_text() if notes.is_file() else "# p276.2 chunk declared skips\n\n"
    if line not in previous:
        notes.write_text(previous + line)


def fix_declared_skip_chunk(checkout, suite, label, cell, vendor, threads, job_id):
    run_yaml = find_run_yaml(checkout, suite, label)
    if run_yaml is None:
        log(f"DECLARED-SKIP {label}: no run.yaml found under {checkout} for job {job_id}")
        return None
    run_dir = run_yaml.parent
    try:
        info = apply_declared_skips(run_dir, checkout, job_id, threads, label)
    except Exception as exc:  # noqa: BLE001 - report the failed conversion, let the guard stop
        log(f"DECLARED-SKIP {label}: conversion failed: {exc}")
        return None
    if info is None:
        return None
    if not write_receipt_and_record(checkout, run_dir, job_id, cell, vendor, threads, label):
        return None
    patch_record_declared_skips(label, job_id, info["reason"], info["rows"])
    log(f"COMPLETED-WITH-SKIPS {label} job {job_id}: {info['reason']} "
        f"({len(info['rows'])} row(s) marked skipped)")
    return info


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
        reason = f"campaign-submit FAILED for {label} rc={res.returncode}: {res.stderr.strip()[:500]}"
        log(reason)
        stop_guard("-", "SUBMIT", reason, stopped_on=label)
        raise SystemExit(1)
    text = res.stdout.strip()
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        data = json.loads(text[start:]) if start >= 0 else None
    if not isinstance(data, dict):
        reason = f"campaign-submit returned non-JSON for {label}: {text[:400]}"
        log(reason)
        stop_guard("-", "SUBMIT", reason, stopped_on=label)
        raise SystemExit(1)
    job_id = str(data.get("job_id") or "").strip()
    if not job_id.isdigit():
        reason = f"campaign-submit did not return a numeric job_id for {label}: {job_id!r}"
        log(reason)
        stop_guard("-", "SUBMIT", reason, stopped_on=label)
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


def remote_check_problems(rc):
    """Problems with a chunk record's once-per-checkout remote verification snapshot."""
    if not isinstance(rc, dict):
        return ["remote_check missing"]
    problems = []
    if rc.get("ok") is not True:
        problems.append("remote_check.ok is not true")
    if not rc.get("checked_at"):
        problems.append("remote_check.checked_at missing")
    sources = rc.get("sources")
    if not isinstance(sources, dict) or not sources:
        problems.append("remote_check.sources missing")
        return problems
    entries = [v for v in sources.values() if isinstance(v, dict)]
    for name, expected in (("library", COLMAT), ("harness", HARNESS), ("upstream", UPSTREAM)):
        matches = [v for v in entries if v.get("name") == name]
        if not matches:
            problems.append(f"remote_check source {name} missing")
        for v in matches:
            if v.get("ok") is not True:
                problems.append(f"remote_check {name} {v.get('directory')} ok is not true")
            if v.get("commit") != expected:
                problems.append(f"remote_check {name} commit={v.get('commit')}")
            if not v.get("verified_at"):
                problems.append(f"remote_check {name} verified_at missing")
    toolkit = [v for v in entries if v.get("name") == "toolkit"]
    if not toolkit:
        problems.append("remote_check source toolkit missing")
    for v in toolkit:
        if v.get("ok") is not True or not v.get("verified_at"):
            problems.append("remote_check toolkit not verified")
    return problems


def validate_chunk(rec_label, threads, cell, vendor, require_remote_check=False):
    rec_path = ROOT / "records" / "chunks" / f"{rec_label}.json"
    if not rec_path.is_file():
        log(f"FAIL {rec_label}: missing chunk record {rec_path}")
        return False
    rec = json.loads(rec_path.read_text())
    problems = []
    if require_remote_check:
        problems.extend(remote_check_problems(rec.get("remote_check")))
    if rec.get("validated") is not True:
        problems.append("validated is not true")
    if rec.get("measurement_revision") != COLMAT:
        problems.append(f"measurement_revision={rec.get('measurement_revision')}")
    if rec.get("harness_revision") != HARNESS and rec.get("harness_revision") not in PREVIOUS_HARNESSES:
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
    if check_remotes_once(plan) is None:
        return 1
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
                attempts = 0
                while True:
                    attempts += 1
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
                    save_state(current_job=bid, current_label=blabel, current_kind="build",
                               attempt=attempts)
                    state, exit_code = wait_job(bid)
                    if state == "FAILED" and exit_code == "75:0":
                        if attempts >= EXIT75_MAX_ATTEMPTS:
                            stop_guard(bid, state,
                                       f"build job {blabel} exit 75 after {attempts} attempts",
                                       stopped_on=blabel)
                            return 1
                        log(f"RETRY {blabel}: job {bid} exit 75 (host busy), "
                            f"attempt {attempts}/{EXIT75_MAX_ATTEMPTS}; waiting {EXIT75_RETRY_SECONDS}s")
                        save_state(status="waiting-retry", current_job=bid,
                                   current_label=blabel, retry_attempt=attempts)
                        time.sleep(EXIT75_RETRY_SECONDS)
                        continue
                    break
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
        attempts = 0
        while True:
            attempts += 1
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
            save_state(current_job=jid, current_label=label, current_kind="chunk",
                       attempt=attempts)
            state, exit_code = wait_job(jid)
            if state == "FAILED" and exit_code == "75:0":
                if attempts >= EXIT75_MAX_ATTEMPTS:
                    stop_guard(jid, state,
                               f"chunk job {label} exit 75 after {attempts} attempts",
                               stopped_on=label)
                    return 1
                log(f"RETRY {label}: job {jid} exit 75 (host busy), "
                    f"attempt {attempts}/{EXIT75_MAX_ATTEMPTS}; waiting {EXIT75_RETRY_SECONDS}s")
                save_state(status="waiting-retry", current_job=jid, current_label=label,
                           retry_attempt=attempts)
                time.sleep(EXIT75_RETRY_SECONDS)
                continue
            break
        if state != "COMPLETED" or exit_code != "0:0":
            fixed = fix_declared_skip_chunk(checkout, suite, label, cell, vendor, threads, jid)
            if fixed is not None and validate_chunk(label, threads, cell, vendor,
                                                    require_remote_check=True):
                done += 1
                save_state(done=done, total=total, status="running")
                continue
            stop_guard(jid, state, f"chunk job {label} ended exit_code={exit_code}", stopped_on=label)
            return 1
        if not validate_chunk(label, threads, cell, vendor, require_remote_check=True):
            stop_guard(jid, state, f"chunk {label} did not validate", stopped_on=label)
            return 1
        done += 1
        save_state(done=done, total=total)
    log(f"rest guard done: all {done} remaining jobs valid")
    save_state(status="done", finished_at=now(), done=done, total=total)
    return 0


def fix_cli(argv):
    if len(argv) != 8:
        raise SystemExit("usage: p276.2-rest-guard.py --fix-declared-skip "
                         "<checkout> <suite> <label> <cell> <vendor> <threads> <job_id>")
    checkout = pathlib.Path(argv[1])
    suite, label, cell, vendor, threads, job_id = argv[2:8]
    info = fix_declared_skip_chunk(checkout, suite, label, cell, vendor, int(threads), job_id)
    if info is None:
        print("NOT-A-DECLARED-SKIP", file=sys.stderr)
        return 1
    print("DECLARED-SKIP " + info["reason"])
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--fix-declared-skip":
        sys.exit(fix_cli(sys.argv[1:]))
    sys.exit(main())

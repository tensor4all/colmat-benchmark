#!/usr/bin/env python3
import ast, csv, glob, json, pathlib, statistics, sys, yaml

W = pathlib.Path.home() / "work/p319.1-colmat501"
jobs = list(csv.DictReader((W / "jobs-501.tsv").open(), delimiter="\t"))
out_rows = []
for j in jobs:
    jid = j["job_id"]
    cmp_path = W / "logs" / f"{jid}.compare.json"
    out_path = W / "logs" / f"{jid}.out"
    err_path = W / "logs" / f"{jid}.err"
    rec = dict(j)
    rec["jobcomp"] = None
    try:
        import re
        for line in open("/var/log/slurm/jobcomp.log"):
            m = re.search(r"JobId=(\d+).*?Name=(\S+).*?JobState=(\S+).*? ExitCode=(\S+)", line)
            if m and m.group(1) == jid:
                rec["jobcomp"] = {"state": m.group(3), "exit": m.group(4), "name": m.group(2)}
    except FileNotFoundError:
        pass
    runs = []
    if out_path.exists():
        runs = [ln.strip() for ln in out_path.read_text().splitlines() if ln.strip().endswith("run.yaml")]
    base_dir = next((pathlib.Path(r).parent for r in runs if "baseline-" in r), None)
    cand_dir = next((pathlib.Path(r).parent for r in runs if "colmat-rs-" in r), None)
    rec["baseline_run_dir"] = str(base_dir) if base_dir else None
    rec["candidate_run_dir"] = str(cand_dir) if cand_dir else None
    def manifest(d):
        if not d or not (d / "run.yaml").exists():
            return None
        y = yaml.safe_load((d / "run.yaml").read_text())
        return {
            "commit": y["library"]["commit"],
            "dirty": y["library"].get("dirty"),
            "host": y["host"]["hostname"],
            "nproc": y["host"]["logical_cpus"],
            "mhz": y["threads"]["frequency"]["freq_khz"]["median"] / 1000.0,
            "frequency_below_floor": y["threads"]["frequency"].get("frequency_below_floor"),
            "harness": y["harness"]["commit"],
            "upstream": y["upstream"]["commit"],
            "threads": y["threads"]["counts"],
        }
    rec["baseline_manifest"] = manifest(base_dir)
    rec["candidate_manifest"] = manifest(cand_dir)
    def collect(d):
        res = {"block": [], "sequence": []}
        if not d:
            return res
        for p in sorted(d.glob("run*-target-*t.csv")):
            if ".freq." in p.name:
                continue
            with p.open() as fh:
                for row in csv.DictReader(fh):
                    if row.get("row") != "colmat" or row.get("status") != "ok":
                        continue
                    note = row.get("note", "")
                    variant = "block" if note.startswith("block(") else ("sequence" if note.startswith("sequence(") else note)
                    if variant in res:
                        samples = ast.literal_eval(row["samples_ms"])
                        res[variant].extend(float(x) for x in samples)
        return res
    rec["baseline_samples"] = collect(base_dir)
    rec["candidate_samples"] = collect(cand_dir)
    if cmp_path.exists():
        c = json.loads(cmp_path.read_text())
        rec["identity_differences"] = c.get("identity_differences")
        rec["controls"] = c.get("controls")
        rec["fork"] = c.get("fork")
        rec["status"] = "compared"
    else:
        rec["status"] = "no-compare"
        if out_path.exists():
            txt = out_path.read_text()
            rec["refusal"] = [ln.strip() for ln in txt.splitlines() if "refused" in ln.lower() or "faer control" in ln]
    out_rows.append(rec)

(W / "harvest-501.json").write_text(json.dumps(out_rows, indent=2) + "\n")
print(json.dumps({"jobs": len(out_rows), "compared": sum(r["status"] == "compared" for r in out_rows), "no_compare": [r["job_id"] for r in out_rows if r["status"] != "compared"]}, indent=2))

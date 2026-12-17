#!/usr/bin/env python3
"""p100 evo2 Slurm measurements: colmat-rs #372/#281/#315 and tcontract-rs #159.

Every measurement runs in one Slurm job (perf partition, <=30 min), samples
scaling_cur_freq from the measured CPUs while the command runs, and writes the
sampled MHz and nproc onto every result row.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import pathlib
import re
import shlex
import statistics
import subprocess
import sys
import threading
import time

THREAD_CPUS = {1: "0", 4: "0-3", 8: "0-7", 16: "0-15"}
OBSERVER = {1: "8-15", 4: "8-15", 8: "8-15", 16: None}
CPU_ROOT = pathlib.Path("/sys/devices/system/cpu")
ORIG_AFFINITY = sorted(os.sched_getaffinity(0))
ALLOC_NPROC = len(ORIG_AFFINITY)


def parse_cpus(spec: str) -> list[int]:
    out: list[int] = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-", 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def set_affinity(cpus: list[int] | None) -> None:
    os.sched_setaffinity(0, set(ORIG_AFFINITY if cpus is None else cpus))


def nproc_now() -> int:
    return ALLOC_NPROC


def read_freq_khz(cpus: list[int]) -> dict[str, int]:
    out = {}
    for c in cpus:
        try:
            out[str(c)] = int((CPU_ROOT / f"cpu{c}/cpufreq/scaling_cur_freq").read_text().strip())
        except OSError:
            pass
    return out


class FreqSampler:
    def __init__(self, cpus: list[int]):
        self.cpus = cpus
        self.samples: list[dict[str, int]] = []
        self.stop_evt = threading.Event()
        self.thread = threading.Thread(target=self._run, daemon=True)

    def _run(self) -> None:
        while not self.stop_evt.is_set():
            s = read_freq_khz(self.cpus)
            if s:
                self.samples.append(s)
            self.stop_evt.wait(0.05)

    def __enter__(self):
        self.t0 = time.monotonic()
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.stop_evt.set()
        self.thread.join(timeout=2)
        self.wall_s = time.monotonic() - self.t0

    def stats(self) -> dict[str, float | int | None]:
        vals = [v for s in self.samples for v in s.values()]
        wall = getattr(self, "wall_s", round(time.monotonic() - self.t0, 3))
        if not vals:
            return {"mhz_min": None, "mhz_median": None, "mhz_max": None,
                    "freq_samples": 0, "wall_s": round(wall, 3)}
        return {
            "mhz_min": round(min(vals) / 1000.0, 3),
            "mhz_median": round(statistics.median(vals) / 1000.0, 3),
            "mhz_max": round(max(vals) / 1000.0, 3),
            "freq_samples": len(self.samples),
            "wall_s": round(wall, 3),
        }


def run_guarded(cmd: list[str], cpus: str, log: pathlib.Path, env_extra: dict[str, str] | None = None,
                harness: pathlib.Path | None = None, pinned_csv: pathlib.Path | None = None) -> tuple[int, dict]:
    """Run cmd through benchmarks/scripts/pinned.sh on cpus, sampling MHz + nproc."""
    cpus_l = parse_cpus(cpus)
    threads = len(cpus_l)
    # Keep the orchestrator off the measured L3 domain when the profile has an observer row.
    obs = parse_cpus(OBSERVER[threads]) if OBSERVER.get(threads) else None
    set_affinity(obs)
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    env["PINNED_PLACEMENT"] = "declared"
    env.setdefault("PINNED_RETRIES", "3")
    env.setdefault("PINNED_WAIT", "30")
    env.setdefault("PINNED_EVIDENCE_DIR", str(log.parent / "failed-evidence"))
    if pinned_csv is not None:
        env["PINNED_CSV"] = str(pinned_csv)
    pinned = (harness or pathlib.Path(__file__).resolve().parents[2]) / "benchmarks/scripts/pinned.sh"
    args = ["bash", str(pinned), cpus, "--", *cmd]
    with FreqSampler(cpus_l) as fs:
        proc = subprocess.run(args, env=env, text=True, capture_output=True)
        meta = fs.stats()
    meta.update({"nproc": nproc_now(), "cpus": cpus, "cmd": " ".join(shlex.quote(x) for x in cmd),
                 "rc": proc.returncode, "wall_s": round(meta["wall_s"], 3)})
    log.write_text("=== cmd ===\n" + meta["cmd"] + "\n=== rc ===\n" + str(proc.returncode) +
                   "\n=== stdout ===\n" + proc.stdout + "\n=== stderr ===\n" + proc.stderr)
    set_affinity(None)
    return proc.returncode, meta


def shell_source(var_file: pathlib.Path, names: list[str]) -> dict[str, str]:
    script = f"set -a; source {shlex.quote(str(var_file))}; " + "; ".join(
        f"printf '%s\\t%s\\n' {n} \"${{{n}:-}}\"" for n in names)
    out = subprocess.check_output(["bash", "-c", script], text=True)
    res = {}
    for line in out.splitlines():
        k, _, v = line.partition("\t")
        res[k] = v
    return res


def write_json(path: pathlib.Path, obj) -> None:
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")


def build_fbench(harness: pathlib.Path, repo: pathlib.Path, upstream: pathlib.Path,
                 out_dir: pathlib.Path, profile: str, vendor: str = "openblas") -> pathlib.Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    env_file = out_dir / "build.env"
    env = os.environ.copy()
    env["BENCH_VENDOR"] = vendor
    env["CARGO_BUILD_JOBS"] = str(nproc_now())
    # Default to the from-source OpenBLAS arm (DYNAMIC_ARCH=1, LAPACKE linked).
    # An operator can still name a threaded system library explicitly.
    if vendor == "openblas" and env.get("P100_OPENBLAS_SYSTEM"):
        env["FBENCH_OPENBLAS_SYSTEM"] = env["P100_OPENBLAS_SYSTEM"]
    cmd = [str(harness / "scripts/build_for_faer_rev.sh"), "--checkout", str(repo),
           "--upstream", str(upstream), "--vendor", vendor, "--out", str(env_file),
           "--bin", "fbench", "--target-profile", profile]
    with FreqSampler([0]) as fs:
        proc = subprocess.run(cmd, env=env, text=True, capture_output=True)
    meta = fs.stats()
    (out_dir / "build.log").write_text(proc.stdout + "\n=== stderr ===\n" + proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(f"fbench build failed rc={proc.returncode}; see {out_dir/'build.log'}")
    vals = shell_source(env_file, ["BIN_DIR", "FAER_FORK_REV", "FAER_UPSTREAM_REV",
                                   "BUILD_TARGET_CPU", "BUILD_ENV"])
    write_json(out_dir / "build.json", {**vals, "build_mhz": meta,
                                        "nproc": nproc_now()})
    return pathlib.Path(vals["BIN_DIR"]) / "fbench"


def cmd_colmat_fbench(a) -> int:
    harness = pathlib.Path(a.harness).resolve()
    repo = pathlib.Path(a.repo).resolve()
    upstream = pathlib.Path(a.upstream).resolve()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    threads_list = [int(x) for x in a.threads.split(",")]
    print(f"colmat-fbench repo={repo} out={out} threads={threads_list}", flush=True)
    binp = build_fbench(harness, repo, upstream, out / "build", a.profile, a.vendor)
    rows: list[dict] = []
    for t in threads_list:
        cpus = a.cpus_override or THREAD_CPUS[t]
        # verify the same grid before timing
        vcmd = [str(binp), "verify", "--threads", str(t), "--n", a.shapes,
                "--dtype", a.dtypes, "--family", a.families, "--regime", a.regime,
                "--rows", a.rows]
        rc, meta = run_guarded(vcmd, cpus, out / f"verify-t{t}.log", harness=harness)
        if rc != 0:
            raise SystemExit(f"verify failed t={t} rc={rc}; see {out}/verify-t{t}.log")
        for rep in range(1, a.repeats + 1):
            csv_path = out / f"raw-t{t}-r{rep}.csv"
            if csv_path.exists():
                csv_path.unlink()
            cmd = [str(binp), "run", "--threads", str(t), "--n", a.shapes,
                   "--dtype", a.dtypes, "--family", a.families, "--regime", a.regime,
                   "--rows", a.rows, "--reps", str(a.reps), "--prime-ms", str(a.prime_ms),
                   "--statistic", "median", "--csv", str(csv_path)]
            rc, meta = run_guarded(cmd, cpus, out / f"run-t{t}-r{rep}.log", harness=harness,
                                   pinned_csv=csv_path)
            write_json(out / f"run-t{t}-r{rep}.json", meta)
            if rc != 0 or not csv_path.exists():
                raise SystemExit(f"run failed t={t} rep={rep} rc={rc}")
            with csv_path.open(newline="") as f:
                for row in csv.DictReader(f):
                    row.update({
                        "repo_rev": shell_source(out / "build/build.env", ["FAER_FORK_REV"])["FAER_FORK_REV"],
                        "threads_req": t, "cpus": cpus, "repeat": rep,
                        "nproc": meta["nproc"], "mhz_min": meta["mhz_min"],
                        "mhz_median": meta["mhz_median"], "mhz_max": meta["mhz_max"],
                        "run_wall_s": meta["wall_s"],
                        "pin": meta["cpus"], "governor": "performance", "boost": "0",
                    })
                    rows.append(row)
    if rows:
        keys = list(rows[0].keys())
        with (out / "rows.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)
    print(f"done rows={len(rows)}", flush=True)
    return 0


def cmd_colmat_llt_281(a) -> int:
    repo = pathlib.Path(a.repo).resolve()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["CARGO_BUILD_JOBS"] = str(nproc_now())
    build_log = out / "build.log"
    with FreqSampler([0]) as fs:
        proc = subprocess.run(["cargo", "build", "--release", "-p", "colmat",
                               "--features", "bench-internals", "--example", "llt_route_bench"],
                              cwd=repo, env=env, text=True, capture_output=True)
    bmeta = fs.stats()
    build_log.write_text(proc.stdout + "\n=== stderr ===\n" + proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(f"llt_route_bench build failed rc={proc.returncode}")
    rev = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    binp = repo / "target/release/examples/llt_route_bench"
    rows = []
    for t in [int(x) for x in a.threads.split(",")]:
        cpus = THREAD_CPUS[t]
        for kind, extra in [("check", []), ("route", ["--reps", str(a.reps), "--warmup", str(a.warmup),
                                                      "--n", a.n, "--bs", a.bs])]:
            cmd = [str(binp), kind, str(t), *extra]
            log = out / f"{kind}-t{t}.log"
            rc, meta = run_guarded(cmd, cpus, log)
            write_json(out / f"{kind}-t{t}.json", meta)
            if rc != 0:
                raise SystemExit(f"llt_route_bench {kind} t={t} failed rc={rc}")
            if kind == "route":
                text = log.read_text()
                for line in text.splitlines():
                    if not line.startswith("route "):
                        continue
                    d = {"repo_rev": rev, "line": line, "threads_req": t, "cpus": cpus,
                         "nproc": meta["nproc"], "mhz_min": meta["mhz_min"],
                         "mhz_median": meta["mhz_median"], "mhz_max": meta["mhz_max"],
                         "run_wall_s": meta["wall_s"], "governor": "performance", "boost": "0"}
                    for k, v in re.findall(r"(\w+)=([^\s]+)", line):
                        d[f"f_{k}"] = v
                    rows.append(d)
    write_json(out / "rows.json", {"rev": rev, "build": bmeta, "rows": rows})
    print(f"done rows={len(rows)}", flush=True)
    return 0


TCONTRACT_CASES = '''fn cases() -> Vec<Case> {
    let mut v = Vec::new();
    for &chi in &[16usize, 32, 64] {
        v.push(Case {
            class: "mps_env",
            params: format!("chi={chi}"),
            a: vec![chi, chi],
            la: ids("ab"),
            b: vec![chi, 2, chi],
            lb: ids("asc"),
            d: vec![chi, 2, chi],
            ld: ids("bsc"),
        });
    }
    for &chi in &[16usize, 32, 64] {
        v.push(Case {
            class: "mps_site",
            params: format!("chi={chi}"),
            a: vec![chi, 2, chi],
            la: ids("bsc"),
            b: vec![chi, 2, chi],
            lb: ids("bsd"),
            d: vec![chi, chi],
            ld: ids("cd"),
        });
    }
    v
}
'''


def cmd_tcontract_159(a) -> int:
    repo = pathlib.Path(a.repo).resolve()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    # Keep the disposable measurement checkout at the pinned HEAD before patching.
    subprocess.run(["git", "-C", str(repo), "checkout", "--",
                    "experiments/faer-limit-sweep"], check=True)
    exp = repo / "experiments/faer-limit-sweep"
    main_rs = exp / "src/main.rs"
    orig = main_rs.read_text()
    start = orig.index("fn cases() -> Vec<Case> {")
    end = orig.index("// ---------------------------------------------------------------------------\n// Shapes, data, oracle")
    patched = orig[:start] + TCONTRACT_CASES + "\n" + orig[end:]
    patched = patched.replace("""            dispatch::<f32>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );
            dispatch::<f64>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );
            dispatch::<C32>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );
            dispatch::<C64>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );""", """            dispatch::<f64>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );
            dispatch::<C64>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );""")
    # The experiment predates the threadteam Pool / &mut Exec API (tcontract 0.22).
    patched = patched.replace("exec: &Exec<'_>,", "exec: &mut Exec<'_>,")
    patched = patched.replace("""    if threads == 1 {
        let exec = Exec::serial();
        run_all(
            &cases,
            threads,
            &exec,
            &arms,
            reps,
            prime_ms,
            timing,
            &mut rows,
            &mut checks,
        );
    } else {
        let tp = rayon::ThreadPoolBuilder::new()
            .num_threads(threads)
            .build()
            .expect("the host pool builds");
        assert_eq!(tp.current_num_threads(), threads, "pool width");
        let pool = Pool::borrow(&tp);
        let exec = Exec::rayon(&pool);
        assert_eq!(exec.budget(), threads, "exec budget");
        run_all(
            &cases,
            threads,
            &exec,
            &arms,
            reps,
            prime_ms,
            timing,
            &mut rows,
            &mut checks,
        );
    }""", """    if threads == 1 {
        let mut exec = Exec::serial();
        run_all(
            &cases,
            threads,
            &mut exec,
            &arms,
            reps,
            prime_ms,
            timing,
            &mut rows,
            &mut checks,
        );
    } else {
        let tp = threadteam::Pool::builder()
            .threads(threads)
            .build()
            .expect("the host pool builds");
        assert_eq!(tp.width().get(), threads, "pool width");
        let pool = Pool::borrow(&tp);
        let mut exec = Exec::new(&pool, threads).expect("the exec builds");
        assert_eq!(exec.budget(), threads, "exec budget");
        run_all(
            &cases,
            threads,
            &mut exec,
            &arms,
            reps,
            prime_ms,
            timing,
            &mut rows,
            &mut checks,
        );
    }""")
    if patched == orig:
        raise SystemExit("tcontract patch did not change main.rs")
    main_rs.write_text(patched)
    cargo_toml = exp / "Cargo.toml"
    ct = cargo_toml.read_text()
    ct = ct.replace('rayon = "1.10"', 'threadteam = "0.6"')
    ct = ct.replace('strided-view = { git = "https://github.com/tensor4all/strided-rs.git", rev = "12ff2de906f4d894a4329f7dbf195b0f874f846e", version = "=0.4.6" }',
                    'strided-view = "0.18.0"')
    cargo_toml.write_text(ct)
    lock = exp / "Cargo.lock"
    if lock.exists():
        lock.unlink()
    diff = subprocess.run(["git", "-C", str(repo), "diff"], text=True, capture_output=True).stdout
    (out / "tcontract-filter.patch").write_text(diff)
    env = os.environ.copy()
    env["CARGO_BUILD_JOBS"] = str(nproc_now())
    env["RUSTFLAGS"] = "-C target-cpu=native"
    env["CARGO_TARGET_DIR"] = str(repo / "target-p100")
    proc = subprocess.run(["cargo", "build", "--release", "--manifest-path",
                           str(repo / "experiments/faer-limit-sweep/Cargo.toml")],
                          env=env, text=True, capture_output=True)
    (out / "build.log").write_text(proc.stdout + "\n=== stderr ===\n" + proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(f"tcontract experiment build failed rc={proc.returncode}")
    rev = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    binp = repo / "target-p100/release/faer-limit-sweep"
    rows = []
    unsets = ["RAYON_NUM_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
              "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"]
    for s in range(1, a.sessions + 1):
        for t in [int(x) for x in a.threads.split(",")]:
            cpus = THREAD_CPUS[t]
            csvp = out / f"raw-s{s}-t{t}.csv"
            if csvp.exists():
                csvp.unlink()
            cmd = [str(binp), "--threads", str(t), "--arms", "default,packed,faer_forced",
                   "--reps", str(a.reps), "--prime-ms", str(a.prime_ms), "--csv", str(csvp)]
            # Unset ambient thread variables: the binary asserts any value that parses != threads.
            old = {k: os.environ.pop(k, None) for k in unsets}
            try:
                rc, meta = run_guarded(cmd, cpus, out / f"run-s{s}-t{t}.log", pinned_csv=csvp)
            finally:
                for k, v in old.items():
                    if v is not None:
                        os.environ[k] = v
            write_json(out / f"run-s{s}-t{t}.json", meta)
            if rc != 0 or not csvp.exists():
                raise SystemExit(f"tcontract run session={s} t={t} rc={rc}")
            with csvp.open(newline="") as f:
                for row in csv.DictReader(f):
                    row.update({"repo_rev": rev, "threads_req": t, "cpus": cpus,
                                "session": s, "nproc": meta["nproc"],
                                "mhz_min": meta["mhz_min"], "mhz_median": meta["mhz_median"],
                                "mhz_max": meta["mhz_max"], "run_wall_s": meta["wall_s"],
                                "governor": "performance", "boost": "0"})
                    rows.append(row)
    if rows:
        keys = list(rows[0].keys())
        with (out / "rows.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)
    print(f"done rows={len(rows)}", flush=True)
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("colmat-fbench")
    f.add_argument("--harness", required=True)
    f.add_argument("--repo", required=True)
    f.add_argument("--upstream", required=True)
    f.add_argument("--out", required=True)
    f.add_argument("--profile", default="evo2-zen5-16c-smt-off")
    f.add_argument("--vendor", default="openblas")
    f.add_argument("--threads", default="1,4,8,16")
    f.add_argument("--cpus-override", default=None)
    f.add_argument("--families", required=True)
    f.add_argument("--shapes", required=True)
    f.add_argument("--dtypes", default="f64,c64")
    f.add_argument("--rows", default="colmat,faer,lapack-openblas")
    f.add_argument("--regime", default="p100")
    f.add_argument("--repeats", type=int, default=3)
    f.add_argument("--reps", type=int, default=5)
    f.add_argument("--prime-ms", type=int, default=250)
    f.set_defaults(func=cmd_colmat_fbench)

    l = sub.add_parser("colmat-llt-281")
    l.add_argument("--repo", required=True)
    l.add_argument("--out", required=True)
    l.add_argument("--threads", default="1,4,8,16")
    l.add_argument("--n", default="512,1024,2048")
    l.add_argument("--bs", default="32,64")
    l.add_argument("--reps", type=int, default=15)
    l.add_argument("--warmup", type=int, default=3)
    l.set_defaults(func=cmd_colmat_llt_281)

    t = sub.add_parser("tcontract-159")
    t.add_argument("--repo", required=True)
    t.add_argument("--out", required=True)
    t.add_argument("--threads", default="1,4,8,16")
    t.add_argument("--sessions", type=int, default=3)
    t.add_argument("--reps", type=int, default=5)
    t.add_argument("--prime-ms", type=int, default=500)
    t.set_defaults(func=cmd_tcontract_159)

    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())

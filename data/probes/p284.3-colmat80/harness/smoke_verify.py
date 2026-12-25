#!/usr/bin/env python3
"""Untimed correctness verification across all 4 Pfaffian implementations on all 12 matrices."""
from __future__ import annotations

import csv
import json
import os
import subprocess
import sys
from pathlib import Path

COLMAT_SHA = "54ab1f080431b31f670b0c3ee62e0d9bdc46dee3"
SIZES = [2, 64, 128, 256, 512, 1024]
DTYPES = ["f64", "c64"]
COLMAT_WIDTHS = [0, 4, 8]  # Seq, Team4, Team8 (Team32 is HELD and skipped)
TOL = 5e-10


def run_json(cmd: list[str], env: dict[str, str]) -> dict:
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command failed (rc={proc.returncode}): {' '.join(cmd)}\n"
            f"stdout:\n{proc.stdout}\nstderr:\n{proc.stderr}"
        )
    lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
    if not lines:
        raise RuntimeError(f"No JSON output from {' '.join(cmd)}")
    return json.loads(lines[-1])


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: smoke_verify.py WORK_ROOT")
    root = Path(sys.argv[1]).resolve()
    bin_dir = root / "bin"
    mat_dir = root / "matrices"
    out_csv = root / "results" / "smoke-correctness.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)

    fortran_bin = str(bin_dir / "fortran-runner")
    mvmc_bin = str(bin_dir / "pfaffian-mvmc-probe")
    colmat_default = str(bin_dir / "pfaffian-colmat-probe-default")
    colmat_x86v4 = str(bin_dir / "pfaffian-colmat-probe-x86v4")

    base_env = os.environ.copy()
    for k in ("ACTIVE_START_MARKER", "ACTIVE_END_MARKER", "AFFINITY_OUT"):
        base_env.pop(k, None)

    env_1t = base_env.copy()
    env_1t.update(
        {
            "OPENBLAS_NUM_THREADS": "1",
            "OMP_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1",
            "RAYON_NUM_THREADS": "1",
        }
    )

    env_team = base_env.copy()
    for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
        env_team.pop(k, None)

    rows: list[dict] = []
    refs: dict[tuple[int, str], tuple[float, float]] = {}

    for n in SIZES:
        for dtype in DTYPES:
            m = str(mat_dir / f"n{n}-{dtype}.bin")
            # 1. Fortran PfaPack reference (1T)
            f = run_json([fortran_bin, m, str(n), dtype, "1", "--smoke"], env_1t)
            assert f["blas_threads"] == 1, f"expected blas_threads=1, got {f}"
            ref = (float(f["pf_re"]), float(f["pf_im"]))
            refs[(n, dtype)] = ref
            rows.append(
                {
                    "colmat_sha": COLMAT_SHA,
                    "implementation": "fortran-pfapack",
                    "width_label": "1T",
                    "n": n,
                    "dtype": dtype,
                    "threads": 1,
                    "pf_re": f["pf_re"],
                    "pf_im": f["pf_im"],
                    "runtime_lane": f.get("runtime_lane", ""),
                    "f64_lanes": f.get("f64_lanes", ""),
                    "c64_lanes": f.get("c64_lanes", ""),
                    "match_fortran": True,
                    "max_abs_diff": 0.0,
                }
            )

            # 2. mvmc-rs API (1T)
            mv = run_json([mvmc_bin, m, str(n), dtype, "1", "--smoke"], env_1t)
            diff = max(abs(float(mv["pf_re"]) - ref[0]), abs(float(mv["pf_im"]) - ref[1]))
            scale = max(abs(float(mv["pf_re"])), abs(float(mv["pf_im"])), abs(ref[0]), abs(ref[1]), 1e-300)
            ok = diff <= TOL * scale
            rows.append(
                {
                    "colmat_sha": COLMAT_SHA,
                    "implementation": "mvmc-rs",
                    "width_label": "1T",
                    "n": n,
                    "dtype": dtype,
                    "threads": 1,
                    "pf_re": mv["pf_re"],
                    "pf_im": mv["pf_im"],
                    "runtime_lane": mv.get("runtime_lane", ""),
                    "f64_lanes": mv.get("f64_lanes", ""),
                    "c64_lanes": mv.get("c64_lanes", ""),
                    "match_fortran": ok,
                    "max_abs_diff": diff,
                }
            )
            if not ok:
                raise RuntimeError(f"mvmc-rs mismatch at n={n} {dtype}: got {mv}, ref {ref}, diff={diff}")

            # 3. colmat default and x86-v4 at Seq, Team4, Team8
            for build, exe, exp_lane, exp_f64, exp_c64 in [
                ("colmat-default", colmat_default, "pulp::x86::v3::V3", 4, 2),
                ("colmat-x86-v4", colmat_x86v4, "pulp::x86::v4::V4", 8, 4),
            ]:
                for w in COLMAT_WIDTHS:
                    r = run_json([exe, m, str(n), dtype, str(w), "--smoke"], env_1t if w == 0 else env_team)
                    if r["runtime_lane"] != exp_lane or r["f64_lanes"] != exp_f64 or r["c64_lanes"] != exp_c64:
                        raise RuntimeError(
                            f"SIMD lane mismatch for {build}: expected ({exp_lane}, {exp_f64}, {exp_c64}), "
                            f"got ({r['runtime_lane']}, {r['f64_lanes']}, {r['c64_lanes']})"
                        )
                    diff = max(abs(float(r["pf_re"]) - ref[0]), abs(float(r["pf_im"]) - ref[1]))
                    scale = max(abs(float(r["pf_re"])), abs(float(r["pf_im"])), abs(ref[0]), abs(ref[1]), 1e-300)
                    ok = diff <= TOL * scale
                    rows.append(
                        {
                            "colmat_sha": COLMAT_SHA,
                            "implementation": build,
                            "width_label": r["width_label"],
                            "n": n,
                            "dtype": dtype,
                            "threads": r["threads"],
                            "pf_re": r["pf_re"],
                            "pf_im": r["pf_im"],
                            "runtime_lane": r["runtime_lane"],
                            "f64_lanes": r["f64_lanes"],
                            "c64_lanes": r["c64_lanes"],
                            "match_fortran": ok,
                            "max_abs_diff": diff,
                        }
                    )
                    if not ok:
                        raise RuntimeError(f"{build} width={w} mismatch at n={n} {dtype}: got {r}, ref {ref}, diff={diff}")

    with out_csv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    max_diff = max(float(r["max_abs_diff"]) for r in rows)
    print(f"smoke_verify OK: rows={len(rows)} all_match=True max_abs_diff={max_diff:.3e}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

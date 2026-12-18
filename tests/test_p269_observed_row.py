"""The T1 row label is read back from the row's own evidence, never declared (#269, PR #303 review).

`scripts/evo2/p269/observed_row.py` is what `t1.sbatch` calls after each row: the mask, the L3 domain
count and the single-/split-domain class must come from the affinity the measured process reported,
and evidence that is missing, incomplete or contradictory must not come back as `ok`.
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HELPER = ROOT / "scripts" / "evo2" / "p269" / "observed_row.py"

spec = importlib.util.spec_from_file_location("p269_observed_row", HELPER)
observed_row_module = importlib.util.module_from_spec(spec)
sys.modules["p269_observed_row"] = observed_row_module
spec.loader.exec_module(observed_row_module)


def write_sysfs(root: pathlib.Path, domains: list[tuple[int, int]]) -> pathlib.Path:
    for lo, hi in domains:
        for cpu in range(lo, hi + 1):
            path = root / "sys" / "devices" / "system" / "cpu" / f"cpu{cpu}" / "cache" / "index3"
            path.mkdir(parents=True, exist_ok=True)
            (path / "shared_cpu_list").write_text(f"{lo}-{hi}\n", encoding="utf-8")
    return root


def write_run(
    run_dir: pathlib.Path,
    cpus: list[str | None],
    observer: str | None,
    placement: str = "allocated",
    width: int = 1,
    cpu_sets: bool = True,
) -> None:
    run_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        json.dumps({"placement": {"mode": placement, **({"cpus": spec_cpus} if spec_cpus else {})}})
        for spec_cpus in cpus
    ]
    (run_dir / "records.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    manifest: dict = {"placement": placement, "cpu_sets": {} if cpu_sets else {"2": {"observer": "0-7"}}}
    if cpu_sets:
        entry: dict = {"measured": cpus[0] or ""}
        if observer is not None:
            entry["observer"] = observer
        manifest["cpu_sets"][str(width)] = entry
    (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


class ObservedRowTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)
        write_sysfs(self.root / "sysfs", [(0, 7), (8, 15)])
        self.sysfs = self.root / "sysfs"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def row(self, run_dir: pathlib.Path, width: int = 1) -> dict[str, str]:
        return observed_row_module.observed_row(run_dir, width, self.sysfs)

    def test_mask_is_the_one_the_process_reported(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["8", "8"], observer="0-7")
        self.assertEqual(
            self.row(run_dir),
            {
                "cpus": "8",
                "l3_domains": "1",
                "domain_class": "single-domain",
                "observer_declared": "0-7",
                "placement": "allocated",
                "verdict": "ok",
            },
        )

    def test_a_mask_spanning_both_domains_is_labelled_split(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["0-3,8-11"], observer="12-15", width=8)
        row = self.row(run_dir, width=8)
        self.assertEqual((row["cpus"], row["l3_domains"], row["domain_class"]), ("0-3,8-11", "2", "split-domain"))
        self.assertEqual(row["verdict"], "ok")

    def test_mask_overlapping_the_observer_is_a_verdict_not_a_label(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["3"], observer="0-7")
        self.assertEqual(self.row(run_dir)["verdict"], "observer-overlap")

    def test_an_explicitly_empty_observer_is_not_an_unknown_one(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["0-15"], observer="", width=16)
        row = self.row(run_dir, width=16)
        self.assertEqual((row["observer_declared"], row["verdict"]), ("none", "ok"))

    def test_no_declared_observer_leaves_the_row_unverified(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["8"], observer=None)
        row = self.row(run_dir)
        self.assertEqual((row["observer_declared"], row["verdict"]), ("unknown", "unverified"))

    def test_no_declared_cpu_sets_leaves_the_row_unverified(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["8"], observer="0-7", cpu_sets=False)
        row = self.row(run_dir)
        self.assertEqual((row["observer_declared"], row["verdict"]), ("unknown", "unverified"))

    def test_two_masks_in_one_row_are_inconsistent_not_a_union(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["0", "8"], observer="")
        row = self.row(run_dir)
        self.assertEqual(row["verdict"], "inconsistent")

    def test_a_record_without_a_mask_leaves_the_row_unverified(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["8", None], observer="0-7")
        self.assertEqual(self.row(run_dir)["verdict"], "unverified")

    def test_a_mask_outside_the_l3_topology_is_a_gap_not_a_domain_count(self) -> None:
        run_dir = self.root / "run"
        write_sysfs(self.root / "tiny", [(0, 1)])
        write_run(run_dir, ["8"], observer="0-1")
        row = observed_row_module.observed_row(run_dir, 1, self.root / "tiny")
        self.assertEqual(row["verdict"], "topology-gap")
        self.assertEqual((row["l3_domains"], row["domain_class"]), ("unknown", "unknown"))

    def test_a_failed_row_reports_unverified_instead_of_a_declared_mask(self) -> None:
        run_dir = self.root / "run"
        run_dir.mkdir()
        (run_dir / "manifest.json").write_text(json.dumps({"placement": "allocated", "cpu_sets": {}}))
        row = self.row(run_dir)
        self.assertEqual((row["cpus"], row["l3_domains"], row["verdict"]), ("unknown", "unknown", "unverified"))

    def test_the_cli_prints_one_tab_separated_line_of_six_fields(self) -> None:
        run_dir = self.root / "run"
        write_run(run_dir, ["8"], observer="0-7")
        out = subprocess.run(
            [sys.executable, str(HELPER), "--run-dir", str(run_dir), "--width", "1", "--sysfs-root", str(self.sysfs)],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        self.assertEqual(out, "8\t1\tsingle-domain\t0-7\tallocated\tok\n")


if __name__ == "__main__":
    unittest.main()

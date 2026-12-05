"""#189/#190: the suite's declared per-cell caps and omissions reach the harness as written."""
from pathlib import Path
import os
import tempfile
import unittest

import yaml

import record_run

ROOT = Path(__file__).resolve().parents[1]


def write(doc):
    handle = tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False)
    handle.write(yaml.safe_dump(doc))
    handle.close()
    return handle.name


class CellPolicy(unittest.TestCase):
    def test_declared_policy_is_exported_as_the_harness_reads_it(self):
        path = write({"s": {"caps": [{"family": "lu", "shape": "8192", "threads": "*", "seconds": 7200}],
                            "omitted": [{"family": "svd_thin", "shape": "8192", "threads": 128,
                                         "reason": "does not fit"}]}})
        self.assertEqual(record_run.cell_policy_env("s", path), ("lu|8192|*=7200", "svd_thin|8192|128=does not fit"))

    def test_a_suite_without_an_entry_has_no_policy(self):
        self.assertEqual(record_run.cell_policy_env("other", write({"s": {}})), ("", ""))

    def test_malformed_entries_stop_the_recorder(self):
        for entry in ({"caps": [{"family": "lu", "shape": "8192", "threads": "*", "seconds": "x"}]},
                      {"caps": [{"family": "lu", "shape": "8|1", "threads": "*", "seconds": 5}]},
                      {"omitted": [{"family": "lu", "shape": "8192", "threads": "*"}]},
                      {"omitted": [{"family": "lu", "shape": "8192", "threads": "*", "reason": "a;b"}]}):
            with self.assertRaises(SystemExit):
                record_run.cell_policy_env("s", write({"s": entry}))

    def test_ambient_values_are_dropped(self):
        os.environ["FBENCH_CELL_CAPS"] = "lu|1|*=1"
        os.environ["FBENCH_CELL_OMIT"] = "lu|1|*=x"
        with tempfile.TemporaryDirectory() as root:
            record_run.apply_cell_policy("s", root)
        self.assertNotIn("FBENCH_CELL_CAPS", os.environ)
        self.assertNotIn("FBENCH_CELL_OMIT", os.environ)

    def test_the_ohtaka_large_declaration_is_valid_and_omits_what_it_names(self):
        caps, omit = record_run.cell_policy_env("faer-kernels-ohtaka-large", ROOT / "benchmarks" / "cell_policy.yaml")
        self.assertIn("full_piv_lu|8192|*=", omit)
        self.assertIn("*|8192|*=7200", caps)


if __name__ == "__main__":
    unittest.main()

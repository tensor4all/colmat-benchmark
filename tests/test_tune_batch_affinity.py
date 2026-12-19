import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from tune_sweep import require_batch_cpus


class BatchAffinityTest(unittest.TestCase):
    def test_step_cannot_pin_to_cpu_outside_allocation(self):
        require_batch_cpus(set(range(16)), {0, 8})
        with self.assertRaisesRegex(SystemExit, "Cpus_allowed_list: 0-1; required: 0,8"):
            require_batch_cpus({0, 1}, {0, 8})

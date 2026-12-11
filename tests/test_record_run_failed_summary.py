"""#163: a recording that lost a timing cell ends non-zero and names the cell.

The recorder carries a failed cell instead of dying on it, but the run must not report success:
publication refuses it, and a probe (`--no-publish`) never reaches publication, so the shim reads
the manifest back. These tests use a fixed data tree; nothing is recorded or measured.
"""
import os
import pathlib
import sys
import tempfile
import time
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import record_run  # noqa: E402


class FailedCellSummaryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='recorded runs ')
        self.addCleanup(tmp.cleanup)
        self.data = pathlib.Path(tmp.name)

    def run_dir(self, name='20260101T000000Z', failed=True):
        run = self.data / 'zen2-cpu' / 'gemm' / name
        run.mkdir(parents=True)
        doc = {'suite_id': 'gemm', 'target_profile': 'zen2-cpu',
               'run_spec': {'aa': 1, 'populations': [{'regime': 'gemm-square'}],
                            'engines': ['colmat']},
               'threads': {'counts': [4]}}
        if failed:
            doc['failed_cells'] = [{'cell': 'run0-gemm-square-4t', 'regime': 'gemm-square',
                                    'threads': 4, 'repeat': 0, 'status': 137, 'kind': 'signal',
                                    'signal_name': 'KILL', 'archive': 'run0-gemm-square-4t.failed'}]
        (run / 'run.yaml').write_text(yaml.safe_dump(doc))
        return run

    def test_a_manifest_written_during_the_recording_is_found(self):
        started = time.time()
        run = self.run_dir()
        [found] = record_run.failed_cell_summary(self.data, started)
        self.assertEqual(found[0], run)
        self.assertEqual(found[1][0]['cell'], 'run0-gemm-square-4t')

    def test_a_clean_manifest_is_not_reported(self):
        started = time.time()
        self.run_dir(failed=False)
        self.assertEqual(record_run.failed_cell_summary(self.data, started), [])

    def test_a_manifest_from_an_earlier_run_is_not_this_runs(self):
        started = time.time()
        run = self.run_dir()
        old = time.time() - 3600
        os.utime(run / 'run.yaml', (old, old))
        self.assertEqual(record_run.failed_cell_summary(self.data, started), [])


if __name__ == '__main__':
    unittest.main()

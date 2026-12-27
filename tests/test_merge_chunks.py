"""Merging the chunks of a recording: what is copied, what is joined, what is refused (no measurement)."""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'scripts'))
import merge_chunks  # noqa: E402
import merged_runs  # noqa: E402

CPUS = {4: '0-3', 16: '0-15'}
HARNESS = {4: 'a' * 40, 16: 'b' * 40}
UNAVAILABLE = 'observer unavailable: no CPU lies outside the measured L3 domains'


def frequency(threads, cell, median, samples):
    stats = {'min': 2900000, 'median': median, 'mean': median}
    return {'interval_s': 0.2, 'source': 'sysfs', 'ok': True, 'min_freq_khz': 2850000, 'below_floor_cells': [],
            'rows': {str(threads): {
                'cpus': CPUS[threads], 'observer_cpus': '8-15' if threads == 4 else None,
                'observer_source': 'profile', 'unobserved': threads == 16, 'min_freq_khz': 2850000,
                'samples': [f'{cell}.freq.csv'], 'cells': 1, 'temp_max_c': 40.0, 'sample_count': samples,
                'cell_measurements': [{'cell': cell, 'freq_khz': stats, 'sample_count': samples}],
                'status': 'ok', 'problems': [], 'frequency_below_floor': False, 'below_floor_count': 0}}}


def chunk(root, name, threads, family, median=2970000.0, samples=10, **changes):
    """One chunk directory of `linalg-large` (colmat-kernels-large, OpenBLAS), one round, one family."""
    cell = f'run0-linalg-large-{threads}t'
    verify = f'verify-linalg-large-{threads}t'
    observer = ({'affinity': '8-15', 'free_cpus': '8-15', 'source': 's'} if threads == 4 else
                {'affinity': '0-15', 'free_cpus': '', 'source': 's', 'caveat': UNAVAILABLE})
    manifest = {
        'target_profile': 'evo2-zen5-16c-smt-off', 'suite_id': 'colmat-kernels-large', 'timestamp': name,
        'command': f'record {name}', 'vendor': {'name': 'openblas', 'procs': threads},
        'harness': {'commit': HARNESS[threads]}, 'binary': {'path': 'p', 'sha256': str(threads % 10) * 64},
        'verification_files': [f'{verify}.csv'], 'result_files': [f'{cell}.csv'],
        'threads': {'counts': [threads], 'cpu_sets': {str(threads): CPUS[threads]}, 'observer': observer,
                    'allocation': {'source': 's', 'ok': True, 'rows': {str(threads): {'recorded': CPUS[threads],
                                                                                     'cells': 2}}},
                    'frequency': frequency(threads, cell, median, samples)},
        'guards': {'attempts': 3, 'logs': [f'{cell}.guard']},
        'run_spec': {'populations': [{'regime': 'linalg-large', 'families': [family], 'n': ['1024', '1536'],
                                      'batch': [1]}], 'dtypes': ['f64', 'c64'], 'covers_declared_suite': False},
        **changes}
    out = pathlib.Path(root) / name
    out.mkdir()
    (out / 'run.yaml').write_text(yaml.safe_dump(manifest, sort_keys=False))
    files = {f'{cell}.csv': f'family,total_ms\n{family},1.0\n', f'{verify}.csv': f'family,status\n{family},ok\n',
             f'{cell}.csv.affinity': CPUS[threads], f'{verify}.csv.affinity': CPUS[threads],
             f'{cell}.guard': f'guard {name}\n', f'{cell}.freq.csv': f'freq {name}\n',
             **{f: name for f in merge_chunks.BUILD_FILES}}
    for file, text in files.items():
        (out / file).write_text(text)
    return out


class MergeChunksTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = pathlib.Path(self.tmp.name)

    def chunks(self, **last):
        return [chunk(self.dir, '1-t4-a', 4, 'lu', 2960000.0, 10),
                chunk(self.dir, '2-t4-b', 4, 'cholesky', 2980000.0, 30),
                chunk(self.dir, '3-t16-a', 16, 'lu'),
                chunk(self.dir, '4-t16-b', 16, 'cholesky', **last)]

    def test_each_budget_keeps_the_identity_its_chunks_recorded(self):
        files = merge_chunks.build(self.chunks(), True)
        record = json.loads(files['merge.json'])
        self.assertEqual([c['run'] for c in record['chunks']], ['1-t4-a', '2-t4-b', '3-t16-a', '4-t16-b'])
        self.assertTrue(record['re_record'])
        self.assertEqual(record['budgets'], {
            '4': {'harness_commit': 'a' * 40, 'binary_sha256': '4' * 64, 'observer': {'affinity': '8-15'}},
            '16': {'harness_commit': 'b' * 40, 'binary_sha256': '6' * 64,
                   'observer': {'affinity': '0-15', 'caveat': 'no CPU lies outside the measured L3 domains'}}})
        observer = yaml.safe_load(files['run.yaml'])['threads']['observer']
        self.assertEqual(observer['affinity'], '8-15 at 4T; 0-15 at 16T')
        self.assertEqual(observer['caveat'], 'at 16T only: no CPU lies outside the measured L3 domains')

    def test_a_cell_split_over_two_chunks_is_joined_and_its_sidecars_kept_apart(self):
        files = merge_chunks.build(self.chunks(), True)
        self.assertEqual(files['run0-linalg-large-4t.csv'], b'family,total_ms\nlu,1.0\ncholesky,1.0\n')
        self.assertEqual(files['verify-linalg-large-4t.csv'], b'family,status\r\nlu,ok\r\ncholesky,ok\r\n')
        self.assertEqual(files['run0-linalg-large-4t.guard'], b'guard 1-t4-a\nguard 2-t4-b\n')
        self.assertEqual(files['run0-linalg-large-4t.chunk2.freq.csv'], b'freq 2-t4-b\n')
        manifest = yaml.safe_load(files['run.yaml'])
        self.assertEqual(manifest['result_files'], ['run0-linalg-large-4t.csv', 'run0-linalg-large-16t.csv'])
        self.assertEqual(manifest['threads']['counts'], [4, 16])
        self.assertEqual(manifest['threads']['allocation']['rows']['4']['cells'], 4)
        self.assertEqual(manifest['run_spec']['populations'][0]['families'], ['lu', 'cholesky'])
        row = manifest['threads']['frequency']['rows']['4']
        self.assertEqual(row['samples'], ['run0-linalg-large-4t.chunk1.freq.csv',
                                          'run0-linalg-large-4t.chunk2.freq.csv'])
        self.assertEqual((row['sample_count'], row['cells']), (40, 2))
        self.assertEqual(row['freq_khz'], {'min': 2900000, 'median': 2980000.0, 'mean': 2975000.0})

    def test_two_harnesses_inside_one_budget_are_refused(self):
        with self.assertRaises(SystemExit) as raised:
            merge_chunks.build(self.chunks(harness={'commit': 'c' * 40}), True)
        self.assertIn('the 16T chunks 3-t16-a, 4-t16-b differ in harness', str(raised.exception))

    def test_chunks_of_two_toolkits_are_refused(self):
        with self.assertRaises(SystemExit) as raised:
            merge_chunks.build(self.chunks(toolkit={'commit': 'd' * 40}), True)
        self.assertIn('toolkit differs', str(raised.exception))

    def test_check_names_an_edited_file(self):
        self.chunks()
        out = self.dir / 'merged'
        with mock.patch.object(merge_chunks, 'report', return_value=b'report\n'), \
                contextlib.redirect_stdout(io.StringIO()):
            merge_chunks.main(['--re-record', str(out), *(str(p) for p in sorted(self.dir.glob('?-t*')))])
            self.assertEqual(merge_chunks.check(out), [])
            (out / 'run0-linalg-large-4t.csv').write_text('family,total_ms\nlu,0.5\n')
            self.assertEqual(merge_chunks.check(out),
                             ['merged/run0-linalg-large-4t.csv: differs from the merged chunks'])

    def test_the_report_states_harness_binary_observer_and_guards_per_budget(self):
        out = self.dir / 'merged'
        out.mkdir()
        (out / 'merge.json').write_bytes(merge_chunks.build(self.chunks(), True)['merge.json'])
        toolkit = '\n'.join([
            '- harness commit: `' + 'b' * 40 + '`', '- measured binary SHA-256: `' + '6' * 64 + '`',
            '- observer: **unavailable** (x): the recorder ran on the measured cores',
            '- guards: idle window 3 s; sampled on the measured cores the recorder shares, so', '| 1.0 |'])
        with mock.patch.object(merged_runs, '_toolkit_render', return_value=toolkit):
            text = merged_runs.render({}, {}, [], out)
            self.assertEqual(merged_runs.render({}, {}, [], self.dir), toolkit)   # not a merged run
        lines = text.split('\n')
        self.assertEqual(lines[0], f"- harness commit, per thread budget: 4T `{'a' * 40}`; 16T `{'b' * 40}`")
        self.assertEqual(lines[1], f"- measured binary SHA-256, per thread budget: 4T `{'4' * 64}`; 16T `{'6' * 64}`")
        self.assertIn('at 4T on CPUs `8-15`, off the measured cores; at 16T **unavailable**', lines[2])
        self.assertIn('idle window 3 s; at 16T only, sampled on the measured cores', lines[3])
        self.assertEqual(lines[4], '| 1.0 |')


if __name__ == '__main__':
    unittest.main()

"""Real CLI/validator/pairing checks on synthetic v2 data and a temporary Git repo.

The committed manifest is a schema template only. All rows, suite, identities and
measured trees are replaced in a temporary campaign; no real timings/builds run.
"""
import copy
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / 'data/results/zen5-cpu/faer-kernels/20261018T070736Z-upstream-lu-baseline/run.yaml'
FIELDS = ['regime', 'family', 'dtype', 'order', 'm', 'n', 'k', 'batch', 'row', 'threads', 'note', 'status', 'samples_ms', 'total_ms', 'per_item_us', 'rayon_threads', 'vendor_threads']


class CandidateCliTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for directory in ('benchmarks', 'pins'):
            shutil.copytree(ROOT / directory, self.root / directory)
        (self.root / 'scripts').mkdir()
        self.script = self.root / 'scripts/candidate_compare.py'
        shutil.copyfile(ROOT / 'scripts/candidate_compare.py', self.script)
        self.checkout = self.root / 'extern/fixture'
        self.checkout.mkdir(parents=True)
        for file in ('faer/src/lib.rs', 'faer/Cargo.toml', 'faer-traits/src/lib.rs',
                     'faer-traits/Cargo.toml', 'Cargo.lock'):
            path = self.checkout / file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('synthetic fixture, never compiled\n')
        self.git('init', '-q')
        self.git('add', '.')
        self.git('-c', 'user.name=fixture', '-c', 'user.email=fixture@example.invalid',
                 '-c', 'commit.gpgsign=false', 'commit', '-qm', 'fixture')
        commit = self.git('rev-parse', 'HEAD').strip()
        suite_file = self.root / 'benchmarks/suites/colmat-kernels.yaml'
        suite = yaml.safe_load(suite_file.read_text())
        suite['family_groups']['factor'] = ['lu']
        suite['runs'] = [{'threads': [1], 'cpu_sets': ['0'], 'dtypes': ['f64', 'c64'],
                          'order': ['c'], 'engines': ['colmat', 'faer'],
                          'populations': [
                              {'regime': 'gemm-small', 'groups': ['gemm'],
                               'n': ['32x32x32'], 'batch': [1]},
                              {'regime': 'linalg-small', 'groups': ['factor'],
                               'n': ['32'], 'batch': [1]}]}]
        suite_file.write_text(yaml.safe_dump(suite))
        self.manifest = yaml.safe_load(TEMPLATE.read_text())
        # The template was recorded before #113; the synthetic runs use the current names.
        self.manifest.update(suite_id='colmat-kernels', suite_file='benchmarks/suites/colmat-kernels.yaml')
        # zen5-cpu is retired and no suite lists it (docs/zen5-cpu-retired.md); the template's
        # profile is replaced by one the suite lists, since only its shape is used.
        self.manifest['target_profile'] = 'evo2-zen5-16c'
        self.manifest['suite_sha256'] = hashlib.sha256(suite_file.read_bytes()).hexdigest()
        for identity in ('library', 'upstream', 'harness', 'toolkit'):
            self.manifest[identity].update(commit=commit, dirty=False)
            if identity in ('library', 'upstream'):
                self.manifest[identity]['measured_path'] = str(self.checkout)
        self.manifest.pop('vendor', None)
        self.manifest['binary'] = {'path': '/synthetic/not-executed', 'sha256': '0' * 64}
        self.manifest['threads'].update(counts=[1], cpu_sets={'1': '0'})
        self.manifest['run_spec'] = {
            'aa': 2, 'dtypes': ['f64', 'c64'], 'order': ['c'],
            'engines': ['colmat', 'faer'], 'covers_declared_suite': True,
            'populations': [{'regime': 'gemm-small', 'families': ['gemm'],
                             'n': ['32x32x32'], 'batch': [1]},
                            {'regime': 'linalg-small', 'families': ['lu'],
                             'n': ['32'], 'batch': [1]}]}
        self.manifest['result_files'] = [f'run{repeat}-{regime}-1t.csv' for repeat in (0, 1)
                                         for regime in ('gemm-small', 'linalg-small')]
        self.manifest['verification_files'] = ['verify-gemm-small-1t.csv', 'verify-linalg-small-1t.csv']
        self.baseline = self.make_run('baseline')
        self.candidate = self.make_run('candidate')

    def git(self, *args):
        return subprocess.run(['git', '-C', str(self.checkout), *args], check=True,
                              capture_output=True, text=True).stdout

    def make_run(self, name, dtypes=('f64', 'c64'), skip_lu=False, fork_ms=10, owning_ms=None):
        directory = self.root / name
        directory.mkdir()
        manifest = copy.deepcopy(self.manifest)
        manifest['run_spec']['dtypes'] = list(dtypes)
        manifest['run_spec']['covers_declared_suite'] = len(dtypes) == 2
        (directory / 'run.yaml').write_text(yaml.safe_dump(manifest))
        for repeat in (None, 0, 1):
            engines = manifest['run_spec']['engines']
            if repeat == 1:
                engines = engines[1:] + engines[:1]
            rows = []
            for engine in engines:
                for dtype in dtypes:
                    for family, regime, k in (('gemm', 'gemm-small', '32'), ('lu', 'linalg-small', '')):
                        skipped = skip_lu and engine == 'faer' and family == 'lu'
                        timed = repeat is not None and not skipped
                        value = fork_ms if engine == 'colmat' else 20
                        rows.append(dict(zip(FIELDS, [regime, family, dtype, 'c', '32', '32', k,
                            '1', engine, '1', 'unsupported' if skipped else '',
                            'skipped' if skipped else 'ok', json.dumps([value] * 5) if timed else '',
                            str(value) if timed else '', str(value * 1000) if timed else '', '1', '1'])))
                        if owning_ms:
                            owning = owning_ms[engine]
                            rows.append({**rows[-1], 'note': 'api-inclusive', **({
                                'samples_ms': json.dumps([owning] * 5), 'total_ms': str(owning),
                                'per_item_us': str(owning * 1000)} if timed else {})})
            for regime in ('gemm-small', 'linalg-small'):
                prefix = 'verify' if repeat is None else f'run{repeat}'
                with (directory / f'{prefix}-{regime}-1t.csv').open('w', newline='') as stream:
                    writer = csv.DictWriter(stream, FIELDS, lineterminator='\n')
                    writer.writeheader()
                    writer.writerows(row for row in rows if row['regime'] == regime)
        return directory

    def cli(self, baseline=None, candidate=None, *extra):
        proc = subprocess.run([sys.executable, str(self.script), '--baseline', str(baseline or self.baseline),
                               '--candidate', str(candidate or self.candidate), '--checkout', str(self.checkout),
                               *extra], capture_output=True, text=True, check=False,
                              env={**os.environ, 'PYTHONHASHSEED': '0'}, timeout=30)
        self.assertNotIn('Traceback', proc.stderr, proc.stderr)
        return proc

    def test_valid_full_subset_and_descriptive_slower_fork(self):
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('4 cells compared', result.stdout)
        result = self.cli(None, None, '--cells', 'f64')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('2 cells compared', result.stdout)
        slower = self.make_run('slower', fork_ms=30)
        result = self.cli(None, slower)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('slower 4', result.stdout)

    def test_individually_valid_smaller_run_needs_explicit_subset(self):
        subset = self.make_run('subset', dtypes=('f64',))
        result = self.cli(None, subset)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('same selected cells', result.stdout)
        result = self.cli(None, subset, '--cells', 'f64')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('2 cells compared', result.stdout)

    def test_skipped_control_selector_and_genuine_missing_tokens(self):
        baseline = self.make_run('skip-base', skip_lu=True)
        candidate = self.make_run('skip-cand', skip_lu=True)
        result = self.cli(baseline, candidate, '--cells', 'lu,gemm')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('control over 2 cells', result.stdout)
        self.assertIn('4 cells compared', result.stdout)
        for selection in ('__missing__', 'gemm,__missing__', '', 'gemm,'):
            with self.subTest(selection=selection):
                self.assertEqual(self.cli(baseline, candidate, '--cells', selection).returncode, 1)

    def control_verdict(self, *rows):
        """`control_verdict` over (note, ratio) rows."""
        sys.path.insert(0, str(ROOT / 'scripts'))
        self.addCleanup(sys.path.remove, str(ROOT / 'scripts'))
        import candidate_compare
        controls = [{'cell': (4, 'qr', 'f64', 'f', '4096x256', note), 'ratio': ratio}
                    for note, ratio in rows]
        return candidate_compare.control_verdict(controls)

    def test_an_owning_control_row_does_not_decide_the_machine_state(self):
        # evo2 job 2911: the owning row moved, the primary row of the same process did not.
        ok, deciding = self.control_verdict(('api-inclusive', 0.8389), ('', 1.0059))
        self.assertTrue(ok)
        self.assertEqual([row['cell'][-1] for row in deciding], [''])

    def test_a_moved_primary_control_row_still_refuses(self):
        # evo2 job 2916; and an owning row that agrees cannot excuse a primary row that moved.
        self.assertFalse(self.control_verdict(('', 1.2868), ('api-inclusive', 1.0018))[0])
        self.assertFalse(self.control_verdict(('', 1.021), ('api-inclusive', 0.99))[0])

    def test_a_selection_with_only_owning_control_rows_is_refused(self):
        for ratio in (0.8389, 1.0):
            with self.subTest(ratio=ratio), self.assertRaisesRegex(ValueError, 'no primary control row'):
                self.control_verdict(('api-inclusive', ratio))
        # Through the CLI, on runs whose owning rows reproduce the baseline exactly.
        baseline = self.make_run('owning-base', owning_ms={'colmat': 12, 'faer': 24})
        candidate = self.make_run('owning-cand', owning_ms={'colmat': 12, 'faer': 24})
        report = self.root / 'report.json'
        result = self.cli(baseline, candidate, '--cells', 'api-inclusive', '--json', str(report))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('refused: the selection has no primary control row', result.stdout)
        self.assertNotIn('cells compared', result.stdout)
        self.assertFalse(report.exists())

    def test_owning_rows_are_compared_with_their_own_baseline_rows(self):
        # The owning control moved by 25% and does not decide; the owning colmat rows still pair
        # with the baseline's owning rows (12 -> 6), the primary ones with the primary (10 -> 10).
        baseline = self.make_run('owning-base', owning_ms={'colmat': 12, 'faer': 24})
        candidate = self.make_run('owning-cand', owning_ms={'colmat': 6, 'faer': 30})
        report = self.root / 'report.json'
        result = self.cli(baseline, candidate, '--json', str(report))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('control over 4 cells: median ratio 1.000000', result.stdout)
        self.assertIn('not deciding (api-inclusive), outside its range', result.stdout)
        recorded = json.loads(report.read_text())
        self.assertEqual({(row['cell'][-1], row['decides']) for row in recorded['controls']},
                         {('', True), ('api-inclusive', False)})
        ratios = {(row['cell'][1], row['cell'][2], row['cell'][-1]):
                  round(row['rotation_averaged_ratio'], 9) for row in recorded['fork']}
        self.assertEqual(ratios, {(family, dtype, note): ratio
                                  for family in ('gemm', 'lu') for dtype in ('f64', 'c64')
                                  for note, ratio in (('', 1.0), ('api-inclusive', 0.5))})

    def test_invalid_whole_run_is_not_excused_by_subset(self):
        (self.candidate / 'run1-linalg-small-1t.csv').unlink()
        for baseline, candidate in ((self.baseline, self.candidate), (self.candidate, self.baseline)):
            result = self.cli(baseline, candidate, '--cells', 'f64')
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn('not valid evidence', result.stdout)

    def test_two_run_report_uses_the_toolkit_classification(self):
        # Two candidate runs whose 3% agreeing ratio reproduces the control are a finding, not
        # "inside the recorded spread"; both runs keep the baseline as the reference.
        first = self.make_run('candidate-run-1', fork_ms=10.3)
        second = self.make_run('candidate-run-2', fork_ms=10.3)
        result = subprocess.run(
            [sys.executable, str(self.script), '--baseline', str(self.baseline),
             '--baseline', str(self.baseline), '--candidate', str(first), '--candidate', str(second),
             '--checkout', str(self.checkout)], capture_output=True, text=True, check=False,
            env={**os.environ, 'PYTHONHASHSEED': '0'}, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('over 2 runs', result.stdout)
        self.assertIn('slower in both runs', result.stdout)
        self.assertIn('1.030 and 1.030', result.stdout)

    def test_two_run_report_refuses_the_same_candidate_directory_twice(self):
        first = self.make_run('candidate-same', fork_ms=10.3)
        result = subprocess.run(
            [sys.executable, str(self.script), '--baseline', str(self.baseline),
             '--baseline', str(self.baseline), '--candidate', str(first), '--candidate', str(first),
             '--checkout', str(self.checkout)], capture_output=True, text=True, check=False,
            env={**os.environ, 'PYTHONHASHSEED': '0'}, timeout=30)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('same candidate run directory', result.stdout)
        self.assertNotIn('over 2 runs', result.stdout)

    def test_two_run_fixed_inputs_match_the_helper_boundaries(self):
        sys.path.insert(0, str(ROOT / 'scripts'))
        self.addCleanup(sys.path.remove, str(ROOT / 'scripts'))
        import candidate_compare

        def line(ratios, control):
            return candidate_compare.candidate.two_run_line('cell', ratios, control, control='faer')

        self.assertIn('slower in both runs', line([1.04, 1.04], 1.01))
        self.assertIn('faster in both runs', line([0.96, 0.96], 1.01))
        self.assertIn('slower in both runs', line([1.05, 1.05], 1.01))
        self.assertIn('faster in both runs', line([0.95, 0.95], 1.01))
        self.assertIn('inside the recorded spread (beyond 5 %)', line([1.05, 0.95], 1.01))
        self.assertIn('slower in both runs', line([1.04, 1.04], 1.05))
        self.assertIn('faster in both runs', line([0.96, 0.96], 0.95))
        self.assertIn('slower in both runs', line([1.03, 1.06], 1.01))
        self.assertIn('faster in both runs', line([0.97, 0.94], 1.01))
        self.assertIn('inside the recorded spread (beyond 5 %)', line([1.03, 1.06], 1.20))
        self.assertIn('inside the recorded spread (beyond 5 %)', line([0.97, 0.94], 0.80))
        self.assertIn('inside the recorded spread (beyond 5 %)', line([1.10, 0.90], 1.01))
        self.assertIn('inside the recorded spread (beyond 5 %)', line([1.0, 1.0], 1.01))
        self.assertIn('inside the recorded spread (beyond 5 %)', line([1.0, 1.04], 1.01))

    def test_csv_parser_errors_refuse(self):
        (self.candidate / 'run0-gemm-small-1t.csv').write_text('x' * (csv.field_size_limit() + 1))
        result = self.cli()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('refused:', result.stdout)

    def test_yaml_manifest_and_output_io_errors_refuse(self):
        result = self.cli(None, None, '--json', str(self.root / 'absent/report.json'))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        path = self.candidate / 'run.yaml'
        for malformed in ('[invalid', ''):
            path.write_text(malformed)
            result = self.cli()
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn('refused:', result.stdout)
        path.unlink()
        result = self.cli()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)


if __name__ == '__main__':
    unittest.main()

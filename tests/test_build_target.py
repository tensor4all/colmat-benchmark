"""A build names its compiler target, or it is refused (#153).

One `-C target-cpu` is one kernel: the same `mul_add` becomes `zmm` code with six accumulators under
`znver5` and YMM code with 129 stack accesses at the toolchain's baseline. Nothing used to record
which one a page was built with, so two pages behind one library could be two kernels. The rule
(`scripts/build_target.py`) is: the profile's `targets:` declaration in `benchmarks/profiles.yaml`,
or the flag, and `default` is a declaration like any other -- never a silent fall-back. The build
script refuses it after the fact; the recorder refuses it before the allocation, and exports the
target for the build, which is what puts it in the run's `build.toolchain` and `build-info.json`.
"""
import io
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_target  # noqa: E402
import gen_index  # noqa: E402
import record_run  # noqa: E402
from campaign_toolkit import hostinfo  # noqa: E402

BUILD_SCRIPT = ROOT / 'scripts/build_for_faer_rev.sh'


def declared_profiles():
    """`{name: entry}` of the profiles `benchmarks/profiles.yaml` declares inline."""
    doc = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())
    return {entry['name']: entry for entry in doc['profiles'] if not isinstance(entry, str)}


def listed_profiles():
    """Every profile a suite lists, required or optional: a build can be recorded under any."""
    names = set()
    for path in sorted((ROOT / 'benchmarks/suites').glob('*.yaml')):
        suite = yaml.safe_load(path.read_text())
        names.update(suite.get('required_profiles') or [])
        names.update(suite.get('optional_profiles') or [])
    return names


def profiles_file(tmp, targets):
    """A `profiles.yaml` that declares only `targets`."""
    path = pathlib.Path(tmp) / 'benchmarks/profiles.yaml'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({'targets': targets}))
    return path


class BuildTargetRuleTest(unittest.TestCase):
    def test_a_build_that_names_no_target_is_refused_naming_the_flag(self):
        with self.assertRaises(build_target.Refusal) as caught:
            build_target.resolve(None)
        message = str(caught.exception)
        self.assertIn('does not name its compiler target', message)
        self.assertIn('--target-cpu', message)
        self.assertIn('benchmarks/profiles.yaml', message)

    def test_the_profile_declaration_is_the_target_a_build_uses(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'znver5',
                                                 'target_features': '+avx512f'}})
            resolved = build_target.resolve('probe', path=path)
        self.assertEqual((resolved['target_cpu'], resolved['target_features']),
                         ('znver5', '+avx512f'))
        self.assertEqual(resolved['source'], 'profile:probe')
        self.assertEqual(resolved['flags'], ['-C target-cpu=znver5', '-C target-feature=+avx512f'])

    def test_default_is_a_declaration_and_adds_no_flag(self):
        # `default` says "the toolchain's own baseline" on purpose; it is recorded, not guessed.
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default',
                                                 'target_features': 'default'}})
            resolved = build_target.resolve('probe', path=path, rustflags='-C link-arg=-Wl,-z,now')
        self.assertEqual(resolved['target_cpu'], 'default')
        self.assertEqual(resolved['flags'], [])
        self.assertEqual(resolved['rustflags'], '-C link-arg=-Wl,-z,now')

    def test_a_profile_that_declares_nothing_is_refused_naming_the_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {})
            with self.assertRaises(build_target.Refusal) as caught:
                build_target.resolve('probe', path=path)
        self.assertIn("profile 'probe' declares no `targets.probe.target_cpu`",
                      str(caught.exception))

    def test_a_flag_overrides_the_declaration(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            resolved = build_target.resolve('probe', target_cpu='znver5', path=path)
        self.assertEqual(resolved['target_cpu'], 'znver5')
        self.assertEqual(resolved['source'], 'flag')

    def test_an_inherited_rustflags_naming_another_target_is_refused_not_appended(self):
        # Two targets in one command line is a binary nobody can state: cargo takes the last, and
        # the record would name the first.
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            with self.assertRaises(build_target.Refusal) as caught:
                build_target.resolve('probe', path=path, rustflags='-C target-cpu=znver5')
        self.assertIn('RUSTFLAGS asks for `-C target-cpu=znver5`', str(caught.exception))
        self.assertIn("profile 'probe' names `default`", str(caught.exception))

    def test_the_encoded_rustflags_are_read_the_same_way(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'znver5'}})
            agreed = build_target.resolve(
                'probe', path=path, encoded_rustflags='-C\x1flink-arg=-Wl,-z,now\x1f-C\x1ftarget-cpu=znver5')
            self.assertEqual(agreed['encoded_rustflags'],
                             '-C\x1flink-arg=-Wl,-z,now\x1f-C\x1ftarget-cpu=znver5')
            with self.assertRaises(build_target.Refusal):
                build_target.resolve('probe', path=path,
                                     encoded_rustflags='-C\x1ftarget-cpu=default')

    def test_the_declaration_names_the_two_values_the_profile_schema_does_not_carry(self):
        doc = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())
        for name, entry in sorted(doc['targets'].items()):
            with self.subTest(profile=name):
                self.assertEqual(set(entry) - {'target_cpu', 'target_features', 'notes'}, set())
                self.assertIn(entry['target_cpu'], ('default', 'znver2', 'znver5', 'cascadelake'))

    def test_every_profile_a_suite_lists_declares_a_target(self):
        # Otherwise the refusal only appears at record time, after the allocation.
        targets = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())['targets']
        for name in sorted(listed_profiles()):
            with self.subTest(profile=name):
                self.assertIn(name, targets, f'{name} is listed by a suite but declares no target')
                self.assertTrue(targets[name]['target_cpu'])

    def test_a_declaration_with_an_unknown_key_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default', 'target_cp': 'x'}})
            with self.assertRaises(build_target.Refusal) as caught:
                build_target.declared('probe', path)
        self.assertIn('unknown key', str(caught.exception))

    def test_the_command_line_prints_the_assignments_the_build_record_carries(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            out = subprocess.run([sys.executable, str(ROOT / 'scripts/build_target.py'),
                                  '--target-profile', 'probe', '--target-cpu', 'znver5',
                                  '--target-features', '+avx512f', '--profiles-file', str(path)],
                                 capture_output=True, text=True, check=True).stdout
        self.assertIn('BUILD_TARGET_CPU=znver5', out)
        self.assertIn('BUILD_TARGET_FEATURES=+avx512f', out)
        self.assertIn('BUILD_TARGET_SOURCE=flag', out)
        self.assertIn('RUSTFLAGS=', out)

    def test_the_build_script_refuses_a_target_it_was_not_given(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_file = pathlib.Path(tmp) / 'pin.env'
            # The script calls `python3` for its rule; keep the interpreter that runs this test.
            env = {**os.environ, 'FBENCH_PROFILE': '', 'RUSTFLAGS': '',
                   'PATH': f"{pathlib.Path(sys.executable).parent}:{os.environ['PATH']}"}
            env.pop('CARGO_ENCODED_RUSTFLAGS', None)
            done = subprocess.run(
                ['bash', str(BUILD_SCRIPT), '--checkout', f'{tmp}/fork',
                 '--upstream', f'{tmp}/upstream', '--vendor', 'none', '--out', str(out_file)],
                capture_output=True, text=True, env=env)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn('--target-cpu', done.stderr)
            self.assertIn('colmat-benchmark#153', done.stderr)
            self.assertFalse(out_file.exists(), 'a refused build wrote a build record')


class RecorderExportsTheTargetTest(unittest.TestCase):
    """The recorder's half: what the build inherits is what the run's build record carries."""

    def test_the_declared_target_reaches_the_run_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles_file(tmp, {'probe': {'target_cpu': 'znver5', 'target_features': '+avx512f'}})
            with mock.patch.dict(os.environ, {'RUSTFLAGS': '', 'CARGO_ENCODED_RUSTFLAGS': ''}):
                with redirect_stderr(io.StringIO()):
                    record_run.apply_target({'name': 'probe'}, tmp, environ=os.environ)
                # hostinfo.toolchain() is what campaign_toolkit.record_run writes as
                # `build.toolchain`, from the environment the build inherits.
                toolchain = hostinfo.toolchain()
        self.assertEqual(toolchain['target_cpu'], 'znver5')
        self.assertIn('target-feature=+avx512f', toolchain['rustflags'])

    def test_a_default_target_exports_no_flag_and_records_no_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            with mock.patch.dict(os.environ, {'RUSTFLAGS': '', 'CARGO_ENCODED_RUSTFLAGS': ''}):
                with redirect_stderr(io.StringIO()):
                    record_run.apply_target({'name': 'probe'}, tmp, environ=os.environ)
                self.assertEqual(hostinfo.toolchain()['target_cpu'], None)

    def test_the_recorder_refuses_a_profile_with_no_declared_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles_file(tmp, {})
            with self.assertRaises(SystemExit) as caught, redirect_stderr(io.StringIO()):
                record_run.apply_target({'name': 'missing'}, tmp, environ={})
        self.assertIn('--target-cpu', str(caught.exception.code))
        self.assertIn('Nothing was written', str(caught.exception.code))

    def test_the_recorder_refuses_a_contradicting_ambient_target_before_the_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            environ = {'RUSTFLAGS': '-C target-cpu=znver5'}
            with self.assertRaises(SystemExit) as caught, redirect_stderr(io.StringIO()):
                record_run.apply_target({'name': 'probe'}, tmp, environ=environ)
            self.assertEqual(environ['RUSTFLAGS'], '-C target-cpu=znver5')
        self.assertIn('RUSTFLAGS asks for', str(caught.exception.code))


class IndexShowsATargetChangeTest(unittest.TestCase):
    """A cell whose pages disagree about the target says so, row by row (#153)."""

    def page(self, tmp, name, cpu=None, features=None):
        run_dir = pathlib.Path(tmp) / name
        run_dir.mkdir()
        if cpu is not None:
            (run_dir / 'build-info.json').write_text(json.dumps(
                {'pin': {'BUILD_TARGET_CPU': cpu, 'BUILD_TARGET_FEATURES': features}}))
        return {'suite': 's', 'profile': 'p', 'vendor': 'mkl', 'run_dir': run_dir,
                'status': 'current', 'commit': '81560db94498', 'upstream': '0539947ffb75',
                'version': '0.34.0', 'date': '2026-12-07', 'coverage': 'full', 'page': f'r/{name}.md'}

    def test_a_cell_with_one_target_carries_no_mark(self):
        with tempfile.TemporaryDirectory() as tmp:
            pages = [self.page(tmp, 'a', 'default'), self.page(tmp, 'b', 'default')]
            gen_index.annotate(pages)
        self.assertEqual([p['target_note'] for p in pages], ['', ''])

    def test_a_cell_with_two_targets_marks_every_row_with_its_own(self):
        with tempfile.TemporaryDirectory() as tmp:
            pages = [self.page(tmp, 'a', 'default'), self.page(tmp, 'b', 'znver5')]
            gen_index.annotate(pages)
            rows = [gen_index._row(p, True) for p in pages]
        self.assertIn('**target: `default`**', rows[0])
        self.assertIn('**target: `znver5`**', rows[1])
        self.assertIn('current; **target: `default`**', rows[0])

    def test_a_page_recorded_before_the_target_record_says_unrecorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            pages = [self.page(tmp, 'a', 'znver5'), self.page(tmp, 'b')]
            gen_index.annotate(pages)
        self.assertIn('**target: unrecorded**', pages[1]['target_note'])

    def test_the_cells_are_separate_so_two_profiles_are_not_a_target_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            pages = [self.page(tmp, 'a', 'default'), self.page(tmp, 'b', 'znver5')]
            pages[1]['profile'] = 'other'
            gen_index.annotate(pages)
        self.assertEqual([p['target_note'] for p in pages], ['', ''])

    def test_the_run_record_is_where_the_target_is_read_from(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / 'build-info.json').write_text(json.dumps(
                {'pin': {'BUILD_TARGET_CPU': 'default', 'BUILD_TARGET_FEATURES': 'default'}}))
            self.assertEqual(gen_index.read_target(run_dir), ('default', 'default'))
            (run_dir / 'build-info.json').unlink()
        self.assertEqual(gen_index.read_target(run_dir), (None, None))


if __name__ == '__main__':
    unittest.main()

import os
from pathlib import Path
import shlex
import site
import subprocess
import sys
import tempfile
import unittest

import probe_grid

ROOT = Path(__file__).resolve().parents[1]


class SubmitTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        userbase = os.environ.get('PYTHONUSERBASE') or site.getuserbase()
        self.env = dict(os.environ, HOME=tmp.name, EVO2_CHECKOUT=str(ROOT),
                        THREADTEAM_CHECKOUT=tmp.name, EVO2_PYTHON=sys.executable,
                        EVO2_FORK_CHECKOUT=str(self.tmp / 'missing-colmat'),
                        EVO2_UPSTREAM_CHECKOUT=str(self.tmp / 'missing-faer'),
                        PATH=f'{tmp.name}:{os.environ["PATH"]}')
        if userbase:
            # Isolating HOME must not hide user-site packages (e.g. pip installs in CI).
            self.env['PYTHONUSERBASE'] = userbase
        sbatch = self.tmp / 'sbatch'
        sbatch.write_text('#!/bin/sh\ntouch "$HOME/sbatch-called"\nexit 99\n')
        sbatch.chmod(0o755)
        self.git('init', '-q')
        for msg in ('before', 'after'):
            self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.org',
                     'commit', '-q', '--allow-empty', '-m', msg)

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.tmp), *args], text=True).strip()

    def plan(self, *args):
        result = subprocess.run(['bash', 'scripts/evo2/p269/submit.sh', '--dry-run', *args],
                                cwd=ROOT, env=self.env, capture_output=True, text=True)
        self.assertFalse((self.tmp / 'sbatch-called').exists())
        return result

    def test_per_cell_and_paired_shas(self):
        result = self.plan('--job', 't1', '--job', 't1c', '--pair', 'HEAD~1', 'HEAD')
        self.assertEqual(result.returncode, 0, result.stderr)
        before_sha = self.git('rev-parse', 'HEAD~1')
        after_sha = self.git('rev-parse', 'HEAD')
        commands = [shlex.split(line) for line in result.stdout.splitlines()
                    if line.lstrip().startswith('sbatch ')]
        expected = []
        for job, filename in [('t1', 'T1-team-sync'), ('t1c', 'T1c-team-contention')]:
            grid = probe_grid.load_probe_grid(ROOT / 'benchmarks/probes' / f'{filename}.yaml')
            expected.extend((job, str(cell['width_requested']))
                            for cell in probe_grid.expand_probe_cells(grid))
        self.assertEqual(len(commands), len(expected))
        for command, (job, width) in zip(commands, expected):
            cell_name = f'p269-{job}-w{width}'
            self.assertIn('--exclusive', command)
            self.assertEqual(command[command.index('-J') + 1], cell_name)
            self.assertEqual(command[command.index('--width') + 1], width)
            if job == 't1c':
                self.assertIn(f'revisions: {before_sha} {after_sha} cell={cell_name}', result.stdout)
                i = command.index('--pair')
                self.assertEqual(command[i + 1:i + 3], [before_sha, after_sha])
            else:
                self.assertRegex(result.stdout, rf'revision: [0-9a-f]{{40}} cell={cell_name}')

    def test_default_mode_is_dry_run_and_never_calls_sbatch(self):
        result = subprocess.run(['bash', 'scripts/evo2/p269/submit.sh', '--job', 't1'],
                                cwd=ROOT, env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.tmp / 'sbatch-called').exists())
        self.assertIn('sbatch ', result.stdout)

    def test_portable_realpath_without_gnu_flags(self):
        # BSD/macOS realpath rejects GNU -e and -m flags; dry runs must not rely on them.
        stub = self.tmp / 'realpath'
        stub.write_text('#!/bin/sh\necho "realpath: illegal option" >&2\nexit 1\n')
        stub.chmod(0o755)
        result = self.plan('--job', 't1', '--job', 't1c', '--pair', 'HEAD~1', 'HEAD')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('sbatch ', result.stdout)

    def test_missing_or_ambiguous_pair(self):
        self.git('branch', 'ambiguous')
        self.git('tag', 'ambiguous', 'HEAD~1')
        for before, after in (('HEAD', 'missing'), ('missing', 'HEAD'),
                              ('HEAD', 'ambiguous'), ('ambiguous', 'HEAD'),
                              ('HEAD', 'HEAD')):
            with self.subTest(pair=(before, after)):
                result = self.plan('--job', 't1c', '--pair', before, after)
                self.assertEqual(result.returncode, 2)
                self.assertIn(f'{before} / {after}', result.stderr)
                self.assertNotIn('sbatch ', result.stdout)

    def test_strict_missing_checkout(self):
        result = self.plan('--job', 't1', '--strict')
        self.assertEqual(result.returncode, 2)
        self.assertIn('missing-colmat', result.stderr)

    def test_index_missing_checkout(self):
        # A temporary descriptor fixture without external checkouts; no dependence on local setup.
        import shutil
        shutil.copytree(ROOT / 'benchmarks', self.tmp / 'benchmarks')
        # An empty extern/colmat directory without .git must still count as missing.
        (self.tmp / 'extern' / 'colmat').mkdir(parents=True)
        for args, code in [((), 0), (('--strict',), 1)]:
            result = subprocess.run(
                [sys.executable, '-c', 'import gen_index, pathlib, sys; '
                 'sys.exit(gen_index.main(sys.argv[2:], root=pathlib.Path(sys.argv[1])))',
                 str(self.tmp), '--check', *args], cwd=ROOT / 'scripts', env=self.env,
                capture_output=True, text=True)
            self.assertEqual(result.returncode, code, result.stderr)
            self.assertIn('extern/colmat', result.stderr)
            self.assertIn('extern/upstream-faer', result.stderr)

    def test_paired_rejects_management_overrides(self):
        # Slurm-free: the job script's own dry run, with a pair that needs no artifacts.
        before, after = 'a' * 40, 'b' * 40
        out = self.tmp / 'out'

        def t1c(*extra):
            return subprocess.run(
                ['bash', 'scripts/evo2/p269/t1c.sbatch', '--dry-run', '--width', '2',
                 '--pair', before, after, '--out', str(out), '--', *extra],
                cwd=ROOT, env=self.env, capture_output=True, text=True)

        ok = t1c('--sets', '3')
        self.assertEqual(ok.returncode, 0, ok.stderr)
        for extra in (['--widths', '4'], ['--widths=4'], ['--wid', '4'], ['--w=4'],
                      ['--binary', '/tmp/other'], ['--bin=/tmp/other'],
                      ['--colmat-rev', 'c' * 40], ['--colmat-r', 'c' * 40],
                      ['--grid', 'x.yaml'], ['--gr=x.yaml'], ['--prof', 'p'],
                      ['--slurm', '1'], ['--o', '/tmp/x'], ['--colmat-c', '/tmp/x'],
                      ['--allow-host', '']):
            with self.subTest(extra=extra):
                result = t1c(*extra)
                self.assertEqual(result.returncode, 2, result.stdout)
                self.assertIn(extra[0], result.stderr)
                self.assertNotIn('probe_t1c', result.stdout)
        self.assertFalse((self.tmp / 'sbatch-called').exists())

    def test_index_invalid_option_fails_without_checkout(self):
        # Arguments are validated before the missing-checkout skip: a typo never exits 0.
        import shutil
        shutil.copytree(ROOT / 'benchmarks', self.tmp / 'benchmarks')
        for args in (('--check', '--strcit'), ('--check', '--str'), ('--bogus',)):
            with self.subTest(args=args):
                result = subprocess.run(
                    [sys.executable, '-c', 'import gen_index, pathlib, sys; '
                     'sys.exit(gen_index.main(sys.argv[2:], root=pathlib.Path(sys.argv[1])))',
                     str(self.tmp), *args], cwd=ROOT / 'scripts', env=self.env,
                    capture_output=True, text=True)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn('unrecognized arguments', result.stderr)
                self.assertNotIn('SKIP', result.stderr)


if __name__ == "__main__":
    unittest.main()

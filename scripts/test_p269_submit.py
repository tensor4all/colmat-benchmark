import os
from pathlib import Path
import re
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

    def test_bash32_compat_and_job_deduplication(self):
        # Stock macOS ships Bash 3.2, which rejects Bash 4+ constructs such as local/declare -A
        # or ${var^^}, and BSD realpath rejects GNU flags such as -m/-e. Reject those statically
        # across the planner and all p269 job scripts, then exercise seen-job deduplication and
        # the default four-family plan under BASH_COMPAT=32 with a failing realpath stub.
        bash4_patterns = (
            (r'(?:^|[;\s])(?:local|declare|typeset)(?:\s+-[a-zA-Z]+)*\s+-[a-zA-Z]*[Anglu]\b',
             'Bash 4+ local/declare flag (-A/-n/-g/-l/-u)'),
            (r'\b(?:mapfile|readarray|coproc)\b', 'mapfile/readarray/coproc'),
            (r'\$\{[^}\n]*(?:\^\^|,,)\}', 'Bash 4 case-modification expansion'),
            (r'\|&|;;&|;&|&>>', 'Bash 4 redirection or case terminator'),
        )
        p269_scripts = (
            'scripts/evo2/p269/submit.sh',
            'scripts/evo2/p269/t1.sbatch',
            'scripts/evo2/p269/t1c.sbatch',
            'scripts/evo2/p269/t3.sbatch',
            'scripts/evo2/p269/t4p.sbatch',
        )
        for rel in p269_scripts:
            text = (ROOT / rel).read_text(encoding='utf-8')
            for pattern, desc in bash4_patterns:
                with self.subTest(file=rel, feature=desc):
                    self.assertIsNone(re.search(pattern, text, re.MULTILINE),
                                      f'{rel} uses Bash 4+ {desc}')
            with self.subTest(file=rel, feature='GNU realpath flags'):
                self.assertIsNone(re.search(r'\brealpath\s+-', text),
                                  f'{rel} invokes realpath with flags (non-portable on macOS)')
        common_text = (ROOT / 'scripts/evo2/common.sh').read_text(encoding='utf-8')
        walltime_fn = re.search(r'evo2_parse_slurm_time_sec\(\)\s*\{.*?\n\}', common_text, re.DOTALL)
        self.assertIsNotNone(walltime_fn)
        for pattern, desc in bash4_patterns:
            with self.subTest(file='scripts/evo2/common.sh:evo2_parse_slurm_time_sec', feature=desc):
                self.assertIsNone(re.search(pattern, walltime_fn.group(0), re.MULTILINE),
                                  f'evo2_parse_slurm_time_sec uses Bash 4+ {desc}')

        # BSD/macOS realpath rejects GNU -m/-e flags; fail on any realpath invocation.
        stub = self.tmp / 'realpath'
        stub.write_text('#!/bin/sh\necho "realpath: illegal option" >&2\nexit 1\n')
        stub.chmod(0o755)
        env32 = dict(self.env, BASH_COMPAT='32')

        # Put t1c before t1 and repeat both so deduplication and exact-delimiter matching are tested.
        result = subprocess.run(
            ['bash', 'scripts/evo2/p269/submit.sh', '--dry-run',
             '--job', 't1c', '--job', 't1', '--job', 't1c', '--job', 't1',
             '--pair', 'HEAD~1', 'HEAD'],
            cwd=ROOT, env=env32, capture_output=True, text=True)
        self.assertFalse((self.tmp / 'sbatch-called').exists())
        self.assertEqual(result.returncode, 0, result.stderr)
        commands = [shlex.split(line) for line in result.stdout.splitlines()
                    if line.lstrip().startswith('sbatch ')]
        expected = []
        for job, filename in [('t1c', 'T1c-team-contention'), ('t1', 'T1-team-sync')]:
            grid = probe_grid.load_probe_grid(ROOT / 'benchmarks/probes' / f'{filename}.yaml')
            expected.extend(f'p269-{job}-w{cell["width_requested"]}'
                            for cell in probe_grid.expand_probe_cells(grid))
        planned = [cmd[cmd.index('-J') + 1] for cmd in commands]
        self.assertEqual(planned, expected)

        # Default plan (no --job flags: t1, t1c, t3, t4p) under macOS-style constraints:
        # BASH_COMPAT=32 and failing GNU realpath stub.
        default_res = subprocess.run(
            ['bash', 'scripts/evo2/p269/submit.sh', '--dry-run', '--pair', 'HEAD~1', 'HEAD'],
            cwd=ROOT, env=env32, capture_output=True, text=True)
        self.assertFalse((self.tmp / 'sbatch-called').exists())
        self.assertEqual(default_res.returncode, 0, default_res.stderr)
        for family in ('t1', 't1c', 't3', 't4p'):
            self.assertIn(f'grid-check ok: {family} ', default_res.stdout)
        default_cmds = [shlex.split(line) for line in default_res.stdout.splitlines()
                        if line.lstrip().startswith('sbatch ')]
        expected_default = []
        for job, filename in [('t1', 'T1-team-sync'), ('t1c', 'T1c-team-contention')]:
            grid = probe_grid.load_probe_grid(ROOT / 'benchmarks/probes' / f'{filename}.yaml')
            expected_default.extend(f'p269-{job}-w{cell["width_requested"]}'
                                    for cell in probe_grid.expand_probe_cells(grid))
        expected_default.extend(['p269-t3', 'p269-t4p'])
        self.assertEqual([cmd[cmd.index('-J') + 1] for cmd in default_cmds], expected_default)

    def test_t3_grid_parity_mismatch_and_t4p_offline_grid_validation(self):
        # T3 and T4p grids must be validated offline, including T3 probe/tuning cell-count parity.
        import shutil
        co = self.tmp / 'checkout'
        co.mkdir()
        (co / 'scripts').symlink_to(ROOT / 'scripts')
        shutil.copytree(ROOT / 'benchmarks', co / 'benchmarks')

        def run_checkout(*args):
            env = dict(self.env, EVO2_CHECKOUT=str(co))
            res = subprocess.run(
                ['bash', 'scripts/evo2/p269/submit.sh', '--dry-run', '--checkout', str(co), *args],
                cwd=ROOT, env=env, capture_output=True, text=True)
            self.assertFalse((self.tmp / 'sbatch-called').exists())
            return res

        # Baseline: both T3 and T4p pass offline grid validation.
        ok = run_checkout('--job', 't3', '--job', 't4p')
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn('grid-check ok: t3 (T3-width-choice.yaml + gemm-f64.yaml)', ok.stdout)
        self.assertIn('grid-check ok: t4p (T4p-placement-policy.yaml)', ok.stdout)

        # Drop one width from gemm-f64.yaml (still schema-valid, but 132 != 176 cells).
        gemm_yaml = co / 'benchmarks' / 'tuning' / 'gemm-f64.yaml'
        original_gemm = gemm_yaml.read_text(encoding='utf-8')
        self.assertIn('team_widths: [1, 2, 4, 8]', original_gemm)
        gemm_yaml.write_text(original_gemm.replace('team_widths: [1, 2, 4, 8]', 'team_widths: [1, 2, 4]', 1),
                             encoding='utf-8')
        mismatch = run_checkout('--job', 't3')
        self.assertEqual(mismatch.returncode, 2, mismatch.stdout)
        self.assertIn('T3 probe grid', mismatch.stderr)
        self.assertIn('gemm-f64.yaml', mismatch.stderr)
        self.assertNotIn('sbatch ', mismatch.stdout)

        # Invalid T4p grid YAML must also fail offline validation before planning any sbatch.
        t4p_yaml = co / 'benchmarks' / 'probes' / 'T4p-placement-policy.yaml'
        t4p_yaml.write_text('schema_version: 1\nid: broken-t4p\n', encoding='utf-8')
        bad_t4p = run_checkout('--job', 't4p')
        self.assertEqual(bad_t4p.returncode, 2, bad_t4p.stdout)
        self.assertNotIn('sbatch ', bad_t4p.stdout)

    def test_t1_width_guard_rejects_abbreviations(self):
        # --width 2 must plan only width 2; abbreviated argparse overrides such as --wid 4 must
        # be rejected and never silently override the row's width.
        out = self.tmp / 'out-t1'

        def t1(*args):
            return subprocess.run(
                ['bash', 'scripts/evo2/p269/t1.sbatch', '--dry-run', *args],
                cwd=ROOT, env=self.env, capture_output=True, text=True)

        ok = t1('--width', '2', '--out', str(out), '--', '--sets', '3')
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn('label=t1-w2', ok.stdout)
        self.assertIn('  2T:', ok.stdout)
        for other in ('1T', '4T', '8T', '16T'):
            self.assertNotIn(f'  {other}:', ok.stdout)

        for extra in (['--wid', '4'], ['--wid=4'], ['--w', '4'], ['--w=4'],
                      ['--wi', '4'], ['--widt', '4'], ['--width', '4'],
                      ['--widths', '4'], ['--widths=4'],
                      ['--grid', 'x.yaml'], ['--gr=x.yaml'], ['--prof', 'p'],
                      ['--slurm', '1'], ['--o', '/tmp/x'], ['--colmat-c', '/tmp/x'],
                      ['--up', '/tmp/x'], ['--allow-h'], ['--allow-b']):
            with self.subTest(extra=extra):
                result = t1('--width', '2', '--out', str(out), '--', *extra)
                self.assertEqual(result.returncode, 2, result.stdout)
                self.assertIn(extra[0], result.stderr)
                self.assertNotIn('4T:', result.stdout)
                self.assertNotIn('grid: T1-team-sync', result.stdout)

        all_widths = t1('--out', str(out), '--', '--wid', '4')
        self.assertEqual(all_widths.returncode, 2, all_widths.stdout)
        self.assertIn('--wid', all_widths.stderr)
        self.assertNotIn('grid: T1-team-sync', all_widths.stdout)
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

"""#231: the idle verdict must not be decided by the run's own process tree.

A row whose measured CPU set is every online CPU has no CPU left to put the observer on, so the
recorder, the wrapper and the guard checker share the measured set. Their own CPU time used to be
counted as busy, which rejected `gemm-tall 16T` on evo2 three times in a row (`own tree (1)
[67703 python3]; foreign (0) []`) and left the run directory without a `run.yaml`.

The fake here is a `/proc` in a temporary directory: `/proc/stat` before and after a window that
never sleeps, and thread stats for the recorder, the checker and, in the rejecting cases, a foreign
process. Nothing about the host is read, so the test says the same thing on any machine.
"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'benchmarks/scripts'))
import idle_cpus  # noqa: E402

ONLINE = 16        # a full-width row on an SMT-off host: the measured set is every online CPU
WINDOW = 300       # jiffies in the window (3 s at USER_HZ=100)
THRESHOLD = 0.05
TOKEN = 'FAKE-TOKEN-12345'


def stat_text(total: int, busy_by_cpu: dict[int, int]) -> str:
    """`proc/stat` after `total` jiffies, `busy_by_cpu` of them busy on each named CPU."""
    lines = [f'cpu{cpu} {busy_by_cpu.get(cpu, 0)} 0 0 {total - busy_by_cpu.get(cpu, 0)} 0 0 0 0 0 0\n'
             for cpu in range(ONLINE)]
    return 'cpu 0 0 0 0 0 0 0 0 0 0\n' + ''.join(lines)


def thread(root: Path, pid: int, tid: int, comm: str, state: str, ppid: int, cpu: int, ticks: int) -> None:
    """One `proc/<pid>/task/<tid>/stat`, and `proc/<pid>/stat` for the group leader."""
    f = ['0'] * 50
    f[0], f[1], f[11], f[36] = state, str(ppid), str(ticks), str(cpu)   # state, ppid, utime, processor
    text = f'{tid} ({comm}) ' + ' '.join(f) + '\n'
    d = root / 'proc' / str(pid) / 'task' / str(tid)
    d.mkdir(parents=True, exist_ok=True)
    (d / 'stat').write_text(text)
    if tid == pid:
        (root / 'proc' / str(pid) / 'stat').write_text(text)


class CheckTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='idle check ')
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'proc').mkdir()

    def check(self, before_busy, after_busy, before=(), after=(), own=(100, 200)):
        """Run `idle_cpus.py check` on the full online set; the window flips the fake /proc."""
        self.root.joinpath('proc/stat').write_text(stat_text(0, before_busy))
        for record in before:
            thread(self.root, *record)

        def sleep(_seconds):
            for record in after:
                thread(self.root, *record)
            self.root.joinpath('proc/stat').write_text(stat_text(WINDOW, after_busy))

        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            rc = idle_cpus.main(['check', f'0-{ONLINE - 1}', '--seconds', '0',
                                 '--max-busy', str(THRESHOLD)]
                                + [arg for pid in own for arg in ('--own', str(pid))],
                                root=self.root, sleep=sleep)
        self.guard = err.getvalue()
        return rc

    def test_a_full_width_row_is_accepted_when_only_its_own_tree_is_present(self):
        # The recorder (100) and the checker it started (300, below the wrapper 200) used 120 of the
        # 120 busy jiffies on cpu 3 and cpu 11: that is the observing side, never foreign load.
        before = [(100, 100, 'record_run.py', 'S', 1, 3, 1000),
                  (200, 200, 'pinned.sh', 'S', 100, 3, 500),
                  (300, 300, 'python3', 'S', 200, 3, 40)]
        after = [(100, 100, 'record_run.py', 'S', 1, 3, 1090),          # +90 jiffies on cpu 3
                 (200, 200, 'pinned.sh', 'S', 100, 11, 520),            # +20 jiffies on cpu 11
                 (300, 300, 'python3', 'R', 200, 11, 50)]               # +10 jiffies on cpu 11
        rc = self.check({}, {3: 90, 11: 30}, before, after)
        self.assertEqual(rc, 0, self.guard)
        self.assertIn('cpu3 busy=0.300 own=0.300', self.guard)
        self.assertIn('excluded this run\'s own tree from the verdict (#231)', self.guard)
        self.assertNotIn('busy CPUs', self.guard)

    def test_a_foreign_process_on_a_measured_cpu_still_rejects_the_row(self):
        # The own tree is idle; the busy jiffies on cpu 3 belong to a process nobody asked for.
        before = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                  (900, 900, 'stress-ng', 'R', 1, 3, 0)]
        after = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                 (900, 900, 'stress-ng', 'R', 1, 3, 90)]
        rc = self.check({}, {3: 90}, before, after)
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('cpu3 busy=0.300', self.guard)
        self.assertIn('idle_cpus: busy CPUs [3]', self.guard)

    def test_busy_check_names_wait_state_processes_by_pid_and_comm_only(self):
        # #439/owner rule: a wait-state (S) foreign process that used the busy CPU is named
        # by pid and comm only, no user, uid, command line or path.
        thread(self.root, 900, 900, 'grep', 'S', 1, 3, 0)
        (self.root / 'proc/900/comm').write_text('grep\n')
        (self.root / 'proc/900/cmdline').write_bytes(
            f'grep\0--token={TOKEN}\0/home/alice-private\0'.encode())
        (self.root / 'proc/900/status').write_text(
            'Name:\tgrep\nUid:\t1000\t1000\t1000\t1000\n')
        (self.root / 'etc').mkdir()
        (self.root / 'etc/passwd').write_text(
            'aliceuser:x:1000:1000::/home/alice-private:/bin/bash\n')
        before = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                  (900, 900, 'grep', 'S', 1, 3, 0)]
        after = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                 (900, 900, 'grep', 'S', 1, 3, 100)]
        rc = self.check({}, {3: 90}, before, after)
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('idle_cpus: running on cpus 3: own tree (0) []; foreign (1) [900 grep]',
                      self.guard)
        self.assertIn('idle_cpus: busy cpus held by foreign 900 grep', self.guard)
        for leaked in (TOKEN, 'aliceuser', '1000', 'shinaoka', '/home/alice-private', '--token'):
            self.assertNotIn(leaked, self.guard)

    def test_busy_check_sanitizes_comm_control_characters(self):
        before = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                  (900, 900, 'raw', 'S', 1, 3, 0)]
        after = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                 (900, 900, 'raw', 'S', 1, 3, 100)]
        thread(self.root, 900, 900, 'raw', 'S', 1, 3, 0)
        (self.root / 'proc/900/comm').write_text('evil\nforged\tname\x1b\x07')
        rc = self.check({}, {3: 90}, before, after)
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('foreign (1) [900 evil forged name]', self.guard)
        self.assertIn('busy cpus held by foreign 900 evil forged name', self.guard)
        for control in ('\x1b', '\x07', '\t'):
            self.assertNotIn(control, self.guard)

    def test_attribution_is_busiest_first_and_capped_per_group(self):
        before = [(100, 100, 'record_run.py', 'S', 1, 11, 1000)]
        after = [(100, 100, 'record_run.py', 'S', 1, 11, 1000)]
        for i, pid in enumerate(range(300, 307)):
            before.append((pid, pid, 'ownwork', 'R', 100, 3, 1000))
            after.append((pid, pid, 'ownwork', 'R', 100, 3, 1000 + 7 - i))
        for i, pid in enumerate(range(900, 907)):
            before.append((pid, pid, 'foreignwork', 'R', 1, 3, 1000))
            after.append((pid, pid, 'foreignwork', 'R', 1, 3, 1000 + i + 1))
        rc = self.check({}, {3: 250}, before, after)
        self.assertEqual(rc, 1, self.guard)
        self.assertIn(
            'idle_cpus: running on cpus 3: own tree (7) [300 ownwork; 301 ownwork; 302 ownwork; '
            '303 ownwork; 304 ownwork; 2 more own]; foreign (7) [906 foreignwork; 905 foreignwork; '
            '904 foreignwork; 903 foreignwork; 902 foreignwork; 2 more foreign]', self.guard)
        self.assertIn(
            'idle_cpus: busy cpus held by own 300 ownwork; own 301 ownwork; own 302 ownwork; '
            'own 303 ownwork; own 304 ownwork; 2 more own; foreign 906 foreignwork; '
            'foreign 905 foreignwork; foreign 904 foreignwork; foreign 903 foreignwork; '
            'foreign 902 foreignwork; 2 more foreign', self.guard)

    def test_the_exclusion_is_per_cpu_and_does_not_cover_a_foreign_neighbour(self):
        # Own time on cpu 3 is explained; the same load on cpu 5 is not.
        before = [(100, 100, 'record_run.py', 'S', 1, 3, 1000)]
        after = [(100, 100, 'record_run.py', 'S', 1, 3, 1090)]
        rc = self.check({}, {3: 90, 5: 200}, before, after)
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('cpu3 busy=0.300 own=0.300', self.guard)
        self.assertIn('cpu5 busy=0.667', self.guard)
        self.assertIn('idle_cpus: busy CPUs [5]', self.guard)

    def test_load_nobody_accounts_for_is_still_busy(self):
        # No thread at all changed during the window, yet the CPU was busy: not this run's doing.
        rc = self.check({}, {7: 60}, [(100, 100, 'record_run.py', 'S', 1, 11, 1000)],
                        [(100, 100, 'record_run.py', 'S', 1, 11, 1000)])
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('idle_cpus: busy CPUs [7]', self.guard)
        self.assertIn('idle_cpus: busy cpus 7 not attributed '
                      '(no process observed between the two snapshots)', self.guard)

    def test_partially_unattributed_busy_cpus_are_named(self):
        before = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                  (900, 900, 'stress-ng', 'R', 1, 3, 0)]
        after = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                 (900, 900, 'stress-ng', 'R', 1, 3, 100)]
        rc = self.check({}, {3: 250, 7: 250}, before, after)
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('idle_cpus: busy CPUs [3, 7]', self.guard)
        self.assertIn('idle_cpus: busy cpus held by foreign 900 stress-ng; '
                      'not attributed on cpus 7', self.guard)

    def test_own_time_is_never_subtracted_beyond_what_the_cpu_was_busy(self):
        # A thread charged to a CPU it barely touched (migration) cannot drive the reading negative
        # and hide a neighbour on another CPU.
        before = [(100, 100, 'record_run.py', 'S', 1, 2, 1000),
                  (100, 101, 'rayon', 'S', 2, 9, 1000)]
        after = [(100, 100, 'record_run.py', 'S', 1, 2, 1090),
                 (100, 101, 'rayon', 'S', 2, 9, 1500)]                   # +500: more than cpu 9's 0
        rc = self.check({}, {2: 90, 9: 10}, before, after)
        self.assertEqual(rc, 0, self.guard)
        self.assertIn('cpu2 busy=0.300 own=0.300', self.guard)
        self.assertIn('cpu9 busy=0.033 own=0.033', self.guard)

    def test_a_narrow_row_keeps_its_verdict(self):
        # Nothing changes for a row with room outside: a busy cache peer still rejects it.
        (self.root / 'sys/devices/system/cpu/cpu4/cache').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/cpu4/cache/index3').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/cpu5/cache').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/cpu5/cache/index3').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/cpu4/cache/index3/shared_cpu_list').write_text('4-5\n')
        (self.root / 'sys/devices/system/cpu/cpu5/cache/index3/shared_cpu_list').write_text('4-5\n')
        self.root.joinpath('proc/stat').write_text(stat_text(0, {}))
        err = io.StringIO()

        def sleep(_seconds):
            self.root.joinpath('proc/stat').write_text(stat_text(WINDOW, {5: 60}))

        with contextlib.redirect_stderr(err):
            rc = idle_cpus.main(['check', '4', '--seconds', '0', '--max-busy', str(THRESHOLD),
                                 '--own', '100'], root=self.root, sleep=sleep)
        self.assertEqual(rc, 1, err.getvalue())
        self.assertIn('cpu5 busy=0.200 (cache peer)', err.getvalue())

    def test_dry_run_and_resolve_work_without_proc_stat(self):
        # Dry-run reads live topology only and never needs /proc/stat.
        (self.root / 'sys/devices/system/cpu').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/online').write_text('0-7\n')
        for cpu, dom in ((0, '0-3'), (1, '0-3'), (2, '0-3'), (3, '0-3'),
                         (4, '4-7'), (5, '4-7'), (6, '4-7'), (7, '4-7')):
            cdir = self.root / f'sys/devices/system/cpu/cpu{cpu}/cache/index3'
            cdir.mkdir(parents=True)
            (cdir / 'shared_cpu_list').write_text(f'{dom}\n')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = idle_cpus.main(['check', '0', '--dry-run'], root=self.root)
        self.assertEqual(rc, 0)
        text = out.getvalue()
        self.assertIn('measured cpus:   0\n', text)
        self.assertIn('idle gate:       0-3 (cache peers checked: 1-3)\n', text)
        self.assertIn('observer cpus:   4-7\n', text)
        self.assertIn('derived from:    live topology\n', text)

        jout = io.StringIO()
        with contextlib.redirect_stdout(jout):
            rc = idle_cpus.main(['resolve', '0', '--json'], root=self.root)
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(jout.getvalue()), {
            'measured': '0',
            'peers_checked': '1-3',
            'idle_gate': '0-3',
            'observer': '4-7',
            'source': 'live topology',
        })


if __name__ == '__main__':
    unittest.main()

"""#183/#185/#439: the guard's who-line, from a fixed fake /proc."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'benchmarks/scripts'))
import idle_cpus  # noqa: E402

TOKEN = 'FAKE-TOKEN-12345'


def thread(root, pid, tid, comm, state, ppid, cpu, ticks=0):
    d = root / 'proc' / str(pid) / 'task' / str(tid)
    d.mkdir(parents=True, exist_ok=True)
    f = ['0'] * 50
    f[0], f[1], f[11], f[36] = state, str(ppid), str(ticks), str(cpu)
    text = f'{tid} ({comm}) ' + ' '.join(f) + '\n'
    (d / 'stat').write_text(text)
    if tid == pid:
        (root / 'proc' / str(pid) / 'stat').write_text(text)


def window(root, before, after):
    """Write the opening snapshot and return a sleep() that installs the closing one."""
    for record in before:
        thread(root, *record)

    def sleep(_seconds):
        for record in after:
            thread(root, *record)

    return sleep


class WhoTest(unittest.TestCase):
    def test_who_line_splits_own_tree_from_foreign(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            before = [
                (100, 100, 'record_run.py', 'S', 1, 40, 100),      # launcher, asleep off the cpus
                (200, 200, 'pinned.sh', 'S', 1, 40, 100),
                (300, 300, 'fbench', 'R', 200, 3, 100),            # own cell, on cpu 3
                (300, 301, 'rayon (w) 0', 'R', 200, 5, 100),       # own rayon worker, odd comm
                (300, 302, 'rayon', 'S', 200, 6, 100),             # sleeping, used nothing
                (900, 900, 'stress-ng', 'R', 1, 7, 100),           # foreign, measured cpu
                (901, 901, 'cc1', 'R', 1, 60, 100),                # foreign, other cpu: not counted
            ]
            after = [
                (100, 100, 'record_run.py', 'S', 1, 40, 100),
                (200, 200, 'pinned.sh', 'S', 1, 40, 100),
                (300, 300, 'fbench', 'R', 200, 3, 130),            # +30 jiffies
                (300, 301, 'rayon (w) 0', 'R', 200, 5, 120),       # +20 jiffies
                (300, 302, 'rayon', 'S', 200, 6, 100),             # +0: not named
                (900, 900, 'stress-ng', 'R', 1, 7, 150),           # +50 jiffies
                (901, 901, 'cc1', 'R', 1, 60, 160),                # off the measured cpus
            ]
            sleep = window(root, before, after)
            line = idle_cpus.busy_threads_line(root, '0-15', [200, 100],
                                               seconds=0.5, sleep=sleep)
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (1) [300 fbench]; '
            'foreign (1) [900 stress-ng]')

    def test_wait_state_threads_that_used_cpu_are_named(self):
        # #439: a grep waiting on I/O (D/I/S) that burned CPU is evidence, not invisible.
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            before = [(200, 200, 'pinned.sh', 'S', 1, 40, 0)]
            after = [(200, 200, 'pinned.sh', 'S', 1, 40, 0)]
            for pid, state, used in ((910, 'D', 10), (911, 'I', 5), (912, 'S', 20),
                                     (913, 'Z', 10), (914, 'S', 0)):
                before.append((pid, pid, 'grep', state, 1, 7, 0))
                after.append((pid, pid, 'grep', state, 1, 7, used))
            sleep = window(root, before, after)
            line = idle_cpus.busy_threads_line(root, '0-15', [200], seconds=0.5, sleep=sleep)
        # Busiest first; Z and a sleeping thread with no ticks used in the window are not named.
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (0) []; '
            'foreign (3) [912 grep; 910 grep; 911 grep]')

    def test_instantaneous_who_names_only_r_and_d_threads(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            thread(root, 200, 200, 'pinned.sh', 'S', 1, 40)
            for pid, state in ((910, 'D'), (911, 'I'), (912, 'S'), (913, 'R')):
                thread(root, pid, pid, 'grep', state, 1, 7)
            line = idle_cpus.busy_threads_line(root, '0-15', [200], seconds=0)
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (0) []; '
            'foreign (2) [910 grep; 913 grep]')

    def test_who_names_pid_and_comm_only(self):
        # #439/owner rule: no user, no command line, no path; comm comes from /proc/<pid>/comm.
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            before = [(200, 200, 'pinned.sh', 'S', 1, 40, 0),
                      (300, 300, 'fbench', 'R', 200, 3, 100),
                      (900, 900, 'grep', 'S', 1, 7, 0)]
            after = [(200, 200, 'pinned.sh', 'S', 1, 40, 0),
                     (300, 300, 'fbench', 'R', 200, 3, 110),
                     (900, 900, 'grep', 'S', 1, 7, 10)]
            sleep = window(root, before, after)
            (root / 'proc/300/comm').write_text('fbench\n')
            (root / 'proc/900/comm').write_text('evil\nforged\tname\x1b\x07')
            (root / 'proc/900/cmdline').write_bytes(
                f'grep\0--token={TOKEN}\0/home/alice-private\0'.encode())
            (root / 'proc/900/status').write_text(
                'Name:\tgrep\nUid:\t1000\t1000\t1000\t1000\n')
            (root / 'etc').mkdir()
            (root / 'etc/passwd').write_text(
                'aliceuser:x:1000:1000::/home/alice-private:/bin/bash\n')
            line = idle_cpus.busy_threads_line(root, '0-15', [200], seconds=0.5, sleep=sleep)
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (1) [300 fbench]; '
            'foreign (1) [900 evil forged name]')
        for leaked in (TOKEN, 'aliceuser', '1000', 'shinaoka', '/home/alice-private',
                       '--token', '\x1b', '\x07', '\t'):
            self.assertNotIn(leaked, line)

    def test_the_who_process_does_not_name_itself(self):
        # #185 item 5: the observer lists /proc; its own pid is not evidence about who ran there.
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            thread(root, 200, 200, 'pinned.sh', 'S', 1, 40)
            thread(root, 300, 300, 'python3', 'R', 200, 3)       # this is the `who` process
            thread(root, 900, 900, 'stress-ng', 'R', 1, 7)
            line = idle_cpus.busy_threads_line(root, '0-15', [200], exclude=(300,), seconds=0)
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (0) []; foreign (1) [900 stress-ng]')

    def test_who_is_sorted_busiest_first_and_capped_per_group(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            before = [(200, 200, 'pinned.sh', 'S', 1, 40, 0)]
            after = [(200, 200, 'pinned.sh', 'S', 1, 40, 0)]
            # Own: pid order matches busiest-first (300 is busiest). Foreign: reverse pid order.
            for i, pid in enumerate(range(300, 307)):
                before.append((pid, pid, 'ownwork', 'R', 200, 3, 1000))
                after.append((pid, pid, 'ownwork', 'R', 200, 3, 1000 + 7 - i))
            for i, pid in enumerate(range(900, 907)):
                before.append((pid, pid, 'foreignwork', 'R', 1, 4, 1000))
                after.append((pid, pid, 'foreignwork', 'R', 1, 4, 1000 + i + 1))
            sleep = window(root, before, after)
            line = idle_cpus.busy_threads_line(root, '0-15', [200], seconds=0.5, sleep=sleep)
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (7) '
            '[300 ownwork; 301 ownwork; 302 ownwork; 303 ownwork; 304 ownwork; 2 more own]; '
            'foreign (7) [906 foreignwork; 905 foreignwork; 904 foreignwork; 903 foreignwork; '
            '902 foreignwork; 2 more foreign]')

    def test_the_parent_map_and_the_thread_list_are_one_scan(self):
        # #185 item 5 / #236 review: the parent map must be built from the very rows of the one
        # scan, not from a second read that a pid recycled in between could fool.
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            thread(root, 200, 200, 'pinned.sh', 'S', 1, 40)
            thread(root, 300, 300, 'fbench', 'R', 200, 3)
            rows = idle_cpus.threads(root)
            with mock.patch.object(idle_cpus, 'threads', return_value=rows) as scan, \
                    mock.patch.object(idle_cpus, 'parent_map', wraps=idle_cpus.parent_map) as parents:
                idle_cpus.busy_threads_line(root, '0-15', [200], seconds=0)
        scan.assert_called_once()
        parents.assert_called_once()
        self.assertIs(parents.call_args.args[0], rows,
                      'the parent map comes from the same scan as the thread list')

    def test_threads_without_a_proc_dir_is_empty(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(idle_cpus.threads(Path(t)), [])


if __name__ == '__main__':
    unittest.main()

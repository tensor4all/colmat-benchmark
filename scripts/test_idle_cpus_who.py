"""#183/#185/#439: the guard's who-line, from a fixed fake /proc."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'benchmarks/scripts'))
import idle_cpus  # noqa: E402

TOKEN = 'FAKE-TOKEN-12345'


def thread(root, pid, tid, comm, state, ppid, cpu):
    d = root / 'proc' / str(pid) / 'task' / str(tid)
    d.mkdir(parents=True, exist_ok=True)
    f = ['0'] * 50
    f[0], f[1], f[36] = state, str(ppid), str(cpu)
    text = f'{tid} ({comm}) ' + ' '.join(f) + '\n'
    (d / 'stat').write_text(text)
    if tid == pid:
        (root / 'proc' / str(pid) / 'stat').write_text(text)


class WhoTest(unittest.TestCase):
    def test_who_line_splits_own_tree_from_foreign(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            thread(root, 100, 100, 'record_run.py', 'S', 1, 40)      # launcher, asleep off the cpus
            thread(root, 200, 200, 'pinned.sh', 'S', 100, 40)
            thread(root, 300, 300, 'fbench', 'R', 200, 3)             # own cell, on cpu 3
            thread(root, 300, 301, 'rayon (w) 0', 'R', 200, 5)        # own rayon worker, odd comm
            thread(root, 300, 302, 'rayon', 'S', 200, 6)              # sleeping on a measured cpu
            thread(root, 900, 900, 'stress-ng', 'R', 1, 7)            # foreign, measured cpu
            thread(root, 901, 901, 'cc1', 'R', 1, 60)                 # foreign, other cpu: not counted
            line = idle_cpus.busy_threads_line(root, '0-15', [200, 100])
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (1) [300 fbench]; '
            'foreign (1) [900 stress-ng]')

    def test_wait_state_threads_on_the_cpu_are_named(self):
        # #439: a grep waiting on I/O (D/I/S) is not invisible just because it is not R.
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            thread(root, 200, 200, 'pinned.sh', 'S', 1, 40)
            for pid, state in ((910, 'D'), (911, 'I'), (912, 'S'), (913, 'Z')):
                thread(root, pid, pid, 'grep', state, 1, 7)
            line = idle_cpus.busy_threads_line(root, '0-15', [200])
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (0) []; '
            'foreign (3) [910 grep; 911 grep; 912 grep]')

    def test_who_names_pid_and_comm_only(self):
        # #439/owner rule: no user, no command line, no path; comm comes from /proc/<pid>/comm.
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            thread(root, 200, 200, 'pinned.sh', 'S', 1, 40)
            thread(root, 300, 300, 'fbench', 'R', 200, 3)
            (root / 'proc/300/comm').write_text('fbench\n')
            thread(root, 900, 900, 'grep', 'S', 1, 7)
            (root / 'proc/900/comm').write_text('evil\nforged\tname\n')
            (root / 'proc/900/cmdline').write_bytes(
                f'grep\0--token={TOKEN}\0/home/shinaoka/private\0'.encode())
            (root / 'proc/900/status').write_text('Name:\tgrep\nUid:\t1000\t1000\t1000\t1000\n')
            line = idle_cpus.busy_threads_line(root, '0-15', [200])
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (1) [300 fbench]; '
            'foreign (1) [900 evil forged name]')
        for leaked in (TOKEN, 'shinaoka', '/home/shinaoka', '--token'):
            self.assertNotIn(leaked, line)

    def test_the_who_process_does_not_name_itself(self):
        # #185 item 5: the observer lists /proc; its own pid is not evidence about who ran there.
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'proc').mkdir()
            thread(root, 200, 200, 'pinned.sh', 'S', 1, 40)
            thread(root, 300, 300, 'python3', 'R', 200, 3)       # this is the `who` process
            thread(root, 900, 900, 'stress-ng', 'R', 1, 7)
            line = idle_cpus.busy_threads_line(root, '0-15', [200], exclude=(300,))
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (0) []; foreign (1) [900 stress-ng]')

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
                idle_cpus.busy_threads_line(root, '0-15', [200])
        scan.assert_called_once()
        parents.assert_called_once()
        self.assertIs(parents.call_args.args[0], rows,
                      'the parent map comes from the same scan as the thread list')


if __name__ == '__main__':
    unittest.main()

"""#183: the guard's who-line, from a fixed fake /proc."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'benchmarks/scripts'))
import idle_cpus  # noqa: E402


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
            thread(root, 100, 100, 'record_run.py', 'S', 1, 40)      # launcher, asleep
            thread(root, 200, 200, 'pinned.sh', 'S', 100, 40)
            thread(root, 300, 300, 'fbench', 'R', 200, 3)             # own cell, on cpu 3
            thread(root, 300, 301, 'rayon (w) 0', 'R', 200, 5)        # own rayon worker, odd comm
            thread(root, 300, 302, 'rayon', 'S', 200, 6)              # sleeping: not counted
            thread(root, 900, 900, 'stress-ng', 'R', 1, 7)            # foreign, measured cpu
            thread(root, 901, 901, 'cc1', 'R', 1, 60)                 # foreign, other cpu: not counted
            line = idle_cpus.busy_threads_line(root, '0-15', [200, 100])
        self.assertEqual(
            line,
            'idle_cpus: running on cpus 0-15: own tree (2) [300/300: fbench; 300/301: rayon (w) 0]; '
            'foreign (1) [900/900: stress-ng]')


if __name__ == '__main__':
    unittest.main()

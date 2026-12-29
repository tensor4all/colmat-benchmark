"""family_matrix.Arm reads every source run of a joined page, not only the first one."""
import pathlib
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / 'scripts') not in sys.path:
    sys.path.insert(0, str(ROOT / 'scripts'))

import family_matrix  # noqa: E402
from campaign_toolkit import descriptor  # noqa: E402

# A harness commit whose tree carries fbench/src/vendor_placement.rs, so a guarded vendor row
# counts as pinned.
PINNED_HARNESS = subprocess.run(
    ['git', '-C', str(ROOT), 'rev-parse', 'HEAD'],
    check=True, capture_output=True, text=True,
).stdout.strip()

CSV_HEADER = ('regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,per_item_us,'
              'status,note,samples_ms\n')


def _run(run_dir, width):
    run_dir.mkdir(parents=True)
    manifest = {
        'host': {'logical_cpus': 32},
        'threads': {'counts': [width], 'cpu_sets': {str(width): '0' if width == 1 else f'0-{width - 1}'}},
        'result_files': ['run0.csv'],
        'timing_policy': {'version': 2, 'repetitions': 5, 'minimum_untimed_priming_ms': 250},
        'harness': {'commit': PINNED_HARNESS, 'dirty': False},
        'vendor': {'name': 'mkl', 'version': '2026.2', 'linkage': 'shared'},
    }
    (run_dir / 'run.yaml').write_text(yaml.safe_dump(manifest, sort_keys=False))
    samples = f'[{width}, {width}, {width}, {width}, {width}]'
    rows = ''.join(
        f'linalg-mid,lu,f64,f,1024,1024,,1,{row},{width},{width}.0,{width}.0,ok,,"{samples}"\n'
        for row in ('colmat', 'lapack-mkl')
    )
    (run_dir / 'run0.csv').write_text(CSV_HEADER + rows)
    (run_dir / 'run0.guard').write_text(
        f'CELL child threads={width} rayon=0 vendor=[] vendor_workers={width}:0\n')


class JoinedPageArmTest(unittest.TestCase):
    def test_arm_loads_every_source_of_a_pinned_joined_page(self):
        descriptor.set_root(ROOT)
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root = pathlib.Path(tmp)
            run1, run4 = root / 'run1', root / 'run4'
            _run(run1, 1)
            _run(run4, 4)
            page_path = root / 'page.md'
            rels = ', '.join(p.relative_to(ROOT).as_posix() for p in (run1, run4))
            page_path.write_text(
                f'<!-- generated from joined runs: {rels} by scripts/publish_report.py; '
                'the archived runs above are the source of truth -->\n\n# page\n')
            page = {
                'page': page_path.relative_to(ROOT),
                'run_dir': run1,
                'date': '2026-12-29',
                'library_commit': '7b9ad9af145a9ee61eff22def10fdc9453562398',
                'below_baseline': [],
                'coverage': 'full',
            }
            arm = family_matrix.Arm(
                {'suite': 'colmat-kernels', 'vendor': 'mkl', 'profile': 'zen5-cpu'}, page)
            at1 = ('lu', (1024, 1024, ''), 'f64', 1)
            at4 = ('lu', (1024, 1024, ''), 'f64', 4)
            self.assertTrue(arm.vendor_pinned)
            self.assertEqual(arm.run_dirs, [run1, run4])
            self.assertIn(at1, arm.cells)
            self.assertIn(at4, arm.cells)
            self.assertTrue(arm.cell_visible(at4))
            self.assertEqual(arm.threads, [1, 4])
            self.assertEqual(arm.median(at4, family_matrix.COLMAT), 4.0)


if __name__ == '__main__':
    unittest.main()

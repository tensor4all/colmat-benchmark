"""Tests for vendor thread placement notices and settings on generated pages."""
import contextlib
import html
import io
import pathlib
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / 'scripts') not in sys.path:
    sys.path.insert(0, str(ROOT / 'scripts'))

import gen_comparison  # noqa: E402
import gen_site  # noqa: E402
import publication_notices  # noqa: E402
import publish_report as publish_shim  # noqa: E402
from campaign_toolkit import descriptor  # noqa: E402
from campaign_toolkit.campaign import page_sources, record_pages  # noqa: E402
from tests import test_comparison  # noqa: E402

# Commits in this repository before and with `fbench/src/vendor_placement.rs`.
UNPINNED_HARNESS = gen_comparison.FAIR_HARNESS
PINNED_HARNESS = subprocess.run(
    ['git', '-C', str(ROOT), 'rev-parse', 'HEAD'],
    check=True, capture_output=True, text=True,
).stdout.strip()


def _manifest(vendor, threads=(1, 4, 8), harness=UNPINNED_HARNESS):
    return {
        'target_profile': 'evo2-zen5-16c-smt-off',
        'suite_id': 'colmat-kernels',
        'suite_file': 'benchmarks/suites/colmat-kernels.yaml',
        'host': {'hostname': 'EVO-X2', 'cpu': 'AMD Ryzen AI MAX+ 395', 'logical_cpus': 16},
        'library': {
            'url': 'https://github.com/tensor4all/colmat-rs',
            'commit': '7b9ad9af145a9ee61eff22def10fdc9453562398',
            'version': '0.35.0',
        },
        'upstream': {'commit': '0539947ffb757a739d7e703a7d2fa0c792a909c1', 'ref': 'faer-v0.24.4'},
        'toolkit': {'commit': '0a2ff1bfa6c121a165011a4425c51142bab74e3b'},
        'harness': {'commit': harness},
        'vendor': {'name': vendor, 'version': '2026.2', 'linkage': 'shared'},
        'threads': {
            'counts': list(threads),
            'cpu_sets': {str(t): f'0-{t - 1}' if t > 1 else '0' for t in threads},
        },
        'run_spec': {'dtypes': ['f64']},
    }


def _guard(run_dir, *widths):
    (run_dir / 'run0.guard').write_text(''.join(
        f'CELL child threads={width} rayon=0 vendor=[] vendor_workers=10:0\n'
        for width in widths
    ))


def _vendor_run(run_dir, vendor, widths, harness=PINNED_HARNESS, status='ok'):
    return test_comparison.write_run(
        run_dir, vendor,
        [test_comparison.cell('lu', f'lapack-{vendor}', 1.0, threads=str(width), status=status)
         for width in widths],
        harness={'commit': harness, 'dirty': False},
        threads={'counts': list(widths)},
        run_spec={'dtypes': ['f64']},
        suite_file='benchmarks/suites/colmat-kernels.yaml',
    )


class VendorPlacementPagesTest(unittest.TestCase):
    def test_live_vendor_threads_fewer_than_requested_are_named_in_the_notice(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / 'run0.csv').write_text(
                'regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,per_item_us,'
                'status,note,samples_ms,rayon_threads,vendor_threads,profile,'
                'vendor_workspace,vendor_live_threads\n'
                'linalg-tall,lu,f64,f,1024,64,,1,lapack-aocl,8,0.1,100,ok,,'
                '"[0.1]",8,8,evo2-zen5-16c-smt-off,,4\n')
            manifest = _manifest('aocl', threads=(8,), harness=PINNED_HARNESS)
            manifest['result_files'] = ['run0.csv']
            facts = publication_notices.live_vendor_thread_facts(manifest, run_dir, 'aocl')
            self.assertEqual(facts, {'fewer': 1, 'counts': {8: {4}}})
            info = publication_notices.vendor_placement_info(
                manifest, repo_root=ROOT, run_dir=run_dir)
            self.assertEqual(info['live_threads'], facts)
            md = publication_notices.vendor_placement_markdown(
                manifest, repo_root=ROOT, run_dir=run_dir)
            self.assertIn('AOCL chose fewer live worker threads than requested in 1 row(s) '
                          '(4 of 8 at 8T)', md)
            html_item = publication_notices.vendor_placement_html_item(
                manifest, repo_root=ROOT, run_dir=run_dir)
            self.assertIn('<code>vendor_live_threads</code>', html_item)

    def test_check_alias_uses_ci_arguments(self):
        original = publication_notices._publish_report.joined_page_header
        try:
            with mock.patch.object(publication_notices.check_generated, 'page_header'), \
                 mock.patch.object(publication_notices.check_generated, 'main', return_value=0) as check:
                self.assertEqual(publication_notices.main(['--check']), 0)
            check.assert_called_once_with(argv=['--base', 'origin/main', '--no-index'], root=ROOT)
            joined_header = publication_notices._publish_report.joined_page_header
            self.assertIs(joined_header.func, publication_notices.joined_header_for)
            self.assertEqual(joined_header.keywords, {'root': ROOT})
        finally:
            publication_notices._publish_report.joined_page_header = original

    def test_all_published_multithread_vendor_pages_emit_neutral_notice_and_settings(self):
        d = descriptor.set_root(ROOT)
        pages = sorted(record_pages(ROOT / d.data['result_dir']))
        self.assertGreaterEqual(len(pages), 65)
        checked = 0
        for page in pages:
            sources = page_sources(page)
            self.assertTrue(sources, f'{page} missing source header')
            runs = [(yaml.safe_load((source / 'run.yaml').read_text()), source)
                    for source in sources]
            if not any(publication_notices.has_multithread_vendor(manifest)
                       for manifest, _ in runs):
                continue
            checked += 1
            text = page.read_text()
            pinned = all(publication_notices.vendor_pinned(manifest, repo_root=ROOT, run_dir=source)
                         for manifest, source in runs)
            if pinned:
                self.assertNotIn(publication_notices.UNPINNED_VENDOR_SENTENCE, text, str(page))
                self.assertIn('pinned one per CPU', text, str(page))
            else:
                self.assertIn(publication_notices.UNPINNED_VENDOR_SENTENCE, text, str(page))
                self.assertIn('none pinned', text, str(page))
            self.assertIn('Vendor thread placement:', text, str(page))
            self.assertIn('thread counts:', text, str(page))
            self.assertIn('vendor dynamic thread adjustment is unchanged', text, str(page))
        self.assertGreaterEqual(checked, 65)

    def test_joined_header_injects_vendor_placement_notice_for_constituent_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            for name, width in (('run1', 1), ('run4', 4)):
                _vendor_run(root / name, 'mkl', (width,), harness=UNPINNED_HARNESS)
            header = publication_notices.joined_header_for(['run1', 'run4'], root=root)
            self.assertTrue(header.startswith(
                '<!-- generated from joined runs: run1, run4 by scripts/publish_report.py;'))
            self.assertIn(publication_notices.UNPINNED_VENDOR_SENTENCE, header)
            self.assertIn('none pinned', header)
            self.assertIn('`1T, 4T`', header)
            self.assertIn(f"harness `{UNPINNED_HARNESS[:12]}`", header)

            # A 1T-only joined page has no >1T vendor rows, so it gets no placement notice.
            self.assertNotIn('Vendor thread placement:',
                             publication_notices.joined_header_for(['run1'], root=root))

            for name, width in (('pinned1', 1), ('pinned4', 4)):
                run_dir = _vendor_run(root / name, 'mkl', (width,), harness=PINNED_HARNESS)
                _guard(run_dir, width)
            pinned = publication_notices.joined_header_for(['pinned1', 'pinned4'], root=root)
            self.assertNotIn(publication_notices.UNPINNED_VENDOR_SENTENCE, pinned)
            self.assertIn('pinned one per CPU', pinned)
            self.assertIn('`1T, 4T`', pinned)
            self.assertIn(f"harness `{PINNED_HARNESS[:12]}`", pinned)

    def test_markdown_notice_covers_unpinned_pinned_and_single_thread_runs(self):
        # 1T-only vendor runs emit no >1T vendor placement notice.
        self.assertEqual(
            publication_notices.vendor_placement_markdown(_manifest('mkl', threads=(1,))),
            '',
        )

        # Unpinned >1T MKL run emits neutral notice, thread counts, and unchanged dynamic policy.
        unpinned_md = publication_notices.vendor_placement_markdown(
            _manifest('mkl', threads=(1, 4, 8, 16), harness=UNPINNED_HARNESS),
            repo_root=ROOT,
        )
        self.assertIn(publication_notices.UNPINNED_VENDOR_SENTENCE, unpinned_md)
        self.assertIn('none pinned', unpinned_md)
        self.assertIn('`1T, 4T, 8T, 16T`', unpinned_md)
        self.assertIn('omp_set_num_threads', unpinned_md)
        self.assertIn('vendor dynamic thread adjustment is unchanged', unpinned_md)

        # Pinned >1T MKL, AOCL, and OpenBLAS runs omit the unpinned notice and name pinned threads.
        for vendor, expected_threads, expected_setter in (
            ('mkl', 'Intel OpenMP worker threads pinned one per CPU via `OMP_PLACES` and `OMP_PROC_BIND=close`', 'omp_set_num_threads'),
            ('aocl', 'GNU OpenMP worker threads pinned one per CPU via `OMP_PLACES` and `OMP_PROC_BIND=close`', 'omp_set_num_threads'),
            ('openblas', 'pthread worker threads (including caller) pinned one per CPU via `sched_setaffinity`', 'OPENBLAS_NUM_THREADS'),
        ):
            with tempfile.TemporaryDirectory() as tmp:
                run_dir = _vendor_run(pathlib.Path(tmp), vendor, (4, 8, 16))
                _guard(run_dir, 4, 8, 16)
                pinned_md = publication_notices.vendor_placement_markdown(
                    yaml.safe_load((run_dir / 'run.yaml').read_text()), run_dir=run_dir,
                )
            self.assertNotIn(publication_notices.UNPINNED_VENDOR_SENTENCE, pinned_md)
            self.assertIn(expected_threads, pinned_md)
            self.assertIn('`4T, 8T, 16T`', pinned_md)
            self.assertIn(expected_setter, pinned_md)
            self.assertIn('vendor dynamic thread adjustment is unchanged', pinned_md)

    def test_guard_evidence_must_match_successful_vendor_rows_at_all_reported_widths(self):
        for harness in (PINNED_HARNESS, 'f' * 40):
            for widths, status, logged, expected in (
                ((1, 4), 'ok', (), False),             # Source presence alone is insufficient.
                ((1, 4), 'ok', (1,), False),           # 1T cannot stand in for 4T.
                ((4,), 'timeout', (4,), False),       # The child logged before timing failed.
                ((4, 8), 'ok', (4,), False),           # 4T cannot stand in for 8T.
                ((4,), 'ok', (4,), True),
            ):
                with self.subTest(harness=harness, widths=widths, status=status, logged=logged), \
                     tempfile.TemporaryDirectory() as tmp:
                    run_dir = _vendor_run(pathlib.Path(tmp), 'openblas', widths, harness, status)
                    _guard(run_dir, *logged)
                    manifest = yaml.safe_load((run_dir / 'run.yaml').read_text())
                    self.assertEqual(publication_notices.vendor_pinned(manifest, run_dir=run_dir), expected)

    def test_comparison_page_names_vendor_placement_for_unpinned_and_pinned_arms(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            out_unpinned = tmp / 'unpinned.html'
            mkl_u = test_comparison.write_run(
                tmp / 'mkl_u', 'mkl', test_comparison.mkl_set(10.0, 12.0, 20.0),
                harness={'commit': UNPINNED_HARNESS, 'dirty': False},
            )
            ob_u = test_comparison.write_run(
                tmp / 'ob_u', 'openblas',
                [test_comparison.cell('lu', 'colmat', 10.0),
                 test_comparison.cell('lu', 'lapack-openblas', 25.0)],
                harness={'commit': UNPINNED_HARNESS, 'dirty': False},
            )
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(gen_comparison.main([
                    '--mkl', str(mkl_u), '--openblas', str(ob_u), '--out', str(out_unpinned),
                ]), 0)
            page_u = out_unpinned.read_text()
            self.assertIn(publication_notices.UNPINNED_VENDOR_SENTENCE, page_u)
            self.assertIn('vendor thread placement (MKL <code>lapack-mkl</code>)', page_u)
            self.assertIn('vendor thread placement (OpenBLAS <code>lapack-openblas</code>)', page_u)
            self.assertIn('thread counts <code>8T</code>', page_u)
            self.assertIn('vendor dynamic thread adjustment is unchanged', page_u)
            self.assertNotIn('AOCL', page_u)

            out_pinned = tmp / 'pinned.html'
            mkl_p = test_comparison.write_run(
                tmp / 'mkl_p', 'mkl', test_comparison.mkl_set(10.0, 12.0, 20.0),
                harness={'commit': PINNED_HARNESS, 'dirty': False},
            )
            ob_p = test_comparison.write_run(
                tmp / 'ob_p', 'openblas',
                [test_comparison.cell('lu', 'colmat', 10.0),
                 test_comparison.cell('lu', 'lapack-openblas', 25.0)],
                harness={'commit': PINNED_HARNESS, 'dirty': False},
            )
            ao_p = test_comparison.write_run(
                tmp / 'ao_p', 'aocl',
                [test_comparison.cell('lu', 'colmat', 10.0),
                 test_comparison.cell('lu', 'lapack-aocl', 22.0)],
                harness={'commit': PINNED_HARNESS, 'dirty': False},
            )
            for run_dir in (mkl_p, ob_p, ao_p):
                _guard(run_dir, 8)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(gen_comparison.main([
                    '--mkl', str(mkl_p), '--openblas', str(ob_p), '--aocl', str(ao_p),
                    '--out', str(out_pinned),
                ]), 0)
            page_p = out_pinned.read_text()
            self.assertNotIn(publication_notices.UNPINNED_VENDOR_SENTENCE, page_p)
            self.assertIn('Intel OpenMP worker threads pinned one per CPU via <code>OMP_PLACES</code> and <code>OMP_PROC_BIND=close</code>', page_p)
            self.assertIn('pthread worker threads (including caller) pinned one per CPU via <code>sched_setaffinity</code>', page_p)
            self.assertIn('GNU OpenMP worker threads pinned one per CPU via <code>OMP_PLACES</code> and <code>OMP_PROC_BIND=close</code>', page_p)
            self.assertIn('thread counts <code>8T</code>', page_p)
            self.assertIn('vendor dynamic thread adjustment is unchanged', page_p)

    def test_gen_site_provenance_and_vendor_section_reflect_placement_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            unpinned_arm = tmp / 'unpinned-mkl'
            unpinned_arm.mkdir()
            (unpinned_arm / 'run.yaml').write_text(
                yaml.safe_dump(_manifest('mkl', threads=(1, 4, 8), harness=UNPINNED_HARNESS), sort_keys=False)
            )
            prov_u = gen_site.provenance_html({'mkl': unpinned_arm}, repo=tmp / 'no-repo')
            self.assertIn(publication_notices.UNPINNED_VENDOR_SENTENCE, prov_u)
            self.assertIn('thread counts <code>1T, 4T, 8T</code>', prov_u)
            self.assertIn('vendor dynamic thread adjustment is unchanged', prov_u)

            pinned_arm = _vendor_run(tmp / 'pinned-aocl', 'aocl', (4, 8, 16))
            _guard(pinned_arm, 4, 8, 16)
            prov_p = gen_site.provenance_html({'aocl': pinned_arm}, repo=tmp / 'no-repo')
            self.assertNotIn(publication_notices.UNPINNED_VENDOR_SENTENCE, prov_p)
            self.assertIn('GNU OpenMP worker threads pinned one per CPU', prov_p)
            self.assertIn('thread counts <code>4T, 8T, 16T</code>', prov_p)
            self.assertIn('vendor dynamic thread adjustment is unchanged', prov_p)

            def fake_machine(harness):
                run_dir = _vendor_run(tmp / harness, 'mkl', (1, 4, 8), harness)
                if harness == PINNED_HARNESS:
                    _guard(run_dir, 1, 4, 8)
                arm = types.SimpleNamespace(
                    vendor='mkl',
                    manifest=yaml.safe_load((run_dir / 'run.yaml').read_text()),
                    run_dir=run_dir,
                )
                counts = {'win': 5, 'tie': 1, 'lose': 0, 'no_spread': 0, 'unresolved': 0, 'withdrawn': 0}
                vendor_data = {
                    'families': {'gemm': dict(counts, cells=[])},
                    'total': dict(counts),
                    # An unpinned arm shows only its single-thread row (the >1T rows are hidden
                    # from the vendor pages), so its section carries no pinned-rows notice.
                    'threads': [1, 4, 8] if harness == PINNED_HARNESS else [1],
                    'os_shared': [],
                    'date': '2026-12-25',
                    'commit': '7b9ad9af145a',
                    'behind': 0,
                    'provisional': False,
                    'below_baseline': [],
                    'min_ratio': 1.0,
                }
                return {
                    'profile': 'evo2-zen5-16c-smt-off',
                    'arch': 'AMD Zen 5',
                    'model': 'Ryzen AI MAX+ 395',
                    'cores': 16,
                    'simd': 'AVX-512',
                    'amd': True,
                    'arms': [arm],
                    'excluded': [],
                    'vendors': {'mkl': vendor_data},
                    'families': {'gemm': dict(counts, cells=[])},
                    'total': dict(counts),
                }

            sec_u = gen_site.vendor_section_html('mkl', [fake_machine(UNPINNED_HARNESS)], ['gemm'], {})
            self.assertNotIn(publication_notices.UNPINNED_VENDOR_SENTENCE, sec_u)
            self.assertNotIn(gen_site.PINNED_MULTITHREAD_NOTICE, sec_u)

            sec_p = gen_site.vendor_section_html('mkl', [fake_machine(PINNED_HARNESS)], ['gemm'], {})
            self.assertNotIn(publication_notices.UNPINNED_VENDOR_SENTENCE, sec_p)
            self.assertIn(html.escape(gen_site.PINNED_MULTITHREAD_NOTICE), sec_p)

    def test_publish_report_shim_installs_publication_notices_header(self):
        captured = {}

        def fake_main(argv, root=None):
            captured['header'] = publish_shim._toolkit_publish_report.page_header
            captured['joined_header'] = publish_shim._toolkit_publish_report.joined_page_header
            captured['argv'] = argv
            captured['root'] = root
            return 0

        with mock.patch.object(publish_shim, 'guarded', return_value=None), \
             mock.patch.object(publish_shim, 'main', side_effect=fake_main):
            rc = publish_shim.run_publish(['data/results/example'], root=ROOT)
        self.assertEqual(rc, 0)
        self.assertIs(captured['header'].func, publication_notices.header_for)
        self.assertEqual(captured['header'].keywords, {'root': ROOT})
        self.assertIs(captured['joined_header'].func,
                      publication_notices.joined_header_for)
        self.assertEqual(captured['joined_header'].keywords, {'root': ROOT})


if __name__ == '__main__':
    unittest.main()

"""Run with --write to regenerate notices, otherwise run campaign-check-generated."""
import csv
import functools
import html
import pathlib
import subprocess
import sys

import yaml

from campaign_toolkit import check_generated, descriptor
from campaign_toolkit import publish_report as _publish_report
from campaign_toolkit.campaign import page_sources, record_pages
from campaign_toolkit.publish_report import page_header as _base_page_header

_base_joined_page_header = _publish_report.joined_page_header

ROOT = pathlib.Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import merged_runs  # noqa: E402

UNPINNED_FAER_NOTICE = '> faer workers were not pinned; to be measured again.\n\n'
RE_RECORD_NOTICE = ('> These rows were re-recorded with pinned worker threads, '
                    'replacing the earlier unpinned rows.\n\n')
UNPINNED_VENDOR_SENTENCE = 'Our harness did not pin the vendor workers for these rows.'

VENDOR_DISPLAY = {
    'mkl': 'MKL',
    'openblas': 'OpenBLAS',
    'aocl': 'AOCL',
}

_VENDOR_POLICY = {
    'mkl': {
        'pinned_threads_md': (
            'MKL (`lapack-mkl`) Intel OpenMP worker threads pinned one per CPU '
            'via `OMP_PLACES` and `OMP_PROC_BIND=close`'
        ),
        'pinned_threads_html': (
            'Intel OpenMP worker threads pinned one per CPU '
            'via <code>OMP_PLACES</code> and <code>OMP_PROC_BIND=close</code>'
        ),
        'thread_setting_md': '`omp_set_num_threads`, verified via `mkl_get_max_threads`',
        'thread_setting_html': '<code>omp_set_num_threads</code>, verified via <code>mkl_get_max_threads</code>',
        'pinned_thread_setting_md': '`omp_set_num_threads`, verified via `mkl_get_max_threads`',
        'pinned_thread_setting_html': '<code>omp_set_num_threads</code>, verified via <code>mkl_get_max_threads</code>',
        'dynamic_md': (
            'vendor dynamic thread adjustment is unchanged '
            '(`OMP_DYNAMIC` and `MKL_DYNAMIC` not overridden)'
        ),
        'dynamic_html': (
            'vendor dynamic thread adjustment is unchanged '
            '(<code>OMP_DYNAMIC</code> and <code>MKL_DYNAMIC</code> not overridden)'
        ),
    },
    'aocl': {
        'pinned_threads_md': (
            'AOCL (`lapack-aocl`) GNU OpenMP worker threads pinned one per CPU '
            'via `OMP_PLACES` and `OMP_PROC_BIND=close`'
        ),
        'pinned_threads_html': (
            'GNU OpenMP worker threads pinned one per CPU '
            'via <code>OMP_PLACES</code> and <code>OMP_PROC_BIND=close</code>'
        ),
        'thread_setting_md': '`omp_set_num_threads`, verified across OpenMP, BLIS, and libflame',
        'thread_setting_html': '<code>omp_set_num_threads</code>, verified across OpenMP, BLIS, and libflame',
        'pinned_thread_setting_md': '`omp_set_num_threads`, verified across OpenMP, BLIS, and libflame',
        'pinned_thread_setting_html': '<code>omp_set_num_threads</code>, verified across OpenMP, BLIS, and libflame',
        'dynamic_md': 'vendor dynamic thread adjustment is unchanged (`OMP_DYNAMIC` not overridden)',
        'dynamic_html': 'vendor dynamic thread adjustment is unchanged (<code>OMP_DYNAMIC</code> not overridden)',
    },
    'openblas': {
        'pinned_threads_md': (
            'OpenBLAS (`lapack-openblas`) pthread worker threads (including caller) '
            'pinned one per CPU via `sched_setaffinity`'
        ),
        'pinned_threads_html': (
            'pthread worker threads (including caller) '
            'pinned one per CPU via <code>sched_setaffinity</code>'
        ),
        'thread_setting_md': '`openblas_set_num_threads`, verified via `openblas_get_num_threads`',
        'thread_setting_html': '<code>openblas_set_num_threads</code>, verified via <code>openblas_get_num_threads</code>',
        'pinned_thread_setting_md': (
            '`OPENBLAS_NUM_THREADS` and `openblas_set_num_threads` with `OPENBLAS_MAIN_FREE=1`, '
            'verified via `openblas_get_num_threads`'
        ),
        'pinned_thread_setting_html': (
            '<code>OPENBLAS_NUM_THREADS</code> and <code>openblas_set_num_threads</code> '
            'with <code>OPENBLAS_MAIN_FREE=1</code>, verified via <code>openblas_get_num_threads</code>'
        ),
        'dynamic_md': 'vendor dynamic thread adjustment is unchanged',
        'dynamic_html': 'vendor dynamic thread adjustment is unchanged',
    },
}


def vendor_name(manifest):
    """Lowercased vendor arm name (`mkl`, `openblas`, `aocl`), or None when absent/`none`."""
    raw = str((manifest.get('vendor') or {}).get('name') or '').strip().lower()
    return raw if raw and raw != 'none' else None


def thread_counts(manifest, measured_budgets=None):
    """Sorted unique integer thread counts used by a run."""
    threads = manifest.get('threads') or {}
    raw = threads.get('counts')
    if not raw:
        raw = measured_budgets if measured_budgets is not None else (threads.get('cpu_sets') or {}).keys()
    counts = []
    for item in raw or ():
        try:
            counts.append(int(item))
        except (TypeError, ValueError):
            pass
    return sorted(set(counts))


def has_multithread_vendor(manifest, measured_budgets=None):
    """True when the manifest describes a vendor arm with any thread count above 1."""
    return vendor_name(manifest) is not None and any(t > 1 for t in thread_counts(manifest, measured_budgets))


@functools.lru_cache(maxsize=None)
def _commit_vendor_placement_state(repo_root, commit):
    """Return whether the known commit supports vendor placement, or None if unavailable."""
    if not commit:
        return None
    try:
        has_file = subprocess.run(
            ['git', '-C', str(repo_root), 'cat-file', '-e', f'{commit}:fbench/src/vendor_placement.rs'],
            capture_output=True,
        )
        if has_file.returncode == 0:
            return True
        has_commit = subprocess.run(
            ['git', '-C', str(repo_root), 'cat-file', '-e', f'{commit}^{{commit}}'],
            capture_output=True,
        )
        if has_commit.returncode == 0:
            return False
    except OSError:
        return None
    return None


def vendor_pinned(manifest, repo_root=ROOT, run_dir=None, measured_budgets=None):
    """Require matching guard evidence for successful vendor rows at every reported width."""
    vendor = vendor_name(manifest)
    counts = {str(t) for t in thread_counts(manifest, measured_budgets)}
    if vendor is None or run_dir is None or not counts:
        return False
    for commit in merged_runs.harness_commits(manifest, run_dir):
        if _commit_vendor_placement_state(str(pathlib.Path(repo_root).resolve()), str(commit or '').strip()) is False:
            return False

    covered = set()
    for result in manifest.get('result_files') or ():
        path = pathlib.Path(run_dir) / result
        try:
            with path.open(newline='') as handle:
                widths = {row.get('threads') for row in csv.DictReader(handle)
                          if row.get('row') == f'lapack-{vendor}' and row.get('status') == 'ok'} & counts
            if not widths:
                continue
            log = path.with_suffix('.guard').read_text(errors='replace')
        except OSError:
            return False
        for width in widths:
            if not any(line.startswith(f'CELL child threads={width} rayon=0 ')
                       and line.partition(' vendor_workers=')[2] for line in log.splitlines()):
                return False
        covered.update(widths)
    return covered == counts


def _policy_for(vendor):
    if vendor in _VENDOR_POLICY:
        return _VENDOR_POLICY[vendor]
    label = VENDOR_DISPLAY.get(vendor, vendor)
    esc = html.escape(label)
    row_esc = html.escape(f'lapack-{vendor}')
    return {
        'pinned_threads_md': f'{label} (`lapack-{vendor}`) worker threads pinned one per CPU of the process mask',
        'pinned_threads_html': f'{esc} (<code>{row_esc}</code>) worker threads pinned one per CPU of the process mask',
        'thread_setting_md': 'vendor thread-count setter',
        'thread_setting_html': 'vendor thread-count setter',
        'pinned_thread_setting_md': 'vendor thread-count setter',
        'pinned_thread_setting_html': 'vendor thread-count setter',
        'dynamic_md': 'vendor dynamic thread adjustment is unchanged',
        'dynamic_html': 'vendor dynamic thread adjustment is unchanged',
    }


def live_vendor_thread_facts(manifest, run_dir, vendor):
    """How often a vendor chose fewer live workers than requested, from the CSV rows.

    A kernel may retire workers after a timed call; the row records the live count in
    `vendor_live_threads` while `vendor_threads` stays the requested budget. Returns None when
    no vendor row recorded fewer live workers (or the column is absent).
    """
    if run_dir is None or vendor is None:
        return None
    fewer = 0
    counts = {}
    for rel in manifest.get('result_files') or ():
        path = pathlib.Path(run_dir) / rel
        try:
            with path.open(newline='') as handle:
                for row in csv.DictReader(handle):
                    if row.get('row') != f'lapack-{vendor}' or row.get('status') != 'ok':
                        continue
                    raw = row.get('vendor_live_threads')
                    if raw in (None, ''):
                        continue
                    try:
                        live = int(raw)
                        requested = int(row.get('threads') or 0)
                    except (TypeError, ValueError):
                        continue
                    if requested and live < requested:
                        fewer += 1
                        counts.setdefault(requested, set()).add(live)
        except OSError:
            continue
    if not fewer:
        return None
    return {'fewer': fewer, 'counts': counts}


def _live_vendor_sentence(info, html_mode=False):
    facts = info.get('live_threads')
    if not facts:
        return ''
    parts = ', '.join(
        f'{min(lives)} of {width} at {width}T'
        for width, lives in sorted(facts['counts'].items())
    )
    label = html.escape(info['label']) if html_mode else info['label']
    if html_mode:
        return (f' {label} chose fewer live worker threads than requested in '
                f'{facts["fewer"]} row(s) ({html.escape(parts)}); recorded per row in '
                f'<code>vendor_live_threads</code>.')
    return (f' {label} chose fewer live worker threads than requested in {facts["fewer"]} '
            f'row(s) ({parts}); recorded per row in `vendor_live_threads`.')


def harness_by_budget(manifest, run_dir):
    """[(short commit, '1T, 4T')] when a merged run's budgets have different harnesses, else []."""
    groups = merged_runs.grouped(merged_runs.budget_identity(manifest, run_dir), 'harness_commit')
    return [(commit[:12], merged_runs.label(counts)) for commit, counts in groups] if len(groups) > 1 else []


def vendor_placement_info(manifest, repo_root=ROOT, run_dir=None, measured_budgets=None):
    """Structured vendor-placement metadata for runs with >1T vendor rows, else None."""
    vendor = vendor_name(manifest)
    counts = thread_counts(manifest, measured_budgets)
    if vendor is None or not any(t > 1 for t in counts):
        return None
    pinned = vendor_pinned(manifest, repo_root=repo_root, run_dir=run_dir,
                           measured_budgets=measured_budgets)
    commit = str((manifest.get('harness') or {}).get('commit') or '').strip()
    return {
        'vendor': vendor,
        'label': VENDOR_DISPLAY.get(vendor, vendor),
        'row': f'lapack-{vendor}',
        'pinned': pinned,
        'counts': counts,
        'counts_text': ', '.join(f'{t}T' for t in counts),
        'harness': commit[:12] if commit else '',
        'harness_by_budget': harness_by_budget(manifest, run_dir),
        'policy': _policy_for(vendor),
        'live_threads': live_vendor_thread_facts(manifest, run_dir, vendor),
    }


def _vendor_placement_markdown_from_info(info):
    """Markdown blockquote notice for structured vendor-placement `info`, or '' when absent."""
    if info is None:
        return ''
    policy = info['policy']
    harness = f", harness `{info['harness']}`" if info['harness'] else ''
    harness_paren = f" (harness `{info['harness']}`)" if info['harness'] else ''
    if info['harness_by_budget']:
        by_budget = '; '.join(f'`{commit}` at {counts}' for commit, counts in info['harness_by_budget'])
        harness, harness_paren = f', harness {by_budget}', f' (harness {by_budget})'
    live = _live_vendor_sentence(info)
    if info['pinned']:
        return (
            f"> Vendor thread placement: {policy['pinned_threads_md']}{harness_paren}; "
            f"thread counts: `{info['counts_text']}` ({policy['pinned_thread_setting_md']}); "
            f"{policy['dynamic_md']}.{live}\n\n"
        )
    return (
        f"> {UNPINNED_VENDOR_SENTENCE} "
        f"Vendor thread placement: none pinned ({info['label']} `{info['row']}`{harness}); "
        f"thread counts: `{info['counts_text']}` ({policy['thread_setting_md']}); "
        f"{policy['dynamic_md']}.{live}\n\n"
    )


def vendor_placement_markdown(manifest, repo_root=ROOT, run_dir=None, measured_budgets=None):
    """Markdown blockquote notice for published pages with >1T vendor rows, or '' for 1T-only/no-vendor."""
    info = vendor_placement_info(manifest, repo_root=repo_root, run_dir=run_dir,
                                 measured_budgets=measured_budgets)
    return _vendor_placement_markdown_from_info(info)


def _joined_harness_by_budget(sources):
    """[(short commit, '1T, 4T')] when the joined runs' budgets used different harnesses, else []."""
    identity = {}
    for manifest, run_dir in sources:
        identity.update(merged_runs.budget_identity(manifest, run_dir))
    groups = merged_runs.grouped(identity, 'harness_commit')
    return [(commit[:12], merged_runs.label(counts)) for commit, counts in groups] if len(groups) > 1 else []


def _joined_live_vendor_thread_facts(sources, vendor):
    """Merge `live_vendor_thread_facts` over every constituent run of a joined page."""
    fewer = 0
    counts = {}
    for manifest, run_dir in sources:
        facts = live_vendor_thread_facts(manifest, run_dir, vendor)
        if not facts:
            continue
        fewer += facts['fewer']
        for width, lives in facts['counts'].items():
            counts.setdefault(width, set()).update(lives)
    return {'fewer': fewer, 'counts': counts} if fewer else None


def _joined_vendor_placement_info(sources, repo_root=ROOT):
    """Structured vendor-placement metadata over all constituent runs of a joined page."""
    vendor = None
    commit = ''
    for manifest, _ in sources:
        vendor = vendor or vendor_name(manifest)
        commit = commit or str((manifest.get('harness') or {}).get('commit') or '').strip()
    counts = sorted({t for manifest, _ in sources for t in thread_counts(manifest)})
    if vendor is None or not any(t > 1 for t in counts):
        return None
    pinned = all(vendor_pinned(manifest, repo_root=repo_root, run_dir=run_dir)
                 for manifest, run_dir in sources)
    return {
        'vendor': vendor,
        'label': VENDOR_DISPLAY.get(vendor, vendor),
        'row': f'lapack-{vendor}',
        'pinned': pinned,
        'counts': counts,
        'counts_text': ', '.join(f'{t}T' for t in counts),
        'harness': commit[:12] if commit else '',
        'harness_by_budget': _joined_harness_by_budget(sources),
        'policy': _policy_for(vendor),
        'live_threads': _joined_live_vendor_thread_facts(sources, vendor),
    }


def joined_vendor_placement_markdown(sources, repo_root=ROOT):
    """Vendor placement notice for a joined page, computed over every constituent run."""
    return _vendor_placement_markdown_from_info(
        _joined_vendor_placement_info(sources, repo_root=repo_root))


def vendor_placement_html_item(manifest, repo_root=ROOT, run_dir=None, measured_budgets=None):
    """HTML list-item content (without `<li>`) naming vendor placement, thread counts, and dynamic policy."""
    info = vendor_placement_info(manifest, repo_root=repo_root, run_dir=run_dir,
                                 measured_budgets=measured_budgets)
    if info is None:
        return None
    policy = info['policy']
    label = html.escape(info['label'])
    row = html.escape(info['row'])
    counts = html.escape(info['counts_text'])
    harness = f" (harness <code>{html.escape(info['harness'])}</code>)" if info['harness'] else ''
    if info['harness_by_budget']:
        harness = ' (harness ' + '; '.join(f'<code>{html.escape(commit)}</code> at {counts}'
                                           for commit, counts in info['harness_by_budget']) + ')'
    live = _live_vendor_sentence(info, html_mode=True)
    if info['pinned']:
        return (
            f"vendor thread placement ({label} <code>{row}</code>): "
            f"{policy['pinned_threads_html']}{harness}; "
            f"thread counts <code>{counts}</code> ({policy['pinned_thread_setting_html']}); "
            f"{policy['dynamic_html']}.{live}"
        )
    return (
        f"vendor thread placement ({label} <code>{row}</code>): "
        f"<strong>{html.escape(UNPINNED_VENDOR_SENTENCE)}</strong> "
        f"None pinned{harness}; "
        f"thread counts <code>{counts}</code> ({policy['thread_setting_html']}); "
        f"{policy['dynamic_html']}.{live}"
    )


def _unpinned_faer_runs(root):
    listing = pathlib.Path(root) / 'benchmarks/unpinned-faer-runs.txt'
    if not listing.is_file():
        return set()
    groups = listing.read_text().splitlines()
    return {f'{suite}/{run}' for suite, *runs in map(str.split, groups) for run in runs}


def header_for(run_rel, root=ROOT):
    """Full publication header for `run_rel`: source comment plus faer/vendor placement notices."""
    root = pathlib.Path(root)
    run_rel = pathlib.Path(run_rel)
    out = _base_page_header(run_rel)
    if run_rel.as_posix() in _unpinned_faer_runs(root):
        out += UNPINNED_FAER_NOTICE
    run_dir = root / run_rel
    manifest_path = run_dir / 'run.yaml'
    if manifest_path.is_file():
        manifest = yaml.safe_load(manifest_path.read_text()) or {}
        if (merged_runs.load_record(run_dir) or {}).get('re_record'):
            out += RE_RECORD_NOTICE
        out += vendor_placement_markdown(manifest, repo_root=root, run_dir=run_dir)
    return out


def joined_header_for(run_rels, root=ROOT):
    """Full publication header for a joined page: source comment plus vendor placement notice."""
    root = pathlib.Path(root)
    run_rels = [pathlib.Path(rel) for rel in run_rels]
    out = _base_joined_page_header(run_rels)
    sources = []
    for run_rel in run_rels:
        run_dir = root / run_rel
        manifest_path = run_dir / 'run.yaml'
        if manifest_path.is_file():
            sources.append((yaml.safe_load(manifest_path.read_text()) or {}, run_dir))
    if sources:
        out += joined_vendor_placement_markdown(sources, repo_root=root)
    return out


def main(argv=None, root=ROOT):
    root = pathlib.Path(root)
    argv = sys.argv[1:] if argv is None else list(argv)
    header = functools.partial(header_for, root=root)
    joined_header = functools.partial(joined_header_for, root=root)
    if argv == ['--check']:
        argv = ['--base', 'origin/main', '--no-index']
    if argv != ['--write']:
        check_generated.page_header = header
        _publish_report.joined_page_header = joined_header
        # A merged run's report states harness, binary and observer per thread budget.
        check_generated.report_run.render = merged_runs.render
        return check_generated.main(argv=argv, root=root)
    d = descriptor.set_root(root)
    _publish_report.joined_page_header = joined_header
    check_generated.report_run.render = merged_runs.render
    for page in record_pages(root / d.data['result_dir']):
        sources = page_sources(page)
        if not sources:
            continue
        if len(sources) == 1:
            run = sources[0].relative_to(root)
            expected = header(run).encode() + (sources[0] / 'report.md').read_bytes()
        else:
            _, _, _, content = _publish_report.render_joined_page(
                sources, exact_declaration=False, check_coverage=False)
            expected = content.encode()
        if page.read_bytes() != expected:
            page.write_bytes(expected)
    return 0


if __name__ == '__main__':
    sys.exit(main())

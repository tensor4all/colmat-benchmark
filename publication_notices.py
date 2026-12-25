"""Run with --write to regenerate notices, otherwise run campaign-check-generated."""
import pathlib
import sys

from campaign_toolkit import check_generated, descriptor
from campaign_toolkit.campaign import page_source, record_pages
from campaign_toolkit.publish_report import page_header

def main():
    root = pathlib.Path(__file__).resolve().parent
    groups = (root / 'benchmarks/unpinned-faer-runs.txt').read_text().splitlines()
    affected = {f'{suite}/{run}' for suite, *runs in map(str.split, groups) for run in runs}

    def header(run):
        notice = '> faer workers were not pinned; to be measured again.\n\n'
        return page_header(run) + (notice if run.as_posix() in affected else '')

    if sys.argv[1:] != ['--write']:
        check_generated.page_header = header
        return check_generated.main(root=root)
    d = descriptor.set_root(root)
    for page in record_pages(root / d.data['result_dir']):
        source = page_source(page)
        if source and (run := source.relative_to(root)).as_posix() in affected:
            page.write_bytes(header(run).encode() + (source / 'report.md').read_bytes())

if __name__ == '__main__':
    sys.exit(main())

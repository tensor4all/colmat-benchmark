#!/usr/bin/env python3
"""Merge the chunks of one recording into one run directory.

    scripts/merge_chunks.py OUT_DIR CHUNK_DIR... [--re-record]     # write OUT_DIR
    scripts/merge_chunks.py --check OUT_DIR...                     # rebuild and compare, write nothing

A recording that does not fit one Slurm job is split into chunks by thread budget and by regime or
family. Each chunk is a complete run directory of its own. This joins them; it computes no timing:

- every measured CSV, sidecar and guard log is copied byte for byte. A cell whose families were split
  over two chunks has its CSV rows and guard logs concatenated in chunk order, and its frequency
  sidecars kept apart as `<cell>.chunk<N>.freq.csv`;
- `run.yaml` is the manifest of the last chunk at the widest budget, with the thread sets, allocation,
  frequency, file lists and populations of all chunks. Frequency minimum, mean, counts and maximum
  temperature are exact. The chunk manifests hold busy-CPU statistics the raw sidecars cannot
  reproduce, so a merged *median* is the sample-weighted median of the cell medians (per budget) and
  the sample-weighted mean of those (whole run);
- `merge.json` names the chunks and, per thread budget, the harness commit, binary and observer
  (`merged_runs.py`), because the manifest has room for one of each;
- `report.md` is rendered from the result.

It refuses chunks that differ in anything a merged page states once (library, upstream, vendor, host,
toolkit, timing policy, guards), and a budget whose own chunks disagree on harness, binary or observer.
"""
import argparse
import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from campaign_toolkit import campaign, descriptor, report_run  # noqa: E402
from campaign_toolkit.hostinfo import parse_cpu_list  # noqa: E402

import merged_runs  # noqa: E402

LOADER = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
SAME = ('target_profile', 'suite_id', 'suite_file', 'suite_sha256', 'library', 'upstream', 'harness_env',
        'toolkit', 'host', 'build', 'timing_policy', 'invalidated_by')
# Copied from the base chunk: they describe one build, and `merge.json` says which budgets it covers.
BUILD_FILES = ('binary-info.txt', 'build-info.json', 'link-preflight.json')
ORIGINAL_HARNESS = re.compile(r'^- original measuring harness: ([0-9a-f]{40})$', re.M)


class Chunk:
    def __init__(self, path):
        self.dir = pathlib.Path(path)
        self.name = self.dir.name
        self.manifest = yaml.load((self.dir / 'run.yaml').read_text(), Loader=LOADER)
        counts = self.manifest['threads']['counts']
        if len(counts) != 1:
            sys.exit(f'ERROR: chunk {self.name} measured {counts}; a chunk holds one thread budget')
        if self.manifest.get('failed_cells'):
            sys.exit(f'ERROR: chunk {self.name} has failed cells; it is recorded, not published')
        self.threads = counts[0]

    def frequency(self):
        return self.manifest['threads']['frequency']['rows'][str(self.threads)]


def require_same(chunks):
    first = chunks[0]
    for chunk in chunks[1:]:
        for field in SAME:
            if chunk.manifest.get(field) != first.manifest.get(field):
                sys.exit(f'ERROR: {field} differs between {first.name} and {chunk.name}')
        for field, drop in (('vendor', 'procs'), ('guards', 'logs')):
            one, two = ({k: v for k, v in c.manifest[field].items() if k != drop} for c in (first, chunk))
            if one != two:
                sys.exit(f'ERROR: {field} differs between {first.name} and {chunk.name}')


def budget_record(chunks):
    """The identity every chunk of one budget shares; refused when they do not."""
    seen = []
    for chunk in chunks:
        observer = {k: v for k, v in chunk.manifest['threads']['observer'].items()
                    if k in ('affinity', 'caveat')}
        if 'caveat' in observer:
            observer['caveat'] = observer['caveat'].removeprefix('observer unavailable: ')
        elif (set(parse_cpu_list(observer['affinity']))
              & set(parse_cpu_list(chunk.manifest['threads']['cpu_sets'][str(chunk.threads)]))):
            sys.exit(f'ERROR: {chunk.name} ran its observer on a measured CPU and records no caveat')
        seen.append({'harness_commit': chunk.manifest['harness']['commit'],
                     'binary_sha256': chunk.manifest['binary']['sha256'], 'observer': observer})
    if any(one != seen[0] for one in seen):
        sys.exit(f'ERROR: the {chunks[0].threads}T chunks {", ".join(c.name for c in chunks)} differ in '
                 'harness, binary or observer; a budget has one of each')
    return seen[0]


def chunk_record(chunk):
    out = {'run': chunk.name, 'threads': chunk.threads}
    note = chunk.dir / 'REVALIDATED.md'
    if note.is_file():
        found = ORIGINAL_HARNESS.search(note.read_text())
        if not found:
            sys.exit(f'ERROR: {note} names no original measuring harness')
        out['measured_at_harness'] = found.group(1)
    return out


def merge_populations(chunks, vendor):
    """The populations the chunks cover, in the suite's own order of regimes and families."""
    descriptor.set_root(ROOT)
    _path, suite = campaign.find_suite(chunks[0].manifest['suite_id'])
    covered = {}
    for chunk in chunks:
        for population in chunk.manifest['run_spec']['populations']:
            covered.setdefault((chunk.threads, population['regime']), []).append(population)
    out = []
    for declared in campaign.populations(suite, vendor):
        regime, per_budget = declared['regime'], []
        for threads in sorted({c.threads for c in chunks}):
            parts = covered.pop((threads, regime), [])
            families = {f for part in parts for f in part['families']}
            if any((part['n'], part['batch']) != (parts[0]['n'], parts[0]['batch']) for part in parts):
                sys.exit(f'ERROR: the {threads}T chunks measured different shapes of {regime}')
            per_budget.append({'regime': regime, 'families': [f for f in declared['families'] if f in families],
                               'n': parts[0]['n'], 'batch': parts[0]['batch']} if parts else None)
        if any(p != per_budget[0] for p in per_budget):
            sys.exit(f'ERROR: the thread budgets do not cover the same {regime} cells')
        if per_budget[0]:
            out.append(per_budget[0])
    if covered:
        sys.exit(f'ERROR: the suite does not declare {sorted(covered)}')
    return out, suite


def with_crlf(data):
    """The verification CSVs as `csv.writer` writes them (the merged runs were published this way)."""
    return data.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')


def join_csv(parts):
    header = parts[0].split(b'\n', 1)[0]
    if any(part.split(b'\n', 1)[0] != header for part in parts):
        sys.exit('ERROR: the chunks of one cell wrote different CSV columns')
    return parts[0] + b''.join(part.split(b'\n', 1)[1] for part in parts[1:])


def merge_files(chunks):
    """({file name: bytes}, {(chunk name, sidecar): merged sidecar}) of the measured evidence."""
    owners = {}
    for chunk in chunks:
        manifest = chunk.manifest
        for name in manifest['result_files']:
            owners.setdefault(name, []).append(chunk)
        for name in manifest['verification_files']:
            owners.setdefault(name, []).append(chunk)
    files, sidecars = {}, {}
    for name, holders in owners.items():
        parts = [(c.dir / name).read_bytes() for c in holders]
        verify = name.startswith('verify-')
        files[name] = with_crlf(join_csv(parts)) if verify else join_csv(parts)
        affinity = {(c.dir / f'{name}.affinity').read_bytes() for c in holders}
        if len(affinity) != 1:
            sys.exit(f'ERROR: the chunks of {name} ran on different CPUs')
        files[f'{name}.affinity'] = affinity.pop()
        if verify:
            continue
        cell = name.removesuffix('.csv')
        files[f'{cell}.guard'] = b''.join((c.dir / f'{cell}.guard').read_bytes() for c in holders)
        for number, chunk in enumerate(holders, 1):
            source = f'{cell}.freq.csv'
            merged = source if len(holders) == 1 else f'{cell}.chunk{number}.freq.csv'
            sidecars[(chunk.name, source)] = merged
            files[merged] = (chunk.dir / source).read_bytes()
    return files, sidecars


def cell_order(regimes, threads):
    """The merged order of cells: round, regime, thread budget."""
    def key(name):
        found = re.match(r'(?:run(\d+)|verify)-(.+)-(\d+)t\.(?:chunk(\d+)\.)?', name)
        return (int(found[1] or 0), regimes.index(found[2]), threads.index(int(found[3])), int(found[4] or 0))
    return key


def weighted_median(pairs):
    pairs = sorted(pairs)
    half, seen = sum(n for _, n in pairs) / 2, 0
    for value, n in pairs:
        seen += n
        if seen >= half:
            return value


def merge_frequency(by_budget, sidecars, order):
    rows, below = {}, []
    for threads, chunks in by_budget.items():
        parts = [c.frequency() for c in chunks]
        cells = [m for part in parts for m in part['cell_measurements']]
        total = sum(m['sample_count'] for m in cells)
        samples, problems = [], []
        for chunk, part in zip(chunks, parts):
            rename = {s: sidecars[(chunk.name, s)] for s in part['samples']}
            samples += rename.values()
            problems += [rename[p.split(': ', 1)[0]] + ': ' + p.split(': ', 1)[1] for p in part['problems']]
        rows[str(threads)] = {
            **{k: parts[0][k] for k in ('cpus', 'observer_cpus', 'observer_source', 'unobserved', 'min_freq_khz')},
            'samples': sorted(samples, key=order),
            'cells': sum(part['cells'] for part in parts),
            'freq_khz': {
                'min': min(m['freq_khz']['min'] for m in cells),
                'median': weighted_median([(m['freq_khz']['median'], m['sample_count']) for m in cells]),
                'mean': round(sum(m['freq_khz']['mean'] * m['sample_count'] for m in cells) / total, 3)},
            'temp_max_c': max(part['temp_max_c'] for part in parts),
            'sample_count': total,
            'status': next((p['status'] for p in parts if p['status'] != 'ok'), 'ok'),
            'problems': sorted(problems, key=order),
            'frequency_below_floor': any(part['frequency_below_floor'] for part in parts),
            'below_floor_count': sum(part['below_floor_count'] for part in parts)}
        cells_below = [cell for c in chunks
                       for cell in c.manifest['threads']['frequency'].get('below_floor_cells') or []]
        below += sorted(cells_below, key=lambda cell: order(cell['cell'] + '.'))
    records = {t: chunks[0].manifest['threads']['frequency'] for t, chunks in by_budget.items()}
    sources = merged_runs.grouped({str(t): {'source': r['source']} for t, r in records.items()}, 'source')
    source = sources[0][0]
    if len(sources) > 1:
        busy = [t for text, counts in sources if 'only busy CPUs counted' in text for t in counts]
        every = [str(t) for t in by_budget if str(t) not in busy]
        source = (min((text for text, _ in sources), key=len)
                  + f' (chunked re-record: all-CPU readings at {merged_runs.label(every)}, busy-CPU-only '
                    f'counting at {merged_runs.label(busy)}; see the chunk manifests)')
    total = sum(r['sample_count'] for r in rows.values())
    first = next(iter(records.values()))
    return {'interval_s': first['interval_s'], 'source': source,
            'ok': all(c.manifest['threads']['frequency']['ok'] for cs in by_budget.values() for c in cs),
            'frequency_below_floor': any(r['frequency_below_floor'] for r in rows.values()),
            'below_floor_count': sum(r['below_floor_count'] for r in rows.values()),
            'min_freq_khz': first['min_freq_khz'],
            'freq_khz': {'min': min(r['freq_khz']['min'] for r in rows.values()),
                         **{k: round(sum(r['freq_khz'][k] * r['sample_count'] for r in rows.values()) / total, 3)
                            for k in ('median', 'mean')}},
            'below_floor_cells': below, 'rows': rows}


def merge_allocation(by_budget):
    first = next(iter(by_budget.values()))[0].manifest['threads']['allocation']
    rows = {}
    for threads, chunks in by_budget.items():
        parts = [c.manifest['threads']['allocation']['rows'][str(threads)] for c in chunks]
        if any({**p, 'cells': 0} != {**parts[0], 'cells': 0} for p in parts):
            sys.exit(f'ERROR: the {threads}T chunks recorded different CPU allocations')
        rows[str(threads)] = {**parts[0], 'cells': sum(p['cells'] for p in parts)}
    return {**first, 'ok': all(c.manifest['threads']['allocation']['ok']
                               for cs in by_budget.values() for c in cs), 'rows': rows}


def merged_observer(base, budgets):
    """The manifest's one observer block, worded per budget: each of its fields is a free string."""
    apart, shared = merged_runs.observer_split(budgets)
    if not (apart and shared):
        return base
    without = merged_runs.label([t for _, _, counts in shared for t in counts])
    said = [f'{cpus} at {merged_runs.label(counts)}' for cpus, counts in apart]
    return {'affinity': '; '.join(said + [f'{cpus} at {merged_runs.label(counts)}' for cpus, _, counts in shared]),
            'free_cpus': '; '.join(said + [f'none at {without}']),
            'source': base['source'],
            'caveat': f'at {without} only: ' + '; '.join(caveat for _, caveat, _ in shared)}


def build(chunk_dirs, re_record):
    """{file name: bytes} of the merged run directory, `report.md` excepted."""
    chunks = sorted((Chunk(d) for d in chunk_dirs), key=lambda c: c.name)
    require_same(chunks)
    counts = sorted({c.threads for c in chunks})
    by_budget = {t: [c for c in chunks if c.threads == t] for t in counts}
    base = by_budget[counts[-1]][-1]
    populations, suite = merge_populations(chunks, base.manifest['vendor']['name'])
    order = cell_order([p['regime'] for p in populations], counts)
    files, sidecars = merge_files(chunks)
    budgets = {str(t): budget_record(cs) for t, cs in by_budget.items()}
    record = {'schema': merged_runs.SCHEMA, 're_record': re_record,
              'chunks': [chunk_record(c) for c in chunks], 'budgets': budgets}
    results = sorted((n for n in files if re.fullmatch(r'run\d+-.*t\.csv', n)), key=order)
    verified = sorted((n for n in files if re.fullmatch(r'verify-.*t\.csv', n)), key=order)

    manifest = dict(base.manifest)
    manifest['timestamp'] = max(c.manifest['timestamp'] for c in chunks)
    manifest['command'] = (f"{base.manifest['command']} ; merged by scripts/merge_chunks.py from chunks: "
                           f"{', '.join(c.name for c in chunks)}; harness, binary and observer per thread "
                           f"budget are in {merged_runs.RECORD}")
    manifest['verification_files'] = verified
    manifest['threads'] = {**base.manifest['threads'], 'counts': counts,
                           'cpu_sets': {str(t): cs[0].manifest['threads']['cpu_sets'][str(t)]
                                        for t, cs in by_budget.items()},
                           'allocation': merge_allocation(by_budget),
                           'frequency': merge_frequency(by_budget, sidecars, order),
                           'observer': merged_observer(base.manifest['threads']['observer'], budgets)}
    manifest['guards'] = {**base.manifest['guards'], 'logs': [n.removesuffix('.csv') + '.guard' for n in results]}
    manifest['result_files'] = results
    spec = base.manifest['run_spec']
    covers = (campaign.same_populations(populations, campaign.populations(suite, manifest['vendor']['name']))
              and counts == campaign.threads_for(suite, manifest['target_profile'])
              and spec['dtypes'] == campaign.run_spec(suite)['dtypes'])
    manifest['run_spec'] = {**spec, 'populations': populations, 'covers_declared_suite': covers}

    files.update({name: (base.dir / name).read_bytes() for name in BUILD_FILES})
    files[merged_runs.RECORD] = (json.dumps(record, indent=2) + '\n').encode()
    files['run.yaml'] = yaml.safe_dump(manifest, sort_keys=False).encode()
    return files


def report(run_dir):
    manifest = yaml.load((run_dir / 'run.yaml').read_text(), Loader=LOADER)
    descriptor.set_root(ROOT)
    suite = report_run.declaration_for(manifest, exact=False)
    rows = report_run.read_rows([run_dir / name for name in manifest['result_files']])
    return merged_runs.render(manifest, suite, rows, run_dir).encode()


def check(out_dir):
    """[difference] between a committed merged run and what its chunks merge into now."""
    record = merged_runs.load_record(out_dir)
    if record is None:
        return [f'{out_dir}: no {merged_runs.RECORD}']
    files = build([out_dir.parent / c['run'] for c in record['chunks']], record['re_record'])
    present = {p.name for p in out_dir.iterdir()} - {'report.md'}
    errors = [f'{out_dir.name}/{name}: not written by the merge' for name in sorted(present - set(files))]
    errors += [f'{out_dir.name}/{name}: missing' for name in sorted(set(files) - present)]
    errors += [f'{out_dir.name}/{name}: differs from the merged chunks' for name in sorted(present & set(files))
               if (out_dir / name).read_bytes() != files[name]]
    if not errors and (out_dir / 'report.md').read_bytes() != report(out_dir):
        errors.append(f'{out_dir.name}/report.md: differs from the rendered report')
    return errors


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--check', action='store_true', help='compare the merged runs with their chunks')
    ap.add_argument('--re-record', action='store_true',
                    help='the chunks replace rows measured with unpinned workers; the page says so')
    ap.add_argument('out', type=pathlib.Path)
    ap.add_argument('dirs', nargs='*', type=pathlib.Path)
    args = ap.parse_args(argv)
    out = args.out.resolve()
    if args.check:
        errors = [e for d in [out, *(p.resolve() for p in args.dirs)] for e in check(d)]
        for error in errors:
            print(f'ERROR: {error}')
        print(f'checked {1 + len(args.dirs)} merged runs: {"FAILED" if errors else "ok"}')
        return 1 if errors else 0
    if not args.dirs:
        ap.error('name the chunk directories to merge')
    files = build(args.dirs, args.re_record)
    out.mkdir(parents=True, exist_ok=True)
    stale = {p.name for p in out.iterdir()} - set(files) - {'report.md'}
    if stale:
        sys.exit(f'ERROR: {out} holds files this merge does not write: {", ".join(sorted(stale)[:5])}')
    for name, data in files.items():
        (out / name).write_bytes(data)
    (out / 'report.md').write_bytes(report(out))
    print(f'merged {len(args.dirs)} chunks into {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())

"""Runs merged from chunks: what each thread budget was measured with.

A long recording can be split into chunks, one Slurm job each, and published as one run directory
(`scripts/merge_chunks.py`). A run manifest names one harness commit, one binary and one observer, and
the pinned toolkit's schema admits no second value, so a merged manifest alone would attribute one
chunk's identity to all of them. The merge therefore writes `merge.json` beside `run.yaml`: the chunks
by name, and per thread budget the harness commit, the binary and the observer its chunks recorded.
Everything that prints one of those three reads it from here (`budget_identity`), and `render` puts
the per-budget lines into the run's `report.md` in place of the toolkit's single ones.

A run without `merge.json` is an ordinary run: every budget has the manifest's own identity.
"""
import json
import pathlib

from campaign_toolkit import report_run

RECORD = 'merge.json'
SCHEMA = 'merged-run/1'
_toolkit_render = report_run.render


def load_record(run_dir):
    """The run's `merge.json`, or None for a run that was not merged from chunks."""
    path = pathlib.Path(run_dir) / RECORD if run_dir is not None else None
    if path is None or not path.is_file():
        return None
    record = json.loads(path.read_text())
    if record.get('schema') != SCHEMA:
        raise ValueError(f'{path}: schema {record.get("schema")!r}, expected {SCHEMA!r}')
    return record


def budget_identity(manifest, run_dir=None):
    """{thread budget: {harness_commit, binary_sha256, observer}} of a run, merged or not."""
    record = load_record(run_dir)
    if record is not None:
        return record['budgets']
    threads = manifest.get('threads') or {}
    one = {'harness_commit': (manifest.get('harness') or {}).get('commit'),
           'binary_sha256': (manifest.get('binary') or {}).get('sha256'),
           'observer': threads.get('observer') or {}}
    counts = {str(count) for count in [*(threads.get('counts') or ()), *(threads.get('cpu_sets') or ())]}
    return {count: one for count in counts}


def grouped(identity, field):
    """[(value, [budgets])]: the budgets that share a value, in thread order."""
    groups = []
    for count in sorted(identity, key=int):
        value = identity[count][field]
        for seen, counts in groups:
            if seen == value:
                counts.append(count)
                break
        else:
            groups.append((value, [count]))
    return groups


def harness_commits(manifest, run_dir=None):
    """The distinct harness commits a run was measured with, in thread order."""
    commits = [commit for commit, _ in grouped(budget_identity(manifest, run_dir), 'harness_commit')]
    return commits or [(manifest.get('harness') or {}).get('commit')]


def label(counts):
    """`1T, 4T, 8T`"""
    return ', '.join(f'{count}T' for count in counts)


def observer_split(identity):
    """([(affinity, budgets)] with an observer, [(affinity, caveat, budgets)] without one)."""
    apart, shared = [], []
    for observer, counts in grouped(identity, 'observer'):
        if observer.get('caveat'):
            shared.append((observer.get('affinity'), observer['caveat'], counts))
        else:
            apart.append((observer.get('affinity'), counts))
    return apart, shared


def _per_budget(identity, field):
    return '; '.join(f'{label(counts)} `{value}`' for value, counts in grouped(identity, field))


def _conditions(record):
    """{the toolkit line's prefix: a function from that line to the per-budget one}."""
    identity = record['budgets']
    lines = {}
    if len(grouped(identity, 'harness_commit')) > 1:
        remeasured = ''.join(
            f'; chunk `{chunk["run"]}` ({chunk["threads"]}T) was measured at '
            f'`{chunk["measured_at_harness"]}` and its manifest re-validated at the commit named here, '
            f'same binary'
            for chunk in record['chunks'] if chunk.get('measured_at_harness'))
        text = f'- harness commit, per thread budget: {_per_budget(identity, "harness_commit")}{remeasured}'
        lines['- harness commit: '] = lambda _line: text
    if len(grouped(identity, 'binary_sha256')) > 1:
        lines['- measured binary SHA-256: '] = lambda _line: (
            f'- measured binary SHA-256, per thread budget: {_per_budget(identity, "binary_sha256")}')
    apart, shared = observer_split(identity)
    if apart and shared:
        off = '; '.join(f'at {label(counts)} on CPUs `{cpus}`, off the measured cores' for cpus, counts in apart)
        on = '; '.join(
            f'at {label(counts)} **unavailable** ({caveat}): the recorder and the harness driver ran on '
            f'the measured cores, recorder affinity `{cpus}`; the observer audit was not run there, so '
            f'compare the {label(counts)} cells only with runs recorded the same way'
            for cpus, caveat, counts in shared)
        lines['- observer: '] = lambda _line: f'- observer, per thread budget: {off}; {on}'
        without = label([count for _, _, counts in shared for count in counts])
        lines['- guards: '] = lambda line: (
            line.split('; sampled on the measured cores', 1)[0]
            + f'; at {without} only, sampled on the measured cores the recorder shares, so there the gate '
              "cannot tell the recorder's own load from foreign load")
    return lines


def render(manifest, suite, rows, run_dir, **kwargs):
    """The toolkit's report, with per-budget harness, binary, observer and guard lines if merged.

    Extra keyword arguments (a joined page's `source_runs`) pass through to the toolkit's render.
    """
    text = _toolkit_render(manifest, suite, rows, run_dir, **kwargs)
    record = load_record(run_dir)
    if record is None:
        return text
    lines = text.split('\n')
    for prefix, rewrite in _conditions(record).items():
        at = [i for i, line in enumerate(lines) if line.startswith(prefix)]
        if len(at) != 1:
            raise ValueError(f'{run_dir}: expected one report line starting {prefix!r}, found {len(at)}')
        lines[at[0]] = rewrite(lines[at[0]])
    return '\n'.join(lines)

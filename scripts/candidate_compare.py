#!/usr/bin/env python3
"""Compare a candidate run against a recorded baseline run (candidate mode).

    scripts/candidate_compare.py --baseline <run dir> --candidate <run dir> \
        [--control-engine faer] [--fork-engine colmat] [--cells a,b] [--json out]

Repeat both --baseline and --candidate twice to report each cell over two runs with the shared
two-run classification (2-4% agreeing pairs whose control reproduces are "slower/faster in both
runs").

Refuses the comparison - exit 1 - when either run is not valid evidence, when the machine, the
declaration or the harness/toolkit identity changed, when the in-run control row no longer
reproduces the baseline within the spread the baseline recorded, or when the two runs cannot be
paired cell for cell. The cell list is the caller's declared subset; nothing is inferred for cells
that were not measured in both runs.
"""
import argparse
import csv
import inspect
import json
import pathlib
import statistics
import subprocess
import sys

import yaml
from campaign_toolkit import candidate, descriptor, validate_run

ROOT = pathlib.Path(__file__).resolve().parents[1]
# The paths whose content decides what a measurement means: changing one of them invalidates the
# cells that depend on it, and a merge that leaves them alone keeps the measurement valid.
MEASURED_PATHS = ('faer/src', 'faer/Cargo.toml', 'faer-traits/src', 'faer-traits/Cargo.toml',
                  'Cargo.lock')


# The harness paths the measured binary is built from. Two runs whose harness commits differ only
# outside these (handoff notes, recorded data, reports) measured the same harness, and the comparison
# is accepted on the tree hashes of these paths rather than refused on the commit.
HARNESS_PATHS = ('fbench', 'Cargo.toml', 'Cargo.lock', 'pins', 'benchmarks',
                 'scripts/build_for_faer_rev.sh')
CAMPAIGN_ROOT = pathlib.Path(__file__).resolve().parents[1]


def harness_differences(baseline, candidate, differences):
    """`differences` without the harness-commit line when the harness build inputs are identical."""
    one = yaml.safe_load((baseline / 'run.yaml').read_text()).get('harness') or {}
    two = yaml.safe_load((candidate / 'run.yaml').read_text()).get('harness') or {}
    if one.get('commit') == two.get('commit') or not one.get('commit') or not two.get('commit'):
        return differences
    changed = candidate_module_same_code(one['commit'], two['commit'])
    if changed:
        return differences
    print(f"harness commits {one['commit'][:12]} and {two['commit'][:12]} carry identical build "
          f"inputs ({', '.join(HARNESS_PATHS)}); the difference is outside the measured harness")
    return [d for d in differences if not d.startswith('harness commit:')]


def candidate_module_same_code(before, after, root=None):
    return candidate.same_measured_code(root or CAMPAIGN_ROOT, before, after, HARNESS_PATHS, git=git)


def git(path, *args):
    return subprocess.run(['git', '-C', str(path), *args], check=True, capture_output=True,
                          text=True).stdout.strip()


# The note of the owning route: the library allocates inside the clock, so the row's time depends on
# whether the allocator reuses its heap or faults fresh pages in (docs/reliable-measurement.md).
OWNING_NOTE = 'api-inclusive'


def control_verdict(controls):
    """(ok, deciding rows): the toolkit's median rule, over the control's primary rows only.

    The unchanged row is read as a statement about the machine, and an owning row is not one: on evo2
    the same binary's owning `qr` control moves between two levels 25% apart from one start to the
    next while its primary row stays within 1%. The tolerance is the toolkit's own. A selection with
    no primary control row has nothing to judge the machine by, so it is refused (ValueError); the
    owning rows of an accepted selection are still compared, each with its own baseline row.
    """
    primary = [row for row in controls if row['cell'][-1] != OWNING_NOTE]
    if not primary:
        raise ValueError(f'the selection has no primary control row, only {OWNING_NOTE} ones, which do '
                         f'not decide the machine state; select the primary cells with them')
    tolerance = inspect.signature(candidate.control_check).parameters['median_tolerance'].default
    return abs(statistics.median(row['ratio'] for row in primary) - 1.0) <= tolerance, primary


def outcome_line(cell, ratios, control_ratio, control='control'):
    """One report line for a cell compared in two runs; the rule is the toolkit's."""
    return candidate.two_run_line(cell, ratios, control_ratio, control=control)


def compare_pair(args, baseline, candidate_run, prefix=''):
    """Validate and compare one baseline/candidate pair; None when a gate refuses it."""
    for label, run_dir in (('baseline', baseline), ('candidate', candidate_run)):
        errors = validate_run.validate(run_dir / 'run.yaml')
        if errors:
            print(f'{prefix}refused: the {label} run is not valid evidence:')
            for error in errors:
                print(f'  {error}')
            return None
    measured = yaml.safe_load((candidate_run / 'run.yaml').read_text())['library']['commit']
    merged = args.merged_commit or measured
    changed = candidate.same_measured_code(args.checkout, measured, merged, MEASURED_PATHS, git=git)
    if changed:
        print(f'{prefix}refused: the merged revision {merged[:12]} does not carry the measured code:',
              '; '.join(changed))
        return None
    print(f'{prefix}measured revision {measured[:12]} and merged revision {merged[:12]} carry identical '
          f'measured paths')
    differences = harness_differences(baseline, candidate_run,
                                      candidate.identity_differences(baseline, candidate_run))
    if differences:
        for line in differences:
            print(f'{prefix}refused: {line}')
        return None
    # An omitted --cells means the whole recorded set; an empty argument is a malformed selection,
    # not a request for everything, so it reaches the pairing check and is refused there.
    cells = None if args.cells is None else args.cells.split(',')
    _, controls = candidate.control_check(baseline, candidate_run, args.control_engine, cells)
    ok, deciding = control_verdict(controls)
    for row in controls:
        row['decides'] = row in deciding
    median_ratio = statistics.median(row['ratio'] for row in deciding)
    outliers = [row for row in deciding if row['outside_baseline_range']]
    print(f'{prefix}{args.control_engine} control over {len(deciding)} cells: median ratio '
          f'{median_ratio:.6f}, {len(outliers)} outside their own between-start range; '
          f'{"reproduces the baseline" if ok else "does NOT reproduce the baseline"}')
    for row in controls:
        if not row['decides'] and row['outside_baseline_range']:
            print(f"{prefix}  not deciding ({OWNING_NOTE}), outside its range: {row['cell']} "
                  f"ratio {row['ratio']:.4f}")
    if not ok:
        # The median is the decision, so the rows printed are the ones that moved it: sorting by
        # distance from 1 shows the tail that a cell-by-cell rule used to refuse on.
        for row in sorted(controls, key=lambda r: -abs(r['ratio'] - 1.0))[:10]:
            print(f"{prefix}  {row['cell']}: baseline {row['baseline_ms']:.6g} "
                  f"(range {row['baseline_range_ms'][0]:.6g}-{row['baseline_range_ms'][1]:.6g}) "
                  f"candidate {row['candidate_ms']:.6g} ratio {row['ratio']:.4f}")
        print(f'{prefix}refused: the machine is not in the baseline state')
        return None
    rows = candidate.fork_comparison(baseline, candidate_run, args.fork_engine, cells)
    baseline_commit = yaml.safe_load((baseline / 'run.yaml').read_text())['library']['commit']
    return {'differences': differences, 'controls': controls, 'rows': rows,
            'median_ratio': median_ratio, 'baseline': baseline, 'candidate': candidate_run,
            'baseline_commit': baseline_commit, 'candidate_commit': measured}


def compare(args):
    """The comparison itself; every refusal and parsing/I/O failure raises or returns 1."""
    pairs = list(zip(args.baseline, args.candidate))
    if len(args.baseline) != len(args.candidate) or len(pairs) not in (1, 2):
        print('refused: give one --baseline and --candidate, or two of each for a two-run report')
        return 1
    results = []
    for index, (baseline, candidate_run) in enumerate(pairs):
        prefix = '' if len(pairs) == 1 else f'run {index + 1}: '
        result = compare_pair(args, baseline, candidate_run, prefix)
        if result is None:
            return 1
        results.append(result)
    if len(results) == 1:
        result = results[0]
        rows, control_ratio = result['rows'], result['median_ratio']
        # The toolkit's rule owns the exact 5% boundary; a single run has no agreeing pair, so only
        # its beyond-5% outcomes are counted here.
        outcomes = {row['cell']: candidate.two_run_classification(
            [row['rotation_averaged_ratio'], row['rotation_averaged_ratio']], control_ratio)
            for row in rows}
        better = [row for row in rows if outcomes[row['cell']] == 'faster']
        worse = [row for row in rows if outcomes[row['cell']] == 'slower']
        print(f'{args.fork_engine}: {len(rows)} cells compared, faster {len(better)}, slower {len(worse)} '
              f'(beyond 5%; the rest is inside the recorded spread)')
        for row in sorted(rows, key=lambda r: r['rotation_averaged_ratio'])[:5]:
            print(f"  {row['cell']}: {row['rotation_averaged_ratio']:.3f} "
                  f"({row['baseline_fork_ms']:.6g} -> {row['candidate_fork_ms']:.6g} ms)")
        if args.json:
            args.json.write_text(json.dumps({'identity_differences': result['differences'],
                                             'controls': result['controls'],
                                             'fork': rows}, indent=2) + '\n')
        return 0
    first, second = results
    if first['candidate_commit'] != second['candidate_commit'] or \
            first['baseline_commit'] != second['baseline_commit']:
        print('refused: the two runs do not measure the same baseline and candidate revisions')
        return 1
    for label, before, after in (('baseline', first['baseline'], second['baseline']),
                                 ('candidate', first['candidate'], second['candidate'])):
        differences = harness_differences(before, after,
                                          candidate.identity_differences(before, after))
        if differences:
            for line in differences:
                print(f'refused: the two {label} runs are not comparable: {line}')
            return 1
    first_rows = {row['cell']: row for row in first['rows']}
    second_rows = {row['cell']: row for row in second['rows']}
    if set(first_rows) != set(second_rows):
        print('refused: the two runs did not compare the same selected cells')
        return 1
    control_ratio = max((result['median_ratio'] for result in results),
                        key=lambda ratio: abs(ratio - 1.0))
    two_run = []
    print(f'{args.fork_engine}: {len(first_rows)} cells compared over 2 runs '
          f'({args.control_engine} control {control_ratio:.3f})')
    for cell in sorted(first_rows):
        ratios = [first_rows[cell]['rotation_averaged_ratio'],
                  second_rows[cell]['rotation_averaged_ratio']]
        line = outcome_line(cell, ratios, control_ratio, control=args.control_engine)
        two_run.append({'cell': cell, 'ratios': ratios, 'line': line})
        print(f'  {line}')
    if args.json:
        args.json.write_text(json.dumps({
            'runs': [{'identity_differences': result['differences'], 'controls': result['controls'],
                      'fork': result['rows']} for result in results],
            'control_ratio': control_ratio, 'two_run': two_run}, indent=2) + '\n')
    return 0


def main(argv=None):
    descriptor.set_root(ROOT)
    ap = argparse.ArgumentParser()
    ap.add_argument('--baseline', required=True, type=pathlib.Path, action='append',
                    help='the recorded baseline run; repeat both --baseline and --candidate '
                         'twice to report a cell over two runs')
    ap.add_argument('--candidate', required=True, type=pathlib.Path, action='append')
    ap.add_argument('--control-engine', default='faer')
    ap.add_argument('--fork-engine', default='colmat')
    ap.add_argument('--cells', default=None, help='comma separated substrings of the declared subset')
    ap.add_argument('--json', type=pathlib.Path, default=None)
    ap.add_argument('--checkout', type=pathlib.Path, default=ROOT / 'extern/colmat',
                    help='the checkout that carries both the measured and the merged revision')
    ap.add_argument('--merged-commit', default=None,
                    help='the revision the candidate was merged into; the comparison is refused when '
                         'the merge changed any measured path, so the measurement cannot silently '
                         'describe different code than the branch that was measured')
    args = ap.parse_args(argv)
    try:
        return compare(args)
    except (OSError, KeyError, ValueError, csv.Error, yaml.YAMLError, subprocess.SubprocessError) as error:
        print(f'refused: {error}')
        return 1


if __name__ == '__main__':
    sys.exit(main())

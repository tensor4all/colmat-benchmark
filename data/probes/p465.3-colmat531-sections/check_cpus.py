#!/usr/bin/env python3
"""Check the sections_probe cpus line: exactly the expected distinct CPUs, no repeats."""
import re
import sys


def parse_list(text):
    out = []
    for part in text.split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            lo, hi = part.split('-', 1)
            out.extend(range(int(lo), int(hi) + 1))
        else:
            out.append(int(part))
    return out


def main():
    if len(sys.argv) != 4:
        print('usage: check_cpus.py <threads> <expected-mask> <cpus-line>', file=sys.stderr)
        return 2
    threads = int(sys.argv[1])
    expected = set(parse_list(sys.argv[2]))
    line = sys.argv[3].strip()
    m = re.match(r'^cpus threads=(\d+)\s+(.+)$', line)
    if not m:
        print(f'discard missing cpus line: {line!r}')
        return 1
    got_threads = int(m.group(1))
    got_list = parse_list(m.group(2))
    got = set(got_list)
    if got_threads != threads:
        print(f'discard cpus line threads={got_threads} != {threads}')
        return 1
    if len(got_list) != threads or len(got) != threads:
        print(f'discard oversubscribed/repeated: {len(got_list)} entries, {len(got)} distinct for {threads}T: {m.group(2)}')
        return 1
    if got != expected:
        print(f'discard cpus {m.group(2)} != expected {sys.argv[2]}')
        return 1
    print(f'ok {m.group(2)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())

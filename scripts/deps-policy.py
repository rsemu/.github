#!/usr/bin/env python3
"""rsemu's dependency policy, for one split crate (rsemu CLAUDE.md, as
amended by docs/split/design.md §3.3):

* the baseline build (`--no-default-features --features std`) reaches only
  rsemu-* crates;
* every direct dependency, with every feature on, is an rsemu-* crate or on
  the permitted list.

Run from the crate's directory. Python 3 standard library only.
"""
import json
import subprocess
import sys

PERMITTED = {'pktkit', 'compcol', 'purecrypto', 'fstool', 'puremp', 'noroi', 'oscall', 'oxideav-png', 'minifb'}


def tree(*args):
    out = subprocess.run(['cargo', 'tree', '--edges', 'normal', '--prefix', 'none', *args],
                         capture_output=True, text=True, check=True).stdout
    return sorted({ln.split()[0] for ln in out.splitlines() if ln.strip()})


def main():
    fail = 0
    print('== the baseline tree (--no-default-features --features std) ==')
    base = tree('--no-default-features', '--features', 'std')
    print('\n'.join(base))
    for n in base:
        if not n.startswith('rsemu-'):
            print(f'::error title=dependency policy::the baseline build reaches {n}')
            fail = 1
    meta = json.loads(subprocess.run(['cargo', 'metadata', '--no-deps', '--format-version', '1'],
                                     capture_output=True, text=True, check=True).stdout)
    direct = sorted({d['name'] for d in meta['packages'][0]['dependencies'] if d['kind'] != 'dev'})
    print('\n== direct dependencies, all features ==')
    print('\n'.join(direct))
    for n in direct:
        if not (n.startswith('rsemu-') or n in PERMITTED):
            print(f"::error title=dependency policy::{n} is not on CLAUDE.md's permitted list")
            fail = 1
    print('\n== the feature-enabled tree, for the record ==')
    print('\n'.join(tree('--all-features')))
    return fail


if __name__ == '__main__':
    sys.exit(main())

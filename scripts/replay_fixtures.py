"""Replay the pinned draft's fixtures through upstream Hive against a matrix's builds (see trace_interop/fixtures.py)."""
import argparse
from pathlib import Path

from trace_interop.cli import ROOT, read
from trace_interop.fixtures import replay

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--lock', type=Path, required=True, help="the matrix's clients.lock.json")
p.add_argument('--output', type=Path, required=True)
args = p.parse_args()
summary = replay(args.lock.resolve(), read(ROOT/'spec.lock.json'), args.output.resolve())
for build, outcome in summary['builds'].items():
    print(f'{build}: {outcome["passed"]}/{len(summary["fixtures"])}')

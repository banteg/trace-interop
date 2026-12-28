"""Replay the Shanghai prefix of the frozen storage fixture on the two December 23 Anvil builds."""
import datetime as dt
from pathlib import Path
import sys

import rlp
from eth_hash.auto import keccak

from trace_interop import cli, replica
from trace_interop.cli import ROOT, read, run, sha, write


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def capture(source, pins, out):
    if run('git', 'status', '--porcelain', cwd=ROOT, capture=True):
        raise ValueError('Use a clean checkout and an external output directory')
    original = read(source/'replay/manifest.json')
    chain = source/'chain'
    for name, digest in original['inputs'].items():
        if sha(chain/name) != digest:
            raise ValueError(name)
    clients = {k: v for k, v in read(pins)['clients'].items() if v['client'] == 'anvil'}
    if set(clients) != {'anvil_development', 'anvil_release'}:
        raise ValueError('Expected both Anvil builds')
    genesis = read(chain/'genesis.json')
    config = genesis['config']
    # Anvil runs one fork. Keep every block before Cancun, including two after the six transactions.
    cutoff = config.pop('cancunTime')
    if config.pop('pragueTime') <= cutoff:
        raise ValueError('Unexpected fork order')
    prefix = [b for b in replica.blocks(chain) if replica.number(b[0][11]) < cutoff]
    raw = b''.join(rlp.encode(b) for b in prefix)
    if len(prefix) != 4 or not (chain/'chain.rlp').read_bytes().startswith(raw):
        raise ValueError('Expected the original four Shanghai blocks')
    header = prefix[-1][0]
    head = dict(replica.expected_header(prefix[-1]), number=hex(replica.number(header[8])),
                hash=replica.hexbytes(keccak(rlp.encode(header))), stateRoot=replica.hexbytes(header[3]))
    cases = original['selected_cases']
    next(c for c in cases if c['name'] == '_control/head')['request']['params'][0] = head['number']
    out.mkdir()
    scratch = out/'chain'
    write(scratch/'genesis.json', genesis)
    (scratch/'chain.rlp').write_bytes(raw)
    manifest = dict(format=1, started_at=now(), corpus=None, probe=original['probe'],
                    selected_cases=cases, head=head, clients=clients, inputs=original['inputs'],
                    source_commit=run('git', 'rev-parse', 'HEAD', cwd=ROOT, capture=True).strip(),
                    source_dirty=False, runner_sha256=sha(Path(cli.__file__)),
                    driver_sha256=sha(Path(__file__)), replica_sha256=sha(Path(replica.__file__)))
    manifest['replica'] = replica.capture(out, scratch, cases, clients, lambda n: cli.verified_image(n, clients[n]))
    manifest['finished_at'] = now()
    write(out/'manifest.json', manifest)
    summary = cli.collect(out)
    print(summary['versions'], summary['scenario'], summary['exchange_count'])
    if not summary['complete']:
        raise ValueError('Incomplete replica run')


if __name__ == '__main__':
    capture(*(Path(arg).resolve() for arg in sys.argv[1:]))

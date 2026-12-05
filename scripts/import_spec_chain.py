"""Freeze the pinned draft's own fixture chain as fixtures/chains/spec.

The chain in execution-apis `tests/` activates every fork through Amsterdam, and Hive replays the
draft's fixtures on it. The head header is decoded from the chain bytes, not asked of a client.
"""
import subprocess
import sys
from pathlib import Path

import rlp
from eth_utils import keccak

from trace_interop.cli import read, sha, write

ROOT = Path(__file__).resolve().parents[1]
CHAIN = ROOT/'fixtures/chains/spec'
FILES = ['chain.rlp', 'genesis.json', 'forkenv.json', 'headfcu.json']
QUANTITIES = ['difficulty', 'number', 'gasLimit', 'gasUsed', 'timestamp', 'baseFeePerGas', 'blobGasUsed', 'excessBlobGas', 'slotNumber']
HEADER = ['parentHash', 'sha3Uncles', 'miner', 'stateRoot', 'transactionsRoot', 'receiptsRoot', 'logsBloom', 'difficulty', 'number',
          'gasLimit', 'gasUsed', 'timestamp', 'extraData', 'mixHash', 'nonce', 'baseFeePerGas', 'withdrawalsRoot', 'blobGasUsed',
          'excessBlobGas', 'parentBeaconBlockRoot', 'requestsHash', 'blockAccessListHash', 'slotNumber']


def head(raw):
    """The last block's header as its RPC object."""
    offset = 0
    while offset < len(raw):
        block, _, offset = rlp.codec.consume_item(raw, offset)
    fields = block[0]
    if len(fields) != len(HEADER):
        raise SystemExit(f'the head header has {len(fields)} fields, expected {len(HEADER)}')
    header = {name: hex(int.from_bytes(value, 'big')) if name in QUANTITIES else '0x'+value.hex() for name, value in zip(HEADER, fields)}
    return dict(header, hash='0x'+keccak(rlp.encode(fields)).hex())


if __name__ == '__main__':
    checkout, commit = sys.argv[1], read(ROOT/'spec.lock.json')['commit']
    CHAIN.mkdir(exist_ok=True)
    for name in FILES:
        (CHAIN/name).write_bytes(subprocess.check_output(['git', 'show', f'{commit}:tests/{name}'], cwd=checkout))
    write(CHAIN/'headblock.json', head((CHAIN/'chain.rlp').read_bytes()))
    checksums = read(ROOT/'fixtures/checksums.json')
    for name in [*FILES, 'headblock.json']:
        checksums[f'chains/spec/{name}'] = sha(CHAIN/name)
    write(ROOT/'fixtures/checksums.json', checksums)
    if read(CHAIN/'headfcu.json')['params'][0]['headBlockHash'] != read(CHAIN/'headblock.json')['hash']:
        raise SystemExit('the decoded head does not match the chain forkchoice')
    print('Imported the fixture chain of', commit)

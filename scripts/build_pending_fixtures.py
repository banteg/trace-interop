"""Generate the pending corpus: a pooled transaction for H32's pending block methods.

On the frozen chain-a head an empty pending block traces as `[]`, which names no block, so
it cannot show a pending environment. In this ordered scenario the send phase submits one signed
EIP-1559 transfer, the pool phase checks that it is pooled, not mined, and the trace phase then traces
the pending block, which must be block head+1 holding that transaction. The head block has transactions, so a
client that answers with latest returns canonical records instead of `[]`.
"""
from pathlib import Path

import rlp
from eth_hash.auto import keccak
from eth_keys import keys

from trace_interop.chain_model import load_chain
from trace_interop.cli import read, sha, write

ROOT = Path(__file__).resolve().parents[1]
CHAIN = ROOT/'fixtures/chains/a'
# Hive's public hivechain key for 0x84E75c28… (cmd/hivechain/accounts.go at the pinned Hive revision):
# funded in genesis and never a sender or recipient on this chain, so its nonce is 0 at the head.
KEY = keys.PrivateKey(bytes.fromhex('f6a8f1603b8368f3ca373292b7310c53bec7b508aecacd442554ebc1c5d0c856'))
RECIPIENT = '0x'+'0'*36+'0931'


def sign_dynamic(key, chain_id, nonce, tip, fee_cap, gas, to, value):
    fields = [chain_id, nonce, tip, fee_cap, gas, bytes.fromhex(to[2:]), value, b'', []]
    signature = key.sign_msg_hash(keccak(b'\x02'+rlp.encode(fields)))
    raw = b'\x02'+rlp.encode(fields+[signature.v, signature.r, signature.s])
    return '0x'+raw.hex(), '0x'+keccak(raw).hex()


def corpus():
    chain_id = read(CHAIN/'genesis.json')['config']['chainId']
    head = read(CHAIN/'headblock.json')
    state = {a.lower(): v for a, v in read(CHAIN/'headstate.json')['accounts'].items()}
    blocks = load_chain(CHAIN/'chain.rlp')
    sender = KEY.public_key.to_checksum_address().lower()
    transactions = [t for b in blocks.values() for t in b['transactions']]
    assert state[sender]['nonce'] == 0 and RECIPIENT not in state
    assert not any(sender == t['sender'].lower() or RECIPIENT == str(t['to']).lower() for t in transactions)
    assert blocks[head['number']]['transactions'], 'a latest answer must differ from an empty pending block'
    # A 1 gwei tip clears the default pool minimums; a 2 gwei cap covers any next base fee from 0x199876.
    tip, fee_cap, gas, value = 10**9, 2*10**9, 21000, 1
    assert int(state[sender]['balance']) >= fee_cap*gas + value
    raw, txhash = sign_dynamic(KEY, chain_id, 0, tip, fee_cap, gas, RECIPIENT, value)
    cases = []

    def case(name, method, params, **extra):
        cases.append({'name': name, 'request': {'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params}, **extra})
    case('send/transaction', 'eth_sendRawTransaction', [raw], expected_control=txhash)
    # Hive runs a phase's cases in lexical order, so the pool check is its own phase.
    case('pool/transaction', 'eth_getTransactionByHash', [txhash],
         expected_control_fields={'hash': txhash, 'blockHash': None, 'blockNumber': None})
    case('trace/block', 'trace_block', ['pending'])
    case('trace/replay', 'trace_replayBlockTransactions', ['pending', ['trace']])
    return {'description': 'One pooled EIP-1559 transfer on the frozen chain-a head (public hivechain key 0x84E75c28…), '
                           'then trace_block and trace_replayBlockTransactions at pending (H32).',
            'scenario_phases': ['send', 'pool', 'trace'], 'sender': sender, 'pending_transaction': txhash, 'cases': cases}


def pending_state():
    """The pooled transfer changes an empty recipient's balance before the simulation."""
    base = corpus()
    cases = base['cases'][:2]
    head = int(read(CHAIN/'headblock.json')['number'], 16)
    # NUMBER and BALANCE of the recipient, returned as two ABI words by the same execution.
    code = '0x4360005273'+RECIPIENT[2:]+'3160205260406000f3'
    call = {'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': hex(600000),
            'gasPrice': hex(2*10**9), 'data': code}

    def add(name, method, params, **extra):
        cases.append({'name': name, 'request': {'jsonrpc':'2.0', 'id':1, 'method':method, 'params':params}, **extra})

    add('pool/latest', 'eth_call', [call, 'latest'], expected_control=f'0x{head:064x}{0:064x}')
    for phase in ('before', 'after'):
        add(phase+'/canonical', 'eth_getBalance', [RECIPIENT, 'latest'], expected_control='0x0')
        add(phase+'/header', 'eth_getBlockByNumber', ['pending', False])
        add(phase+'/balance', 'eth_getBalance', [RECIPIENT, 'pending'])
    add('simulate/eth', 'eth_call', [call, 'pending'])
    add('simulate/call', 'trace_call', [call, ['trace'], 'pending'])
    add('simulate/many', 'trace_callMany', [[[call, ['trace']]], 'pending'])
    return dict(base, cases=cases, description='Read NUMBER and the pooled recipient balance together in each pending simulation.',
                scenario_phases=['send','pool','before','simulate','after'], pending_recipient=RECIPIENT)


def filter_tags():
    """Compare each end of a one-block range with independent, canonical block inventories."""
    cases = []
    for tag in ('earliest', 'latest', 'safe', 'finalized'):
        cases.append({'name': '_control/'+tag+'-header',
                      'request': {'jsonrpc':'2.0', 'id':1, 'method':'eth_getBlockByNumber', 'params':[tag, False]}})
        # Include the first two blocks for earliest, since an empty genesis alone proves nothing.
        bounds = {'fromBlock': tag, 'toBlock': '0x2' if tag == 'earliest' else tag}
        cases.append({'name': 'filter-'+tag,
                      'request': {'jsonrpc':'2.0', 'id':1, 'method':'trace_filter', 'params':[bounds]},
                      'probes': [{'topic':'H32', 'kind':'filter-tag', 'tag':tag,
                                  'requirement':'Resolve '+tag+' consistently and return its ordered canonical transaction roots.'}]})
    return {'cases': cases}


def main():
    checksums = read(ROOT/'fixtures/checksums.json')
    for name, data in [('pending', corpus()), ('pending-state', pending_state()), ('filter-tags', filter_tags())]:
        path = ROOT/'fixtures/corpora'/f'{name}.json'
        write(path, data)
        checksums['corpora/'+path.name] = sha(path)
    write(ROOT/'fixtures/checksums.json', dict(sorted(checksums.items())))


if __name__ == '__main__':
    main()

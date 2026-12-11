"""Build the history and canonical re-inclusion scenarios from boundaries_test.go output."""
from copy import deepcopy
from trace_interop.cli import ROOT, read, sha, write
from trace_interop.chain_model import load_chain
from build_probe_fixtures import case, probe, words


def history():
    chain = ROOT/'fixtures/chains/history'
    blocks = load_chain(chain/'chain.rlp')
    head = read(chain/'headblock.json')['number']
    tx = blocks['0x2']['transactions'][0]
    assert int(head, 16)-2 > 128 and tx['to'] == '0x'+'1002'.zfill(40)
    cases = read(ROOT/'fixtures/corpora/pruned.json')['cases']
    for c in cases:
        params = c['request']['params']
        if c['name'] in ('old-receipt', 'old-transaction', 'old-replay'):
            params[0] = tx['hash']
        if c['name'] in ('old-nonce', 'old-proof', 'latest-nonce'):
            params[0] = tx['sender']
        if c['name'] == 'latest-nonce':
            params[1] = head
        if c['name'] == 'control-head':
            params[0] = head
        if c['name'] == 'latest-call':
            params[0]['to'] = tx['to']
            params[-1] = head
    return {'cases': cases, 'old_tx': tx['hash'], 'latest_output': words(int(head, 16))}


def reinclude():
    a, b = (ROOT/'fixtures/chains'/('reinclude-'+branch) for branch in ('a', 'b'))
    left, right = (load_chain(path/'chain.rlp') for path in (a, b))
    assert all(left[hex(i)] == right[hex(i)] for i in range(1, 6))
    assert left['0x6']['hash'] != right['0x6']['hash'] and left['0x6']['timestamp'] != right['0x6']['timestamp']
    heads = [left['0x6'], right['0x6']]
    assert heads[0]['transactions'] == heads[1]['transactions']
    hashes = [tx['hash'] for tx in heads[0]['transactions']]
    assert len(set(hashes)) == len(hashes) == 32
    def fcu(path):
        req = read(path/'headfcu.json')
        req['params'][0]['safeBlockHash'] = left['0x5']['hash']
        assert req['params'][0]['finalizedBlockHash'] == left['0x3']['hash']
        return req
    plan = {'payloads': read(b/'tail.json'), 'switch': fcu(b), 'restore': fcu(a), 'moving': True}
    plan['original'] = read(a/'tail.json')
    assert [p['params'][0]['blockHash'] for p in plan['original']] == [left['0x6']['hash']]
    assert [p['params'][0]['blockHash'] for p in plan['payloads']] == [right['0x6']['hash']]
    cases = []
    for phase, block in zip(('before', 'after', 'restored'), (heads[0], heads[1], heads[0])):
        case(cases, phase+'/head', 'eth_getBlockByNumber', ['latest', False])
        h = hashes[0]
        receipt = {'blockNumber': hex(block['number']), 'blockHash': block['hash'], 'transactionHash': h, 'transactionIndex': '0x0'}
        case(cases, phase+'/receipt', 'eth_getTransactionReceipt', [h], expected_control_fields=receipt)
        localized = dict(receipt, blockNumber=block['number'], transactionPosition=0, traceAddress=[],
                         result={'output': words(block['number'], block['timestamp'])}, type='call')
        del localized['transactionIndex']
        for label, method, params in [('transaction', 'trace_transaction', [h]), ('get', 'trace_get', [h, []]),
                                       ('replay', 'trace_replayTransaction', [h, ['trace']])]:
            case(cases, phase+'/'+label, method, params, probes=[probe('H06', 're-included',
                 'A transaction included on both branches resolves to its current canonical inclusion and returns its block number and timestamp.',
                 expected=localized)])
    for name in ('switch', 'restore'):
        case(cases, 'moving/'+name, 'trace_block', ['latest'], probes=[probe('H32', 'moving-head',
             'A latest lookup concurrent with forkchoice uses one complete branch for its header, transaction order and execution output.',
             heads=[{'hash': block['hash'], 'number': block['number'], 'output': words(block['number'], block['timestamp'])} for block in heads], hashes=hashes)])
    return {'cases': cases, 'initial_fcu': deepcopy(plan['restore']), 'plan': plan,
            'heads_a': [{'hash': heads[0]['hash']}], 'heads_b': [{'hash': heads[1]['hash']}]}


if __name__ == '__main__':
    checksums = read(ROOT/'fixtures/checksums.json')
    for name, corpus in [('pruned-long', history()), ('reinclude', reinclude())]:
        path = ROOT/'fixtures/corpora'/f'{name}.json'
        write(path, corpus)
        checksums['corpora/'+path.name] = sha(path)
    for name in ('history', 'reinclude-a', 'reinclude-b', 'transition'):
        for path in (ROOT/'fixtures/chains'/name).iterdir():
            checksums['chains/'+name+'/'+path.name] = sha(path)
    write(ROOT/'fixtures/checksums.json', checksums)

"""Build the history and canonical re-inclusion scenarios from boundaries_test.go output."""
from copy import deepcopy
from trace_interop.cli import ROOT, read, sha, write
from trace_interop.chain_model import load_chain
from build_probe_fixtures import asm, case, probe, words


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


def transition():
    path = ROOT/'fixtures/chains/transition'
    blocks = load_chain(path/'chain.rlp')
    cases = []
    address = lambda n: '0x'+f'{n:040x}'
    alloc = {'0x'+a: item for a, item in read(path/'genesis.json')['alloc'].items()}
    before, after = blocks['0x2'], blocks['0x3']
    first, spend = after['transactions']
    receiver, amount = spend['sender'], 10**18
    assert receiver not in alloc and spend['nonce'] == 0 and spend['value'] == 42 and first['sender'] != receiver
    assert alloc[spend['to']]['code'] == '0x73'+receiver[2:]+'3160005260206000f3'
    # Prove the funding with independent RPCs. The replica applies the withdrawal
    # after the end of block 2, so it too must produce the same block 3 receipts.
    case(cases, '_control/before-withdrawal', 'eth_getBalance', [receiver, '0x1'], expected_control='0x0')
    case(cases, '_control/withdrawal-spent', 'eth_getTransactionReceipt', [spend['hash']],
         expected_control_fields={'status': '0x1', 'blockNumber': '0x3', 'transactionHash': spend['hash']})
    def record(block, index, balance):
        tx = block['transactions'][index]
        return dict(blockHash=block['hash'], blockNumber=block['number'], transactionHash=tx['hash'],
                    transactionPosition=index, traceAddress=[], type='call', subtraces=0, error=None,
                    action=dict(to=tx['to'], value=hex(tx['value']), **{'from': tx['sender']}), result={'output': words(balance)})
    left = [record(before, 0, 0)]
    right = [record(after, 0, amount), record(after, 1, amount-spend['price_cap']*spend['gas']-spend['value'])]
    for name, block, expected in [('block-2', '0x2', left), ('block-3', '0x3', right)]:
        case(cases, name, 'trace_block', [block], probes=[probe('H27', 'withdrawal',
             'Execution sees the credit only after block 2, and the sender prepays the next transaction.', expected=expected)])
    case(cases, 'filter-credit', 'trace_filter', [{'fromBlock':'0x2', 'toBlock':'0x3'}], probes=[probe('H27', 'withdrawal',
         'The range equals the transaction traces of its blocks in order, including the spend funded only by the withdrawal.',
         expected=left+right, blocks=['block-2', 'block-3'])])

    # The authority 0x1102 delegates to return42. 0x1103 delegates to the authority,
    # and 0x1104 delegates to the identity precompile. The code behind each is distinct.
    for n in range(0x1100, 0x1105):
        case(cases, f'_control/code-{n:x}', 'eth_getCode', [address(n), 'latest'], expected_control=alloc[address(n)]['code'])
    for source, target in [(0x1102, 0x1100), (0x1103, 0x1102), (0x1104, 4)]:
        assert alloc[address(source)]['code'] == '0xef0100'+address(target)[2:]
    def call(name, fields, *checks):
        case(cases, name, 'trace_call', [dict(fields, gas=hex(500_000)), ['trace', 'vmTrace'], 'latest'], probes=list(checks))
    marker = alloc[address(0x1100)]['code']
    for label, target, code, output in [('marker', 0x1102, marker, words(42)),
                                         ('one-hop', 0x1103, alloc[address(0x1102)]['code'], '0x'),
                                         ('to-precompile', 0x1104, '0x', '0x')]:
        call('delegate-'+label, dict(to=address(target), data='0xaabb'),
             probe('H19', 'resolved', 'One EIP-7702 lookup selects the executed code. A precompile target has empty code.',
                   code=code, output=output, failed=target == 0x1103))
    for kind, instruction in [('call', 'f1'), ('delegatecall', 'f4')]:
        setup = asm(32, 0, 0, 0) + (asm(0) if kind == 'call' else '') + asm(0x1102, 100000)
        program = setup + instruction + asm('POP', 32, 0, 'RETURN')
        call('nested-'+kind, dict(data='0x'+program),
             probe('H10', 'frames', 'The nested call identifies the delegated EOA as its target and executes its implementation.',
                   expected=[dict(type='create', traceAddress=[], subtraces=1, error=None),
                             dict(type='call', traceAddress=[0], action={'to':address(0x1102), 'callType':kind},
                                  result={'output':words(42)}, error=None)]),
             probe('H19', 'resolved', 'The nested VM contains the resolved implementation code and returns its marker.',
                   code=marker, pc=len(setup)//2, output=words(42)))
    init = asm(0, 0, 0, 0, 0x1101, 100000)+'fa'+asm('POP', 'STOP')
    call('static-write', dict(data='0x'+init),
         probe('H09', 'frames', 'SSTORE in a static frame halts that child and leaves the caller successful.',
               expected=[dict(type='create', traceAddress=[], error=None, subtraces=1),
                         dict(type='call', traceAddress=[0], error='Mutable Call In Static Context', result=None)]))
    call('builtin-halt', dict(to=address(11), data='0x01'),
         probe('H09', 'frames', 'A failed BLS precompile reports the draft failure label and no success result.',
               expected=[dict(type='call', traceAddress=[], error='Built-in failed', result=None)]))
    return {'cases': cases}


def activation(chain):
    cases = []
    path = ROOT/'fixtures/chains'/chain
    config = read(path/'genesis.json')['config']
    blocks = load_chain(path/'chain.rlp')
    def around(fork):
        active = min(b['number'] for b in blocks.values() if b['timestamp'] >= config[fork+'Time'])
        assert active > 1
        return [('before', hex(active-1)), ('active', hex(active))]
    fork, target = ('cancun', 10) if chain == 'forks' else ('osaka', 256)
    for phase, block in around(fork):
        def child(to, index):
            return dict(type='call', traceAddress=[index], action={'to': '0x'+f'{to:040x}', 'value':'0x0'}, error=None)
        def invoke(to):
            return asm(0, 0, 0, 0, 0, to, 100000, 'CALL', 'POP')
        init = invoke(target) + invoke(0xfeed) + asm('STOP')
        children = [child(target, 0)] if phase == 'before' else []
        children.append(child(0xfeed, len(children)))
        case(cases, phase+'-'+fork, 'trace_call', [dict(data='0x'+init, gas=hex(500000)), ['trace'], block],
             probes=[probe('H29', 'frames', 'Only an active precompile suppresses a nested zero-value call. '
                           'The following ordinary call has the next visible sibling index.',
                           expected=[dict(type='create', traceAddress=[], subtraces=len(children), error=None)] + children)])
    if chain == 'forks':
        for phase, block in around('shanghai'):
            frame = dict(type='create', traceAddress=[], subtraces=0, error=None)
            if phase == 'before':
                frame.update(error='Bad instruction', result=None)
            case(cases, phase+'-push0', 'trace_call', [dict(data='0x5f00', gas=hex(500000)), ['trace'], block],
                 probes=[probe('H09', 'frames', 'PUSH0 is invalid before Shanghai and succeeds at activation.', expected=[frame])])
    return {'cases': cases}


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
    for name, corpus in [('pruned-long', history()), ('reinclude', reinclude()), ('transition', transition()),
                         ('activation', activation('forks')), ('activation-osaka', activation('spec'))]:
        path = ROOT/'fixtures/corpora'/f'{name}.json'
        write(path, corpus)
        checksums['corpora/'+path.name] = sha(path)
    for name in ('history', 'reinclude-a', 'reinclude-b', 'transition'):
        for path in (ROOT/'fixtures/chains'/name).iterdir():
            checksums['chains/'+name+'/'+path.name] = sha(path)
    write(ROOT/'fixtures/checksums.json', checksums)

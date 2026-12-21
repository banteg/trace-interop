"""Generate probes that run on the existing frozen chains.

probes-prague (raw-validation chain): vmTrace push arity/order, store, running off the
code end, CALL/CREATE precheck failures, a CREATE2 collision, a reverted CREATE, callMany
item isolation and call-object fields. Each program is supplied as creation initcode or
deployed by an earlier callMany item, so every expectation follows from the bytecode,
the Prague gas schedule and the frozen genesis state.

probes-forks (forks chain): reward matching, pagination across block boundaries and
reward records, a reversed range, genesis and the callMany twin of the historical
beacon-root call. Expected records are decoded from the frozen chain (headers, uncles
and transactions), never taken from a client.

raw-selector (chain a): H12 state witnesses for trace_rawTransaction. One signed creation,
valid at every block, returns NUMBER, a witness account's BALANCE and BASEFEE; it is sent
with two arguments and with explicit latest, number, hash, EIP-1898 and pending selectors.
The same creation as an unsigned trace_call and trace_callMany item covers their block selector
forms (H32): number, hash string and EIP-1898 objects, plus an unknown hash (H06).
The initial corpus's signed cases gain the same probe, read from the sender's stateDiff nonce.
Candidate states and environments come from the frozen headers, genesis and transactions.

h30, reorg and reorg-safe (chain a and branch B): H33 trace_filter blockHash cases, each compared
with the numeric filter of the same block (the h30 `filter-block-2…` twins, the reorg phases'
`filter-tail`), plus genesis, conflicting, null, unknown and malformed hashes. The reorg scenarios
also run the witness creation on each branch's tail block by hash, with and without
requireCanonical, in every phase (H32, H06), and look up a transaction of the replaced tail (H06).
"""
import json
from pathlib import Path

import rlp
from eth_hash.auto import keccak
from eth_keys import keys

from trace_interop.chain_model import decode_transaction, fake_exponential, load_chain
from trace_interop.cli import read, sha, write
from trace_interop.execution_models import created_address, opcodes
from trace_interop.vm_model import execute, intrinsic

ROOT = Path(__file__).resolve().parents[1]
OPS = {'STOP': 0x00, 'SUB': 0x03, 'ADDRESS': 0x30, 'DUP6': 0x85, 'ISZERO': 0x15, 'BALANCE': 0x31, 'CALLER': 0x33, 'CALLDATALOAD': 0x35,
       'CALLDATASIZE': 0x36, 'CODECOPY': 0x39, 'GASPRICE': 0x3a, 'EXTCODESIZE': 0x3b, 'RETURNDATASIZE': 0x3d, 'POP': 0x50,
       'NUMBER': 0x43, 'BASEFEE': 0x48, 'BLOBBASEFEE': 0x4a, 'MSTORE': 0x52, 'MSTORE8': 0x53, 'SLOAD': 0x54, 'SSTORE': 0x55, 'JUMPI': 0x57, 'GAS': 0x5a, 'JUMPDEST': 0x5b,
       'TLOAD': 0x5c, 'TSTORE': 0x5d, 'MCOPY': 0x5e, 'DUP1': 0x80, 'SWAP1': 0x90, 'CREATE': 0xf0, 'CALL': 0xf1,
       'RETURN': 0xf3, 'CREATE2': 0xf5, 'REVERT': 0xfd, 'SELFDESTRUCT': 0xff}
NAMES = {v: k for k, v in OPS.items()}


def asm(*items):
    """Assemble mnemonics; an integer is pushed with the smallest PUSHn (n >= 1)."""
    out = ''
    for item in items:
        if isinstance(item, int):
            size = max(1, (item.bit_length()+7)//8)
            out += f'{0x5f+size:02x}' + item.to_bytes(size, 'big').hex()
        else:
            out += f'{OPS[item]:02x}'
    return out


def pcs(code, name):
    raw = bytes.fromhex(code)
    positions, i = [], 0
    while i < len(raw):
        if raw[i] == OPS[name]:
            positions.append(i)
        i += 1+(raw[i]-0x5f if 0x60 <= raw[i] <= 0x7f else 0)
    return positions


def deploy(runtime, prefix=''):
    """Initcode: run prefix, then copy the runtime appended after this loader and return it."""
    loader = 11
    assert len(runtime)//2 < 256
    return prefix + f'60{len(runtime)//2:02x}8060{len(prefix)//2+loader:02x}6000396000f3' + runtime


def word(value):
    return f'{value:064x}'


def words(*values):
    return '0x'+''.join(word(v) for v in values)


def case(cases, name, method, params, **extra):
    cases.append(dict(name=name, request={'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params}, **extra))


def probe(topic, kind, requirement, **fields):
    return dict(topic=topic, kind=kind, requirement=requirement, **fields)


def prague():
    genesis = read(ROOT/'fixtures/chains/raw-validation/genesis.json')
    chain_id = genesis['config']['chainId']
    alloc = {'0x'+a.lower(): v for a, v in genesis['alloc'].items()}
    key = keys.PrivateKey((1).to_bytes(32, 'big'))  # Public fixture key 1 (docs/h13-validation.md).
    sender = key.public_key.to_checksum_address().lower()
    nonce = int(alloc[sender]['nonce'], 16)
    balance = alloc[sender]['balance']
    marker = '0x0000000000000000000000000000000000001002'  # SSTORE 42 to slot 0, return word 42.
    marker_code = alloc[marker]['code']
    assert marker_code == '0x602a600055602a60005260206000f3'
    funder = '0x0c2c51a0990aee1d73c1228de158688341557508'  # Prefunded genesis account, no code.
    assert 'code' not in alloc[funder]
    root = created_address(sender, nonce)  # Every trace_call creation below deploys here.
    empty_probe = '0x000000000000000000000000000000000000c0de'
    beneficiary = '0x000000000000000000000000000000000000beef'
    for address in [root, empty_probe, beneficiary, created_address(sender, nonce+1)]:
        assert address not in alloc
    gas, price = '0x493e0', '0x77359400'
    cases = []
    for label, address, want in [('sender', sender, {'nonce': hex(nonce), 'balance': balance, 'code': '0x'}),
                                 ('creation', root, {'nonce': '0x0', 'balance': '0x0', 'code': '0x'}),
                                 ('marker', marker, {'code': marker_code}),
                                 ('empty-probe', empty_probe, {'nonce': '0x0', 'balance': '0x0', 'code': '0x'}),
                                 ('beneficiary', beneficiary, {'balance': '0x0', 'code': '0x'}),
                                 ('funder', funder, {'code': '0x'})]:
        for field, value in want.items():
            method = {'nonce': 'eth_getTransactionCount', 'balance': 'eth_getBalance', 'code': 'eth_getCode'}[field]
            case(cases, f'_control/{label}-{field}', method, [address, 'latest'], expected_control=value)
    case(cases, '_control/marker-slot', 'eth_getStorageAt', [marker, '0x0', 'latest'], expected_control='0x'+word(0))
    case(cases, '_control/chain-id', 'eth_chainId', [], expected_control=hex(chain_id))

    def creation(code, gas=gas, **fields):
        return dict({'from': sender, 'gas': gas, 'gasPrice': price, 'data': '0x'+code}, **fields)

    # vmTrace push values and order, store and implicit STOP (H20, H21): straight-line programs
    # the bounded VM model executes, including the creation's own fresh storage.
    vm_programs = {
        'vm-push-order': ('600160026003829190805050505050600080f3', 'push',
                          'DUPn and SWAPn push the top n+1 stack words after execution, deepest first.'),
        'vm-push2-short': ('5f6112346112', 'push',
                           'PUSH0 and a complete PUSH2 push 0 and 0x1234. The final PUSH2 pads 0x12 on the right to 0x1200.'),
        'vm-push32-short': ('7f'+'aa'*31, 'push',
                            'PUSH32 with 31 immediate bytes pushes those bytes followed by one zero byte.'),
        'vm-push32-empty': ('7f', 'push',
                            'PUSH32 at the end of the code with no immediate bytes pushes zero.'),
        'vm-store': ('602a600155602a600155600254600760035d60035c600080f3', 'store',
                     'store is set by each completed SSTORE with its key and value, including an unchanged warm write; SLOAD, TSTORE and TLOAD never set it.'),
        'vm-off-end': ('600160020150', 'end',
                       'Code that runs off its end has no synthetic STOP; every pc lies inside code.'),
    }
    for name, (code, kind, requirement) in vm_programs.items():
        for suffix, modes in [('', ['trace', 'stateDiff', 'vmTrace']), ('-vm-only', ['vmTrace'])]:
            if kind != 'store' and suffix:
                continue
            case(cases, name+suffix, 'trace_call', [creation(code), modes, 'latest'],
                 model={'code': '0x'+code, 'creation': True, 'environment': False},
                 probes=[probe('H20', kind, requirement + (' Its presence does not depend on selecting stateDiff.' if kind == 'store' else ''))])

    # CALL/CREATE precheck failures and a CREATE2 collision (H29, H20 sub placement, H09 label).
    child_init = asm(0, 0, 'RETURN')  # Deploys empty code.
    create_frame = lambda path, **extra: dict({'traceAddress': path, 'type': 'create', 'subtraces': 0}, **extra)
    call_frame = lambda path: {'traceAddress': path, 'type': 'call', 'subtraces': 0, 'error': None,
                               'action': {'from': root, 'to': marker, 'value': '0x0', 'callType': 'call'},
                               'result': {'output': words(42)}}
    root_frame = lambda children, **result: {'traceAddress': [], 'type': 'create', 'subtraces': children, 'error': None,
                                             'action': {'from': sender, 'value': '0x0'}, 'result': dict({'address': root}, **result)}
    # A precheck failure keeps its frame, as geth, Erigon, Reth and Besu debug tracers do: an error, no result and no
    # children. H29 owns the frame; H09 owns the label.
    precheck = ('A CALL or CREATE that fails its balance precheck emits a failed frame with no result and no subtraces; '
                'the next sibling follows at [1] and the parent counts both.')
    label = 'A {} that fails its balance precheck has error "Insufficient balance for transfer".'
    debug_calls = {}
    code = asm(0, 0, 0, 0, 1, int(marker, 16), 'GAS', 'CALL', 0, 'MSTORE',
               0, 0, 0, 0, 0, int(marker, 16), 'GAS', 'CALL', 32, 'MSTORE', 64, 0, 'RETURN')
    failed, succeeded = pcs(code, 'CALL')
    debug_calls['precheck-call-value'] = creation(code)
    case(cases, 'precheck-call-value', 'trace_call', [creation(code), ['trace', 'vmTrace'], 'latest'], probes=[
        probe('H29', 'frames', precheck, expected=[
            root_frame(2), {'traceAddress': [0], 'type': 'call', 'subtraces': 0, 'error': '*', 'result': None,
                            'action': {'from': root, 'to': marker, 'value': '0x1', 'callType': 'call'}},
            call_frame([1])]),
        probe('H09', 'frame', label.format('CALL'), select={'traceAddress': [0], 'type': 'call', 'action': {'value': '0x1'}},
              expected={'error': 'Insufficient balance for transfer'}),
        probe('H29', 'outputs', 'The caller continues: the failed CALL pushes 0 and the next CALL succeeds.', expected=[words(0, 1)]),
        probe('H20', 'subs', 'The CALL whose precheck failed has sub null; the sibling that entered a frame has a sub.',
              null=[failed], object=[succeeded])])
    code = asm(int(child_init, 16), 0, 'MSTORE', 5, 27, 1, 'CREATE', 32, 'MSTORE',
               5, 27, 0, 'CREATE', 64, 'MSTORE', 64, 32, 'RETURN')
    child = created_address(root, 1)  # The failed precheck does not consume the creator nonce.
    failed, succeeded = pcs(code, 'CREATE')
    debug_calls['precheck-create-value'] = creation(code)
    case(cases, 'precheck-create-value', 'trace_call', [creation(code), ['trace', 'vmTrace'], 'latest'], probes=[
        probe('H29', 'frames', precheck, expected=[
            root_frame(2), create_frame([0], error='*', action={'from': root, 'value': '0x1', 'init': '0x'+child_init}, result=None),
            create_frame([1], error=None, action={'from': root, 'value': '0x0', 'init': '0x'+child_init},
                         result={'address': child, 'code': '0x'})]),
        probe('H09', 'frame', label.format('CREATE'), select={'traceAddress': [0], 'type': 'create', 'action': {'value': '0x1'}},
              expected={'error': 'Insufficient balance for transfer'}),
        probe('H29', 'outputs', 'The caller continues: the failed CREATE pushes 0 and the next CREATE uses the unchanged creator nonce.',
              expected=[words(0, int(child, 16))]),
        probe('H20', 'subs', 'The CREATE whose precheck failed has sub null; the sibling that entered a frame has a sub.',
              null=[failed], object=[succeeded])])
    # The same calls through geth-style debug tracers: supporting references for H29, not assertions.
    for name, call in debug_calls.items():
        for tracer in ('callTracer', 'flatCallTracer'):
            case(cases, f'{name}-debug-{tracer}', 'debug_traceCall', [call, 'latest', {'tracer': tracer}])
    salt = 0x2a
    code = asm(int(child_init, 16), 0, 'MSTORE', salt, 5, 27, 0, 'CREATE2', 32, 'MSTORE',
               salt, 5, 27, 0, 'CREATE2', 64, 'MSTORE',
               0, 0, 0, 0, 0, int(marker, 16), 'GAS', 'CALL', 96, 'MSTORE', 96, 32, 'RETURN')
    child = '0x'+keccak(b'\xff'+bytes.fromhex(root[2:])+salt.to_bytes(32, 'big')+keccak(bytes.fromhex(child_init)))[12:].hex()
    action = {'from': root, 'value': '0x0', 'init': '0x'+child_init}
    # H29 owns the frame's presence and place (any error label); H09 owns the label.
    case(cases, 'create2-collision', 'trace_call', [creation(code, gas='0x4c4b40'), ['trace'], 'latest'], probes=[
        probe('H29', 'frames', 'A CREATE2 address collision emits a failed create frame with no result; the caller continues with a later sibling at [2].',
              expected=[root_frame(3), create_frame([0], error=None, action=action, result={'address': child, 'code': '0x'}),
                        create_frame([1], error='*', action=action, result=None), call_frame([2])]),
        probe('H09', 'frame', 'A CREATE2 address collision frame has error "Contract address collision".',
              select={'traceAddress': [1], 'type': 'create'}, expected={'error': 'Contract address collision'}),
        probe('H29', 'outputs', 'The collision pushes 0 and the caller continues to a successful CALL.',
              expected=[words(int(child, 16), 0, 1)])])

    # A reverted CREATE inside a call (H09): result {gasUsed, output}, never address or code.
    revert_init = asm(0xdeadbeef, 0, 'MSTORE', 4, 28, 'REVERT')
    steps = execute('0x'+revert_init, 1_000_000)[0]['ops']
    code = asm(int(revert_init, 16), 0, 'MSTORE', len(revert_init)//2, 32-len(revert_init)//2, 0, 'CREATE', 0, 'MSTORE',
               'RETURNDATASIZE', 32, 'MSTORE', 64, 0, 'RETURN')
    case(cases, 'create-reverted', 'trace_call', [creation(code), ['trace'], 'latest'], probes=[
        probe('H09', 'frames', 'A reverted nested CREATE has error "Reverted" and result {gasUsed, output} with its revert bytes and execution gas, without address or code.',
              expected=[root_frame(1), create_frame([0], error='Reverted', action={'from': root, 'value': '0x0', 'init': '0x'+revert_init},
                                                    result={'gasUsed': hex(sum(s['cost'] for s in steps)), 'output': '0xdeadbeef'},
                                                    absent=['address', 'code'])]),
        probe('H09', 'outputs', 'The caller sees CREATE push 0 and four bytes of return data.', expected=[words(0, 4)])])

    # Code the creation cannot deposit (H09 labels): above the EIP-170 size limit, beginning with 0xEF (EIP-3541),
    # or costing more deposit gas than the child has. Each halts the child, which consumes its gas; the caller keeps
    # the 1/64 it withheld and returns CREATE's 0.
    max_code_size = 0x6000
    deposit_size = 24000  # Within the size limit, at 200 gas a byte beyond the child's forwarded gas below.
    for name, init, label, requirement in [
            ('create-code-size-limit', asm(max_code_size+1, 0, 'RETURN'), 'Out of gas',
             'Code above the EIP-170 size limit fails the creation with "Out of gas", as Parity and EIP-170 report it.'),
            ('create-code-deposit-oog', asm(deposit_size, 0, 'RETURN'), 'Out of gas',
             'Code whose deposit costs more than the child\'s remaining gas fails the creation with "Out of gas".'),
            ('create-ef-prefix', asm(0xef, 0, 'MSTORE8', 1, 0, 'RETURN'), 'Invalid code',
             'Code beginning with 0xEF (EIP-3541) fails the creation with "Invalid code", as OpenEthereum reports it.')]:
        code = asm(int(init, 16), 0, 'MSTORE', len(init)//2, 32-len(init)//2, 0, 'CREATE', 0, 'MSTORE', 32, 0, 'RETURN')
        # The deposit case forwards 63/64 of about 1.3M gas, far below the 4.8M its deposit costs, while the caller
        # keeps enough for its own 32-byte deposit; the others have ample gas, so only their code fails them.
        limit = hex(intrinsic(code, True)+1_300_000) if name == 'create-code-deposit-oog' else '0x4c4b40'
        assert name != 'create-code-deposit-oog' or 200*deposit_size > 1_300_000 > 64*(200*32+100)
        case(cases, name, 'trace_call', [creation(code, gas=limit), ['trace'], 'latest'], probes=[
            probe('H09', 'frames', 'The failed creation frame has an error and no result; the caller continues.',
                  expected=[root_frame(1), create_frame([0], error='*', action={'from': root, 'value': '0x0', 'init': '0x'+init}, result=None)]),
            probe('H09', 'frame', requirement, select={'traceAddress': [0], 'type': 'create'}, expected={'error': label}),
            probe('H09', 'outputs', 'The caller sees CREATE push 0.', expected=[words(0)])])

    # A creation's operations complete before its code deposit fails, so they keep ex, the RETURN and the operation
    # before it (MCOPY in one case) included; a RETURN that runs out of gas expanding memory halts, so it has ex null
    # (H20). Each is traced as the root creation and as a child of one.
    deposit = 'The operations of a creation whose code deposit fails completed, so they have ex, the RETURN and the operation before it included; only the creation fails.'
    for name, init, halts, requirement in [
            ('vm-return-deposit-oog', asm(deposit_size, 0, 'RETURN'), False, deposit),
            ('vm-mcopy-deposit-oog', asm(deposit_size, 0, 32, 0, 32, 'MCOPY', 'RETURN'), False, deposit),
            ('vm-return-oog', asm(0xffffffff, 0, 'RETURN'), True,
             'A RETURN that runs out of gas expanding memory halted exceptionally, so it has ex null.')]:
        last = [[pc] for pc in pcs(init, 'RETURN')] if halts else [[op['pc']] for op in execute('0x'+init, 100_000)[0]['ops'][-2:]]
        nested = asm(int(init, 16), 0, 'MSTORE', len(init)//2, 32-len(init)//2, 0, 'CREATE', 0, 'MSTORE', 32, 0, 'RETURN')
        for suffix, code, gas_limit, entered in [('', init, 100_000, []), ('-nested', nested, 1_300_000, pcs(nested, 'CREATE'))]:
            assert 200*deposit_size > gas_limit
            paths = [entered+path for path in last]
            case(cases, name+suffix, 'trace_call',
                 [creation(code, gas=hex(intrinsic(code, True)+gas_limit)), ['trace', 'vmTrace'], 'latest'], probes=[
                     probe('H20', 'ex', requirement + (' The CREATE that entered it has ex.' if suffix else ''),
                           null=paths if halts else [], object=[entered]*bool(entered) + ([] if halts else paths))])

    # trace_callMany item isolation (H16, H26): each item is a separate transaction.
    def item(fields, modes=('trace',)):
        return [dict({'from': sender, 'gas': gas, 'gasPrice': price}, **fields), list(modes)]
    contract = created_address(sender, nonce)  # Deployed by item 0 of each bundle.
    runtime = '3615600b5760003560005d5b60005c60005260206000f3'  # TSTORE(0, calldata word) if any; return TLOAD(0).
    assert pcs(runtime, 'JUMPDEST') == [0x0b]
    case(cases, 'many-transient', 'trace_callMany', [[item({'data': '0x'+deploy(runtime)}),
                                                      item({'to': contract, 'data': words(42)}),
                                                      item({'to': contract, 'data': '0x'})], 'latest'], probes=[
        probe('H16', 'outputs', 'Transient storage written in one item is visible within it and reset for the next item.',
              expected=['0x'+runtime, words(42), words(0)])])
    measure_balance = asm('GAS', int(empty_probe, 16), 'BALANCE', 'POP', 'GAS', 'SWAP1', 'SUB')
    measure_sload = asm('GAS', 0, 'SLOAD', 'POP', 'GAS', 'SWAP1', 'SUB')
    runtime = (measure_balance+asm(0, 'MSTORE')+measure_balance+asm(32, 'MSTORE')
               + measure_sload+asm(64, 'MSTORE')+measure_sload+asm(96, 'MSTORE')+asm(128, 0, 'RETURN'))
    warm_up = asm(int(empty_probe, 16), 'BALANCE', 'POP', 0, 'SLOAD', 'POP')
    # PUSH 3 + BALANCE (2600 cold, 100 warm) or SLOAD (2100 cold, 100 warm) + POP 2 + GAS 2.
    case(cases, 'many-warm', 'trace_callMany', [[item({'data': '0x'+deploy(runtime, warm_up)}),
                                                 item({'to': contract, 'data': '0x'})], 'latest'], probes=[
        probe('H16', 'outputs', 'Accounts and slots warmed by one item are cold again in the next: BALANCE then SLOAD cost cold, then warm.',
              expected=['0x'+runtime, words(2607, 107, 2107, 107)])])
    runtime = asm(int(beneficiary, 16), 'SELFDESTRUCT')
    probe_code = asm(int(contract, 16), 'EXTCODESIZE', 0, 'MSTORE', int(beneficiary, 16), 'BALANCE', 32, 'MSTORE', 64, 0, 'RETURN')
    bundle = lambda modes: [[item({'data': '0x'+deploy(runtime), 'value': '0x5'}),
                             item({'to': contract, 'data': '0x'}, modes), item({'data': '0x'+probe_code})], 'latest']
    case(cases, 'many-selfdestruct', 'trace_callMany', bundle(['trace']), probes=[
        probe('H16', 'outputs', 'A contract created by an earlier item survives SELFDESTRUCT in a later item (EIP-6780): its code remains and its balance moves.',
              expected=['0x'+runtime, '0x', words(len(runtime)//2, 5)])])
    case(cases, 'many-selfdestruct-diff', 'trace_callMany', bundle(['trace', 'stateDiff']), probes=[
        probe('H26', 'account', 'SELFDESTRUCT of a contract created by an earlier item keeps the account: balance changes, code and nonce are unchanged, no deletion markers.',
              index=1, address=contract, expected={'balance': {'*': {'from': '0x5', 'to': '0x0'}}, 'code': '=', 'nonce': '='})])
    runtime = asm('GAS', 2, 0, 'SSTORE', 'GAS', 'SWAP1', 'SUB', 0, 'MSTORE', 32, 0, 'RETURN')
    # The next item rewrites slot 0 from its committed 1: clean and cold, 2100 + 2900, plus PUSH, PUSH and GAS.
    case(cases, 'many-original-value', 'trace_callMany', [[item({'data': '0x'+deploy(runtime, asm(1, 0, 'SSTORE'))}),
                                                           item({'to': contract, 'data': '0x'})], 'latest'], probes=[
        probe('H16', 'outputs', 'Each item snapshots original storage: a slot committed by the previous item is clean and cold (5000 gas), not dirty.',
              expected=['0x'+runtime, words(5008)])])

    # Call-object fields (H14): every defined field takes effect or is rejected.
    ret42, ret1 = asm(42, 0, 'MSTORE', 32, 0, 'RETURN'), asm(1, 0, 'MSTORE', 32, 0, 'RETURN')
    base = {'from': sender, 'gas': gas, 'gasPrice': price}
    effect = lambda text, output: probe('H14', 'outputs', text, expected=[output])
    case(cases, 'field-input-only', 'trace_call', [dict(base, input='0x'+ret42), ['trace'], 'latest'],
         probes=[effect('input alone supplies the initcode, which returns word 42.', words(42))])
    case(cases, 'field-data-input-equal', 'trace_call', [dict(base, data='0x'+ret42, input='0x'+ret42), ['trace'], 'latest'],
         probes=[effect('Equal data and input execute once as the initcode.', words(42))])
    case(cases, 'field-data-input-differ', 'trace_call', [dict(base, data='0x'+ret42, input='0x'+ret1), ['trace'], 'latest'],
         probes=[probe('H14', 'error', 'Disagreeing data and input are rejected (-32602 recommended).', recommended=-32602)])
    # An explicit null for an optional member or parameter is the same as omitting it (H14).
    nulls = dict(base, data='0x'+ret42, **dict.fromkeys(['input', 'value', 'nonce', 'maxFeePerBlobGas', 'chainId', 'type', 'accessList',
                                                        'blobVersionedHashes', 'authorizationList', 'maxFeePerGas', 'maxPriorityFeePerGas']))
    case(cases, 'field-null-members', 'trace_call', [nulls, ['trace'], 'latest'],
         probes=[effect('Explicit null members are omitted, so the initcode in data runs and returns word 42.', words(42))])
    case(cases, 'field-null-block', 'trace_call', [dict(base, data='0x'+ret42), ['trace'], None],
         probes=[effect('A null block parameter is latest.', words(42))])
    case(cases, 'callmany-null-block', 'trace_callMany', [[[dict(base, data='0x'+ret42), ['trace']]], None],
         probes=[effect('A null trace_callMany block parameter is latest.', words(42))])
    # Without fee fields nothing else selects a transaction type, so a null list must not select one either.
    unpriced = {'from': sender, 'gas': gas, 'data': '0x'+ret42}
    for member in ['accessList', 'blobVersionedHashes', 'authorizationList']:
        case(cases, f'field-null-{member}-unpriced', 'trace_call', [dict(unpriced, **{member: None}), ['trace'], 'latest'],
             probes=[effect(f'A null {member} is omitted and selects no transaction type, so the unpriced initcode returns word 42.', words(42))])
    sload_gas = asm('GAS', 0, 'SLOAD', 'POP', 'GAS', 'SWAP1', 'SUB', 0, 'MSTORE', 32, 0, 'RETURN')
    case(cases, 'field-access-list', 'trace_call', [dict(base, data='0x'+sload_gas, accessList=[{'address': root, 'storageKeys': ['0x'+word(0)]}]), ['trace'], 'latest'],
         probes=[effect('An access-listed slot of the creation address is warm: PUSH, SLOAD 100, POP and GAS cost 107.', words(107))])
    case(cases, 'field-access-list-absent', 'trace_call', [dict(base, data='0x'+sload_gas), ['trace'], 'latest'],
         probes=[effect('Without an access list the same SLOAD is cold: 2107.', words(2107))])
    digest = keccak(b'\x05'+rlp.encode([chain_id, bytes.fromhex(marker[2:]), nonce]))
    signature = key.sign_msg_hash(digest)
    authorization = {'chainId': hex(chain_id), 'address': marker, 'nonce': hex(nonce), 'yParity': hex(signature.v),
                     'r': hex(signature.r), 's': hex(signature.s)}
    delegated = {'from': funder, 'to': sender, 'gas': gas, 'gasPrice': price, 'data': '0x'}
    # Legacy gasPrice with an authorizationList matches no signed transaction type. A simulation
    # accepts the mix (decided 2026-10-03): gasPrice prices the call as both fee caps would, and the
    # authorization still applies. The -1559 twins below assert the same authorization with EIP-1559 fees.
    case(cases, 'field-authorization', 'trace_call', [dict(delegated, authorizationList=[authorization]), ['trace'], 'latest'],
         probes=[effect('A legacy gasPrice with an authorizationList is accepted and priced as both fee caps; the valid '
                        'authorization still delegates key 1 to the marker contract, which returns word 42.', words(42))])
    case(cases, 'field-authorization-absent', 'trace_call', [delegated, ['trace'], 'latest'],
         probes=[effect('Without the authorization the same call reaches an EOA and returns no bytes.', '0x')])
    typed = {'from': funder, 'to': sender, 'gas': gas, 'maxFeePerGas': price, 'maxPriorityFeePerGas': price, 'data': '0x'}
    case(cases, 'field-authorization-1559', 'trace_call', [dict(typed, authorizationList=[authorization]), ['trace'], 'latest'],
         probes=[effect('A valid authorization on an EIP-1559-priced call delegates key 1 to the marker contract, which returns word 42.', words(42))])
    case(cases, 'field-authorization-absent-1559', 'trace_call', [typed, ['trace'], 'latest'],
         probes=[effect('Without the authorization the same EIP-1559-priced call reaches an EOA and returns no bytes.', '0x')])
    caller = '0x'+asm('CALLER', 0, 'MSTORE', 32, 0, 'RETURN')
    fee_default = {'topic': 'H15', 'reason': 'The zero-address sender is unfunded, so the call runs only if its fees are zero; an error rejects the fee, not the from default.'}
    case(cases, 'field-from-omitted', 'trace_call', [{'gas': gas, 'input': caller}, ['trace'], 'latest'],
         probes=[dict(effect('An omitted from defaults to the zero address, observed by CALLER.', words(0)), depends=fee_default)])
    # Explicit zero fees (the H15 exemption) and data rather than input (H14) leave only the from default under test.
    case(cases, 'field-from-omitted-zero-fee', 'trace_call', [{'gas': gas, 'gasPrice': '0x0', 'data': caller}, ['trace'], 'latest'],
         probes=[dict(effect('An omitted from defaults to the zero address, observed by CALLER, on an explicitly zero-fee call.', words(0)), depends=fee_default)])
    gas_call = {'from': sender, 'input': '0x'+asm('GAS', 0, 'MSTORE', 32, 0, 'RETURN')}
    case(cases, 'field-gas-omitted-eth-call', 'eth_call', [gas_call, 'latest'])
    case(cases, 'field-gas-omitted', 'trace_call', [gas_call, ['trace'], 'latest'],
         probes=[probe('H14', 'same-output', 'Omitted gas follows the client\'s eth_call default at the selected state: GAS reports the same value.',
                       reference='field-gas-omitted-eth-call')])
    case(cases, 'field-gas-null', 'trace_call', [dict(gas_call, gas=None), ['trace'], 'latest'],
         probes=[probe('H14', 'same-output', 'An explicit null gas is omitted: GAS reports the same value as the omitted-gas twin.',
                       reference='field-gas-omitted')])
    # Only omitted or null gas takes the default (H15). An explicit 0 is a supplied limit below the
    # intrinsic cost, so the call is rejected rather than defaulted or traced as out of gas.
    zero_gas = dict(gas_call, gas='0x0')
    zero_rejected = probe('H15', 'error', 'An explicit gas of 0 is a zero limit that fails the intrinsic-gas check: the call is rejected '
                          '(-38013 recommended) with no trace, never run with the default budget or traced out of gas.', recommended=-38013)
    case(cases, 'field-gas-zero-eth-call', 'eth_call', [zero_gas, 'latest'],
         probes=[dict(zero_rejected, control='eth_call parity control for field-gas-zero; the rule follows eth_simulateV1 and '
                      'eth_call in every client but Erigon, whose eth_call treats 0 as omitted.')])
    case(cases, 'field-gas-zero', 'trace_call', [zero_gas, ['trace'], 'latest'], probes=[zero_rejected])
    case(cases, 'field-gas-zero-many', 'trace_callMany', [[[zero_gas, ['trace']]], 'latest'],
         probes=[dict(zero_rejected, requirement='A trace_callMany item with an explicit gas of 0 fails the intrinsic-gas check, '
                      'so the whole request is rejected (-38013 recommended) with no partial results.')])
    # A zero-price, explicitly over-cap call discovers this server's cap without
    # making any one implementation's default budget a portable constant.
    cap_reference = 'field-gas-cap-eth-call'
    case(cases, cap_reference, 'eth_call', [dict(gas_call, gas=hex(2**64-1), gasPrice='0x0'), 'latest'])
    for label, gas_price in [('allowance', int(balance, 16)//100_000), ('funded', int(price, 16))]:
        priced = dict(gas_call, gasPrice=hex(gas_price))
        reference = f'field-gas-omitted-{label}-eth-call'
        bounded = probe('H15', 'gas-output-bound', 'A priced omitted-gas budget must not exceed the RPC cap, even when eth_call and trace_call agree.',
                        reference=cap_reference)
        dependency = {'topic': 'H15', 'reason': 'The client may reject its default gas budget for insufficient funds; gas defaulting requires a successful eth_call control.'}
        case(cases, reference, 'eth_call', [priced, 'latest'], probes=[dict(bounded, depends=dependency)])
        paired = probe('H15', 'same-output', 'A priced omitted-gas call follows eth_call defaulting, including any smaller sender allowance or block limit.',
                       reference=reference, depends=dependency)
        case(cases, f'field-gas-omitted-{label}', 'trace_call', [priced, ['trace'], 'latest'],
             probes=[paired, dict(bounded, depends=dependency)])
        case(cases, f'field-gas-omitted-{label}-many', 'trace_callMany', [[[priced, ['trace']]], 'latest'],
             probes=[dict(paired, index=0), dict(bounded, index=0, depends=dependency)])
    case(cases, 'field-chain-id', 'trace_call', [dict(base, input='0x'+ret42, chainId=hex(chain_id)), ['trace'], 'latest'],
         probes=[effect('A matching chainId is accepted and the initcode returns word 42.', words(42))])
    case(cases, 'field-chain-id-mismatch', 'trace_call', [dict(base, input='0x'+ret42, chainId='0x1'), ['trace'], 'latest'],
         probes=[probe('H14', 'error', 'A chainId that does not match the chain rejects the request; it is invalid regardless of state '
                       '(-32602 recommended).', recommended=-32602)])
    # A blob call (blob hashes or a blob fee cap) whose maxFeePerBlobGas is omitted or 0 runs with BLOBBASEFEE 0 (H15).
    # A blob call needs a recipient, so it calls the genesis CREATE2 factory, whose child deploys the BLOBBASEFEE word
    # it read as its code.
    factory = '0x4e59b44847b379578588920ca78fbf26c0b4956c'
    assert alloc[factory]['code'].startswith('0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe03601600081')
    head = read(ROOT/'fixtures/chains/raw-validation/headblock.json')
    blob_base_fee = fake_exponential(1, int(head['excessBlobGas'], 16), genesis['config']['blobSchedule']['prague']['baseFeeUpdateFraction'])
    blob_init = asm('BLOBBASEFEE', 0, 'MSTORE', 32, 0, 'RETURN')
    versioned = next(iter(read(ROOT/'fixtures/blobs.json')))
    blob_call = {'from': sender, 'to': factory, 'gas': gas, 'maxFeePerGas': price, 'maxPriorityFeePerGas': price,
                 'data': '0x'+word(0)+blob_init}
    for name, fields, value, requirement in [
            ('blob-fee-defaulted', {'blobVersionedHashes': [versioned]}, 0,
             'A blob call without maxFeePerBlobGas runs with BLOBBASEFEE 0.'),
            ('blob-fee-zero', {'blobVersionedHashes': [versioned], 'maxFeePerBlobGas': '0x0'}, 0,
             'An explicit zero maxFeePerBlobGas is accepted, not rejected, and runs with BLOBBASEFEE 0.'),
            ('blob-fee-priced', {'blobVersionedHashes': [versioned], 'maxFeePerBlobGas': hex(blob_base_fee)}, blob_base_fee,
             'A maxFeePerBlobGas that covers the blob base fee keeps the selected block\'s BLOBBASEFEE.'),
            ('blob-fee-none', {}, blob_base_fee, 'A call without blob fields keeps the selected block\'s BLOBBASEFEE.')]:
        case(cases, name, 'trace_call', [dict(blob_call, **fields), ['trace'], 'latest'], probes=[
            probe('H15', 'frame', requirement+' The factory\'s CREATE2 child deploys the word it read.',
                  select={'traceAddress': [0], 'type': 'create'}, expected={'error': None, 'result': {'code': words(value)}})])
    # The blob fee itself: each blob call runs the same gas at the same price as its non-blob twin, so the sender's
    # extra charge in stateDiff is the blob fee alone, blob gas times the blob base fee for a positive cap and nothing
    # for an omitted or zero one.
    blob_gas = 131072  # GAS_PER_BLOB (EIP-4844)
    reference = 'blob-fee-none-stateDiff'
    case(cases, reference, 'trace_call', [blob_call, ['stateDiff'], 'latest'])
    for name, fields, charged in [('blob-fee-defaulted', {'blobVersionedHashes': [versioned]}, 0),
                                  ('blob-fee-zero', {'blobVersionedHashes': [versioned], 'maxFeePerBlobGas': '0x0'}, 0),
                                  ('blob-fee-priced', {'blobVersionedHashes': [versioned], 'maxFeePerBlobGas': hex(blob_base_fee)},
                                   blob_gas*blob_base_fee)]:
        requirement = (f'A covering positive maxFeePerBlobGas is charged: blob gas {blob_gas} at blob base fee {blob_base_fee}'
                       if charged else 'A blob call whose maxFeePerBlobGas is omitted or 0 pays no blob fee')
        case(cases, name+'-stateDiff', 'trace_call', [dict(blob_call, **fields), ['stateDiff'], 'latest'], probes=[
            probe('H15', 'extra-charge', requirement+f', so the sender pays {charged} wei more than the same call without blob fields.',
                  address=sender, reference=reference, expected=charged)])
    # A positive blob fee cap on a call without execution fee fields: only the execution fees decide whether execution
    # is priced, so it pays no gas, while the blob fee is priced on its own at the selected block's BLOBBASEFEE (H15).
    unpriced = {k: v for k, v in blob_call.items() if k not in ('maxFeePerGas', 'maxPriorityFeePerGas')}
    cap_only = dict(unpriced, blobVersionedHashes=[versioned], maxFeePerBlobGas=hex(blob_base_fee))
    requirement = 'A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block\'s BLOBBASEFEE.'
    deployed = probe('H15', 'frame', requirement+' The factory\'s CREATE2 child deploys the word it read.',
                     select={'traceAddress': [0], 'type': 'create'}, expected={'error': None, 'result': {'code': words(blob_base_fee)}})
    case(cases, 'blob-fee-cap-unpriced', 'trace_call', [cap_only, ['trace'], 'latest'], probes=[deployed])
    # eth_call returns the factory's child address.
    case(cases, 'blob-fee-cap-unpriced-eth-call', 'eth_call', [cap_only, 'latest'], probes=[
        probe('H15', 'outputs', requirement, expected=[None], control='eth_call parity control for blob-fee-cap-unpriced.')])
    reference = 'blob-fee-none-unpriced-stateDiff'
    case(cases, reference, 'trace_call', [unpriced, ['stateDiff'], 'latest'])
    charged = blob_gas*blob_base_fee
    case(cases, 'blob-fee-cap-unpriced-stateDiff', 'trace_call', [cap_only, ['stateDiff'], 'latest'], probes=[
        probe('H15', 'extra-charge', f'A covering positive maxFeePerBlobGas is charged on an unpriced call: blob gas {blob_gas} at '
              f'blob base fee {blob_base_fee}, so the sender pays {charged} wei more than the same call without blob fields.',
              address=sender, reference=reference, expected=charged)])
    # Fee and type field combinations no signed transaction carries (H14, decided 2026-10-03 from client source,
    # upstream Geth and EIP-1559's legacy mapping). gasPrice with maxFeePerGas or maxPriorityFeePerGas is rejected.
    # A legacy gasPrice otherwise serves as both execution fee caps, with an authorization list or blob fields
    # too, and the blob fee is priced on its own (H15). type never changes execution: the fields present decide
    # and none is dropped. The legacy and dynamic prices differ, so GASPRICE shows which fee priced the call: a
    # creation returns it, a blob call's CREATE2 child deploys it (BLOBBASEFEE is H15's, under blob-fee-*), and
    # an authorization call returns the marker's 42 when the authorization applied. Each case has an eth_call
    # twin, recorded only.
    legacy, dynamic = price, hex(int(price, 16) * 3 // 2)
    fees = {'gasPrice': {'gasPrice': legacy}, 'dynamic': {'maxFeePerGas': dynamic, 'maxPriorityFeePerGas': dynamic}}
    gas_price = asm('GASPRICE', 0, 'MSTORE', 32, 0, 'RETURN')
    capped = {'maxFeePerBlobGas': hex(blob_base_fee)}
    combos = {
        'gasprice-maxfee': ('price', {'gasPrice': legacy, 'maxFeePerGas': dynamic}),
        'gasprice-tip': ('price', {'gasPrice': legacy, 'maxPriorityFeePerGas': dynamic}),
        'gasprice-dynamic': ('price', {**fees['gasPrice'], **fees['dynamic']}),
        'gasprice-dynamic-equal': ('price', {'gasPrice': legacy, 'maxFeePerGas': legacy, 'maxPriorityFeePerGas': legacy}),
        'untyped-dynamic': ('price', fees['dynamic']),
        'type0-gasprice': ('price', {'type': '0x0', **fees['gasPrice']}),
        'type0-dynamic': ('price', {'type': '0x0', **fees['dynamic']}),
        'type1-gasprice': ('price', {'type': '0x1', 'accessList': [], **fees['gasPrice']}),
        'type1-dynamic': ('price', {'type': '0x1', 'accessList': [], **fees['dynamic']}),
        'type2-gasprice': ('price', {'type': '0x2', **fees['gasPrice']}),
        'type2-dynamic': ('price', {'type': '0x2', **fees['dynamic']}),
        'auth-type4-dynamic': ('auth', {'type': '0x4', **fees['dynamic']}),
        'auth-type4-gasprice': ('auth', {'type': '0x4', **fees['gasPrice']}),
        'auth-gasprice-dynamic': ('auth', {**fees['gasPrice'], **fees['dynamic']}),
        'auth-type2-dynamic': ('auth', {'type': '0x2', **fees['dynamic']}),
        'blob-type3-dynamic': ('blob', {'type': '0x3', **capped, **fees['dynamic']}),
        'blob-gasprice': ('blob', fees['gasPrice']),
        'blob-gasprice-capped': ('blob', {**capped, **fees['gasPrice']}),
        'blob-type3-gasprice': ('blob', {'type': '0x3', **capped, **fees['gasPrice']}),
        'blob-type2-dynamic': ('blob', {'type': '0x2', **capped, **fees['dynamic']}),
    }
    for name, (shape, fields) in combos.items():
        both = 'gasPrice' in fields and ('maxFeePerGas' in fields or 'maxPriorityFeePerGas' in fields)
        priced = int(fields['gasPrice'] if 'gasPrice' in fields else dynamic, 16)
        typed = f' with type {int(fields["type"], 16)}, which does not change execution,' if 'type' in fields else ''
        if shape == 'price':
            call, types = dict({'from': sender, 'gas': gas, 'data': '0x'+gas_price}, **fields), ['trace']
            outcome = probe('H14', 'outputs', f'The call runs{typed} at GASPRICE {priced}, '
                            + ('its legacy gasPrice serving as both fee caps.' if 'gasPrice' in fields else 'from its dynamic fee caps.'),
                            expected=[words(priced)])
            twin = [words(priced)]
        elif shape == 'auth':
            call, types = dict({'from': funder, 'to': sender, 'gas': gas, 'data': '0x', 'authorizationList': [authorization]}, **fields), ['trace']
            outcome = probe('H14', 'outputs', f'The call runs{typed} with its authorization applied, so the delegated marker returns word 42.',
                            expected=[words(42)])
            twin = [words(42)]
        else:
            call, types = dict({'from': sender, 'to': factory, 'gas': gas, 'data': '0x'+word(0)+gas_price, 'blobVersionedHashes': [versioned]}, **fields), ['trace', 'stateDiff']
            outcome = probe('H14', 'frame', f'The blob call runs{typed} at GASPRICE {priced}, the word its CREATE2 child deploys.',
                            select={'traceAddress': [0], 'type': 'create'}, expected={'error': None, 'result': {'code': words(priced)}})
            twin = [None]
        if both:
            outcome = probe('H14', 'error', 'gasPrice with maxFeePerGas or maxPriorityFeePerGas is a fee combination no call can carry, '
                            'so the call is rejected (-32602 recommended).', recommended=-32602)
        case(cases, 'combo-'+name, 'trace_call', [call, types, 'latest'], probes=[outcome])
        # eth_call returns the creation's GASPRICE word, the marker's 42, or the factory's child address.
        case(cases, f'combo-{name}-eth-call', 'eth_call', [call, 'latest'],
             probes=[dict(outcome, control='eth_call parity control for combo-'+name+'.') if both else
                     probe('H14', 'outputs', outcome['requirement'], expected=twin, control='eth_call parity control for combo-'+name+'.')])
    # A supplied nonce is accepted but neither validated nor used: the creation address follows the state nonce (H15).
    address = asm('ADDRESS', 0, 'MSTORE', 32, 0, 'RETURN')
    for name, supplied in [('field-nonce-above', nonce+3), ('field-nonce-below', nonce-3)]:
        case(cases, name, 'trace_call', [creation(address, nonce=hex(supplied)), ['trace'], 'latest'], probes=[
            probe('H15', 'outputs', f'A supplied nonce {supplied} is ignored: the creation runs at the address of state nonce {nonce}.',
                  expected=[words(int(root, 16))])])
    # Positional overrides (H15) are optional, so each takes effect or the request is rejected; an ignored override fails.
    # State overrides give the codeless empty probe code; block overrides move NUMBER away from the selected block's.
    overridden = lambda text, *outputs: probe('H15', 'outputs', text+' (-32602 recommended); it is never ignored.',
                                               expected=list(outputs), or_rejected=-32602)
    reached = dict(base, to=empty_probe)
    read_self = lambda *read: asm(*read, 0, 'MSTORE', 32, 0, 'RETURN')
    number = 0x1234
    for name, override, output, text in [
            ('code', {'code': '0x'+ret42}, words(42), 'overridden code runs and returns word 42'),
            ('balance', {'code': '0x'+read_self('ADDRESS', 'BALANCE'), 'balance': hex(0x1234)}, words(0x1234),
             'an overridden balance is what BALANCE reads'),
            ('storage', {'code': '0x'+read_self(0, 'SLOAD'), 'stateDiff': {'0x'+word(0): '0x'+word(7)}}, words(7),
             'a stateDiff slot is what SLOAD reads')]:
        case(cases, f'override-state-{name}', 'trace_call', [reached, ['trace'], 'latest', {empty_probe: override}],
             probes=[overridden(f'A positional state override map takes effect, so {text}, or the request is rejected', output)])
    case(cases, 'override-state-many', 'trace_callMany', [[[reached, ['trace']], [reached, ['trace']]], 'latest', {empty_probe: {'code': '0x'+ret42}}],
         probes=[overridden('A trace_callMany state override map applies once before the first item, so the overridden code returns word 42 '
                            'in both items, or the request is rejected', words(42), words(42))])
    numbered = dict(base, data='0x'+read_self('NUMBER'))
    case(cases, 'override-block-number', 'trace_call', [numbered, ['trace'], 'latest', None, {'number': hex(number)}],
         probes=[overridden(f'A positional block override replaces the block number, so NUMBER reads {hex(number)}, or the request is rejected',
                            words(number))])
    case(cases, 'override-block-number-many', 'trace_callMany', [[[numbered, ['trace']]], 'latest', None, {'number': hex(number)}],
         probes=[overridden(f'A trace_callMany block override replaces the block number, so NUMBER reads {hex(number)}, or the request is rejected',
                            words(number))])
    case(cases, 'override-state-exclusive', 'trace_call',
         [reached, ['trace'], 'latest', {empty_probe: {'code': '0x'+ret42, 'state': {}, 'stateDiff': {}}}],
         probes=[probe('H14', 'error', 'An account override with both state and stateDiff is rejected (-32602 recommended).', recommended=-32602)])
    # A member that is neither an address nor a wrapper key is an unsupported shape, so the override is never silently dropped.
    misspelled = {'stateOverride': {empty_probe: {'code': '0x'+ret42}}}
    for name, method, params in [('override-unknown-member', 'trace_call', [reached, ['trace'], 'latest', misspelled]),
                                 ('override-unknown-member-many', 'trace_callMany', [[[reached, ['trace']]], 'latest', misspelled])]:
        case(cases, name, method, params, probes=[
            probe('H14', 'error', 'An override object with an unknown member is rejected (-32602 recommended).', recommended=-32602)])
    return {'description': 'Programs on the raw-validation chain: vmTrace push, store and code end; precheck failures, collision, reverted and undeployable CREATEs; callMany item isolation; call-object fields; blob fee and nonce handling; positional overrides.',
                'model_nonce': nonce, 'cases': cases}


def forks():
    chain = ROOT/'fixtures/chains/forks'
    blocks = load_chain(chain/'chain.rlp')
    genesis = read(chain/'genesis.json')
    forkenv = read(chain/'forkenv.json')
    headers = {h['number']: h for h in read(chain/'headers.json')}
    codes = {'0x'+a.lower(): v.get('code', '0x') for a, v in genesis['alloc'].items()}
    coinbase = '0x'+'00'*20
    sender = '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f'
    base_reward = lambda n: (5 if n < int(forkenv['HIVE_FORK_BYZANTIUM']) else 3 if n < int(forkenv['HIVE_FORK_CONSTANTINOPLE']) else 2)*10**18

    def records(first, last):
        """Per block, the root frame of each transaction, then the block reward and uncle rewards."""
        out = []
        for n in range(first, last+1):
            block = blocks[hex(n)]
            assert block['difficulty'] > 0 and block['miner'] == coinbase
            for i, tx in enumerate(block['transactions']):
                # Only code-free or non-calling targets: each transaction is exactly its root frame.
                code = codes.get(tx['to'], '0x')
                assert tx['to'] not in [None, coinbase] and not {0xf0, 0xf1, 0xf2, 0xf4, 0xf5, 0xfa, 0xff} & set(opcodes(code)), tx
                out.append({'type': 'call', 'blockNumber': n, 'blockHash': block['hash'], 'transactionHash': tx['hash'],
                            'transactionPosition': i, 'traceAddress': [], 'subtraces': 0,
                            'action': {'from': tx['sender'], 'to': tx['to'], 'value': hex(tx['value']), 'callType': 'call'}})
            out += reward_records(n)
        return out

    def reward_records(n):
        block = blocks[hex(n)]
        reward = base_reward(n)
        rewards = [('block', block['miner'], reward+len(block['uncles'])*reward//32)]
        rewards += [('uncle', u['miner'], (u['number']+8-n)*reward//8) for u in block['uncles']]
        return [{'type': 'reward', 'blockNumber': n, 'blockHash': block['hash'], 'traceAddress': [], 'subtraces': 0,
                 'action': {'author': author, 'rewardType': kind, 'value': hex(value)}} for kind, author, value in rewards]

    to_coinbase = lambda r: r['type'] == 'reward' and r['action']['author'] == coinbase
    from_sender = lambda r: r['type'] == 'call' and r['action']['from'] == sender
    cases = []
    beacon = '0x000F3df6D732807Ef1319fB7B8bB8522d0Beac02'
    funder = '0x0c2c51a0990aee1d73c1228de158688341557508'
    assert not any(tx['sender'] == funder for b in blocks.values() if b['number'] <= 55 for tx in b['transactions'])
    assert int(genesis['alloc'][funder[2:]].get('nonce', '0x0'), 16) == 0
    address = created_address(funder, 0)
    assert address not in codes
    base = {'from': funder, 'gas': '0x493e0', 'gasPrice': '0x77359400'}
    # Empty calldata writes 42 to slot zero; nonempty calldata deletes the account, in the
    # second variant after writing 7 to slot zero in the same call.
    for name, runtime, detail in [
            ('many-write-delete-storage', '36156008576000ff5b602a60005500', 'the preceding item wrote slot zero to 42'),
            ('many-rewrite-delete-storage', '3615600d5760076000556000ff5b602a60005500',
             'the preceding item wrote slot zero to 42 and the deleting call rewrote it to 7')]:
        bundle = [[dict(base, data='0x'+deploy(runtime)), ['trace', 'stateDiff']],
                  [dict(base, to=address, data='0x'), ['trace', 'stateDiff']],
                  [dict(base, to=address, data='0x01'), ['trace', 'stateDiff']]]
        case(cases, name, 'trace_callMany', [bundle, '0x37'], probes=[
            probe('H26', 'account', 'Before Cancun the final item deletes the account created by an earlier item.',
                  index=2, address=address, expected={'balance': {'-': '0x0'}, 'nonce': {'-': '0x1'}, 'code': {'-': '0x'+runtime}}),
            probe('H26', 'deleted-storage', f'Account deletion wipes all storage, so the deleted account reports storage {{}}, although {detail}.',
                  index=2, address=address)])
    timestamp = int(headers['0x38']['timestamp'], 16)
    history = 8191  # EIP-4788 ring buffer length.
    # Block 56 wrote the ring-buffer slots: the chain state every build must show. Block 55
    # state predates that write, which is the H28 property itself, so those reads are
    # probes, not setup controls (the names are kept for the captured requests).
    for number, stored, root in [('0x37', 0, 0), ('0x38', timestamp, int(headers['0x38']['parentBeaconBlockRoot'], 16))]:
        n = int(number, 16)
        slots = [('timestamp', hex(timestamp % history), stored), ('root', hex(timestamp % history + history), root)]
        for label, slot, value in slots:
            if value:
                case(cases, f'_control/beacon-{label}-{n}', 'eth_getStorageAt', [beacon, slot, number], expected_control='0x'+word(value))
            else:
                case(cases, f'_control/beacon-{label}-{n}', 'eth_getStorageAt', [beacon, slot, number], probes=[
                    probe('H28', 'outputs', f'State at block {n} predates block {n+1}\'s beacon-root write: the {label} slot reads zero.', expected=['0x'+word(0)])])
    rewards = [r for r in records(2, 5) if to_coinbase(r)]
    requirement = 'A reward matches toAddress by author, after its block\'s transactions: block reward, then uncle rewards in ommer order.'
    case(cases, 'rewards-to', 'trace_filter', [{'fromBlock': '0x2', 'toBlock': '0x5', 'toAddress': [coinbase]}],
         probes=[probe('H23', 'records', requirement, expected=rewards)])
    intersection = 'A reward has no from side, so an intersection with a populated fromAddress excludes it.'
    case(cases, 'rewards-intersection', 'trace_filter', [{'fromBlock': '0x2', 'toBlock': '0x5', 'fromAddress': [sender], 'toAddress': [coinbase], 'mode': 'intersection'}],
         probes=[probe('H23', 'records', intersection, expected=[],
                       depends={'topic': 'H03', 'reason': 'The request names the default mode explicitly, so a server that rejects the mode field fails before matching rewards.'})])
    # Intersection is the default: omitting mode leaves only reward matching under test.
    case(cases, 'rewards-intersection-default', 'trace_filter', [{'fromBlock': '0x2', 'toBlock': '0x5', 'fromAddress': [sender], 'toAddress': [coinbase]}],
         probes=[probe('H23', 'records', intersection+' Intersection is the default mode.', expected=[])])
    union = [r for r in records(2, 3) if to_coinbase(r) or from_sender(r)]
    case(cases, 'rewards-union', 'trace_filter', [{'fromBlock': '0x2', 'toBlock': '0x3', 'fromAddress': [sender], 'toAddress': [coinbase], 'mode': 'union'}],
         probes=[probe('H23', 'records', 'In union mode a toAddress match by author suffices for a reward; sender roots precede their block\'s rewards.', expected=union)])
    selected = [r for r in records(2, 5) if from_sender(r)]
    case(cases, 'sender-skip', 'trace_filter', [{'fromBlock': '0x2', 'toBlock': '0x5', 'fromAddress': [sender], 'after': 2, 'count': 3}],
         probes=[probe('H03', 'records', 'Filter first, then skip after matching records and take count, across block boundaries.', expected=selected[2:5])])
    selected = [r for r in records(2, 4) if to_coinbase(r) or from_sender(r)]
    case(cases, 'rewards-window', 'trace_filter', [{'fromBlock': '0x2', 'toBlock': '0x4', 'fromAddress': [sender], 'toAddress': [coinbase], 'mode': 'union', 'after': 3, 'count': 5}],
         probes=[probe('H03', 'records', 'A page over matching records crosses a block boundary and reward records in block, transaction, reward order.', expected=selected[3:8])])
    case(cases, 'range-reversed', 'trace_filter', [{'fromBlock': '0x3', 'toBlock': '0x2'}],
         probes=[probe('H06', 'error', 'An explicit fromBlock above toBlock is rejected (-32602 recommended), as eth_getLogs does.', recommended=-32602)])
    genesis_requirement = 'The genesis block has no transaction or reward records.'
    case(cases, 'genesis-block', 'trace_block', ['0x0'], probes=[probe('H05', 'records', genesis_requirement, expected=[])])
    case(cases, 'genesis-replay', 'trace_replayBlockTransactions', ['0x0', ['trace']], probes=[probe('H05', 'records', genesis_requirement+' Block replay returns [].', expected=[])])
    case(cases, 'genesis-filter', 'trace_filter', [{'fromBlock': '0x0', 'toBlock': '0x0'}], probes=[probe('H05', 'records', genesis_requirement, expected=[])])
    # Block 1 only deploys contracts whose initcode makes no calls, so no frame of blocks 1-2 has the coinbase as recipient.
    assert all(tx['to'] is None and not {0xf1, 0xf2, 0xf4, 0xfa, 0xff} & set(opcodes(tx['data'])) for tx in blocks['0x1']['transactions'])
    case(cases, 'genesis-range-rewards', 'trace_filter', [{'fromBlock': '0x0', 'toBlock': '0x2', 'toAddress': [coinbase]}],
         probes=[probe('H05', 'records', 'A range from genesis contributes no genesis reward; blocks 1 and 2 contribute their block rewards.',
                       expected=reward_records(1)+reward_records(2))])
    call = {'from': sender, 'to': beacon, 'data': '0x'+word(timestamp), 'gas': '0x927c0', 'gasPrice': '0x77359400'}
    for number, output in [('0x37', '0x'), ('0x38', headers['0x38']['parentBeaconBlockRoot'])]:
        n = int(number, 16)
        case(cases, f'beacon-trace-{n}', 'trace_call', [call, ['trace'], number],
             probes=[probe('H28', 'outputs', f'trace_call at block {n} reads the beacon root of timestamp {timestamp} only if block {n} stored it.', expected=[output])])
        case(cases, f'beacon-many-{n}', 'trace_callMany', [[[call, ['trace']]], number],
             probes=[probe('H28', 'outputs', f'The first trace_callMany item at block {n} runs on the same post-block state as trace_call.', expected=[output]),
                     probe('H28', 'same-output', 'The one-item trace_callMany output equals trace_call at the same block.', reference=f'beacon-trace-{n}', index=0)])
    # An explicit null trace_filter member is the same as omitting it (H14).
    case(cases, 'filter-null-members', 'trace_filter',
         [{'fromBlock': '0x2', 'toBlock': '0x5', **dict.fromkeys(['fromAddress', 'toAddress', 'mode', 'after', 'count'])}],
         probes=[probe('H14', 'records', 'Null mode, after, count and address lists are omitted, so blocks 2-5 return every record.',
                       expected=records(2, 5))])
    # A member name in another letter case is honored as the member it matches or rejected, never ignored (H14).
    # Ignoring TOBLOCK would leave toBlock at the head, so block 4's reward record would follow.
    assert int(read(chain/'headblock.json')['number'], 16) > 3 and reward_records(4)
    case(cases, 'filter-case-variant-member', 'trace_filter', [{'fromBlock': '0x2', 'TOBLOCK': '0x3'}],
         probes=[probe('H14', 'records', 'TOBLOCK takes effect as toBlock, so blocks 2-3 return every record, or the request is '
                       'rejected (-32602 recommended); never ignored, which would widen the range to the head.',
                       expected=records(2, 3), or_rejected=-32602)])
    # The fromBlock twin names the head by number: a null or omitted fromBlock is latest, so the range is valid
    # without depending on block tag support (H32).
    for bound, twin in [('toBlock', {'fromBlock': '0x2'}), ('fromBlock', {'toBlock': read(chain/'headblock.json')['number']})]:
        case(cases, f'filter-omitted-{bound}', 'trace_filter', [twin])
        case(cases, f'filter-null-{bound}', 'trace_filter', [dict(twin, **{bound: None})],
             probes=[probe('H14', 'same-result', f'A null {bound} is omitted, so it resolves to the same latest head.',
                           reference=f'filter-omitted-{bound}')])
    # Call depth limit (H29, H09). Before EIP-150 a CALL forwards exactly the gas it requests, so at a Homestead
    # block a contract that calls itself reaches the 1024 limit for well under a million gas; after EIP-150 the
    # 63/64 rule puts that depth out of reach of any practical gas cap. Each frame keeps 512 gas for its own exit.
    # Only the deepest frame's CALL returns 0; it then also attempts a CREATE, which fails the same check.
    head = asm(0, 0, 0, 0, 0, 'ADDRESS', 0x200, 'GAS', 'SUB', 'CALL')

    def recursion(fail):
        runtime = head + asm(len(head)//2 + 3 + len(fail)//2, 'JUMPI') + fail + asm('JUMPDEST', 'STOP')
        child = deploy(runtime)
        loader = lambda offset: asm(len(child)//2, offset, 0, 'CODECOPY', len(child)//2, 0, 0, 'CREATE',
                                    0, 0, 0, 0, 0, 'DUP6', 0x200, 'GAS', 'SUB', 'CALL', 'POP', 'POP', 'STOP')
        assert len(loader(len(loader(0))//2)) == len(loader(0))
        return loader(len(loader(0))//2) + child
    root = recursion(asm(0, 0, 0, 'CREATE', 'POP'))
    homestead = hex(int(forkenv['HIVE_FORK_TANGERINE']) - 1)
    case(cases, 'depth-limit', 'trace_call', [{'from': sender, 'data': '0x'+root, 'gas': '0x200000', 'gasPrice': '0x0'}, ['trace'], homestead],
         probes=[probe('H29', 'depth', 'Under the deepest executed frame, at depth 1024, the CALL and CREATE that fail the depth precheck each emit a failed frame with no result and no subtraces.',
                       depth=1024, attempts=['call', 'create']),
                 probe('H09', 'depth', 'A CALL or CREATE that fails the depth precheck has error "Max call depth exceeded".',
                       depth=1024, attempts=['call', 'create'], labels=['Max call depth exceeded']*2),
                 probe('H09', 'gas-bound', 'No frame of the recursion reports more gasUsed than the gas it was given.')])
    # The same recursion, where the deepest frame then makes a zero-value call to the identity precompile:
    # nested zero-value precompile frames are omitted, also when the call fails its depth precheck.
    root = recursion(asm(0, 0, 0, 0, 0, 4, 0x100, 'CALL', 'POP'))
    case(cases, 'depth-limit-precompile', 'trace_call', [{'from': sender, 'data': '0x'+root, 'gas': '0x200000', 'gasPrice': '0x0'}, ['trace'], homestead],
         probes=[probe('H29', 'depth', 'Under the deepest executed frame, at depth 1024, the CALL that fails the depth precheck emits a failed frame, '
                       'and the zero-value call to a precompile that fails the same check emits none.', depth=1024, attempts=['call']),
                 probe('H09', 'gas-bound', 'No frame of the recursion reports more gasUsed than the gas it was given.')])
    # Fork activation of call-object features (H14, decided 2026-10-03): an access list before Berlin, dynamic fee
    # fields before London (even zero ones: no transaction carried them yet), blob fields before Cancun and an
    # authorization list before Prague are rejected (-32003 recommended), and run at their fork. An explicit type
    # is not a feature, so a type with no feature fields runs just before its fork. A trace_call at block N runs
    # under N's rules (H12). Each case has an eth_call twin, recorded only; all calls are unpriced and reach a
    # code-free address.
    chain_id = genesis['config']['chainId']
    target = '0x' + '00'*19 + 'ee'
    assert target not in codes
    key = keys.PrivateKey((1).to_bytes(32, 'big'))
    digest = keccak(b'\x05'+rlp.encode([chain_id, bytes.fromhex(target[2:]), 0]))
    signature = key.sign_msg_hash(digest)
    authorization = {'chainId': hex(chain_id), 'address': target, 'nonce': '0x0', 'yParity': hex(signature.v),
                     'r': hex(signature.r), 's': hex(signature.s)}
    versioned = next(iter(read(ROOT/'fixtures/blobs.json')))
    dynamic = {'maxFeePerGas': '0x0', 'maxPriorityFeePerGas': '0x0'}
    activation = {'berlin': int(forkenv['HIVE_FORK_BERLIN']), 'london': int(forkenv['HIVE_FORK_LONDON'])}
    by_time = lambda t: next(n for n in sorted(int(k, 16) for k in headers) if int(headers[hex(n)]['timestamp'], 16) >= t)
    activation['cancun'] = by_time(genesis['config']['cancunTime'])
    activation['prague'] = by_time(genesis['config']['pragueTime'])
    features = {'berlin': ('access-list', {'accessList': [{'address': target, 'storageKeys': []}]}, '0x1'),
                'london': ('dynamic-fees', dynamic, '0x2'),
                'cancun': ('blob', {**dynamic, 'blobVersionedHashes': [versioned]}, '0x3'),
                'prague': ('authorization', {**dynamic, 'authorizationList': [authorization]}, '0x4')}
    for fork, (feature, fields, kind) in features.items():
        first = activation[fork]
        runs = [(f'fork-{feature}-before', fields, first-1), (f'fork-{feature}-at', fields, first),
                (f'fork-type{int(kind, 16)}-before', {'type': kind}, first-1)]
        for name, extra, block in runs:
            call = dict({'from': sender, 'to': target, 'gas': '0x186a0', 'data': '0x'}, **extra)
            where = f'at block {block}, {"before" if block < first else "at"} {fork.capitalize()} (block {first})'
            if 'type' in extra:
                outcome = probe('H14', 'outputs', f'An explicit type {int(kind, 16)} with no {feature} fields runs {where}: type is not a feature.', expected=['0x'])
            elif block >= first:
                outcome = probe('H14', 'outputs', f'The {feature} fields run {where}.', expected=['0x'])
            else:
                outcome = probe('H14', 'error', f'The {feature} fields {where} name a feature not active at the selected block, so the call is rejected (-32003 recommended).',
                                recommended=-32003)
            case(cases, name, 'trace_call', [call, ['trace'], hex(block)], probes=[outcome])
            case(cases, name+'-eth-call', 'eth_call', [call, hex(block)],
                 probes=[dict(outcome, control='eth_call parity control for '+name+'.')])
    # Priced dynamic fees around London: a creation returns the GASPRICE it ran at. Before London the fields are
    # rejected, never ignored (GASPRICE 0) or applied; at London they run at min(tip + base fee, cap).
    gas_price = asm('GASPRICE', 0, 'MSTORE', 32, 0, 'RETURN')
    priced = {'maxFeePerGas': hex(2*10**9), 'maxPriorityFeePerGas': hex(10**9)}
    for name, block in [('fork-dynamic-fees-priced-before', activation['london']-1), ('fork-dynamic-fees-priced-at', activation['london'])]:
        call = dict({'from': sender, 'gas': '0x186a0', 'data': '0x'+gas_price}, **priced)
        if block < activation['london']:
            outcome = probe('H14', 'error', f'Dynamic fee fields at block {block}, before London (block {activation["london"]}), name a feature not active '
                            'at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted.',
                            recommended=-32003)
        else:
            base_fee = int(headers[hex(block)]['baseFeePerGas'], 16)
            effective = min(int(priced['maxPriorityFeePerGas'], 16) + base_fee, int(priced['maxFeePerGas'], 16))
            outcome = probe('H14', 'outputs', f'At London (block {block}) the dynamic fees run at GASPRICE {effective}, min(tip + base fee, cap).',
                            expected=[words(effective)])
        case(cases, name, 'trace_call', [call, ['trace'], hex(block)], probes=[outcome])
        case(cases, name+'-eth-call', 'eth_call', [call, hex(block)], probes=[dict(outcome, control='eth_call parity control for '+name+'.')])
    # A blob transaction carries at least one versioned hash, so a blob fee cap without blob hashes, or an empty
    # blobVersionedHashes list, describes no transaction at any fork: each is rejected before and at Cancun (H14,
    # decided 2026-10-12), never run with the field ignored. The combination is invalid regardless of state, so
    # before Cancun it takes precedence over the inactive feature and the rejection reports it.
    variants = {'fee-only': ({'maxFeePerBlobGas': '0x1'}, 'A maxFeePerBlobGas without blobVersionedHashes'),
                'empty': ({'blobVersionedHashes': []}, 'An empty blobVersionedHashes list')}
    for variant, (fields, subject) in variants.items():
        for name, block in [(f'fork-blob-{variant}-before', activation['cancun']-1), (f'fork-blob-{variant}-at', activation['cancun'])]:
            call = dict({'from': sender, 'to': target, 'gas': '0x186a0', 'data': '0x'}, **fields, **dynamic)
            before = block < activation['cancun']
            where = f'at block {block}, {"before" if before else "at"} Cancun (block {activation["cancun"]})'
            precedence = ' The defect is invalid regardless of state, so it takes precedence over the inactive blob feature.' if before else ''
            outcome = probe('H14', 'error', f'{subject} {where} describes no transaction, so the call is rejected for that defect '
                            f'(-32602 recommended), never run with the field ignored.{precedence}', recommended=-32602, names='blob_hashes')
            case(cases, name, 'trace_call', [call, ['trace'], hex(block)], probes=[outcome])
            case(cases, name+'-eth-call', 'eth_call', [call, hex(block)], probes=[dict(outcome, control='eth_call parity control for '+name+'.')])
    return {'description': 'Reward matching and pagination, reversed range, genesis, the callMany beacon-root twin, the call depth limit at a Homestead block and fork activation of call-object features on the frozen PoW-to-PoS forks chain.', 'cases': cases}


def next_base_fee(header):
    """The EIP-1559 base fee of the block after `header` (elasticity 2, denominator 8)."""
    base, used, target = (int(header[k], 16) for k in ['baseFeePerGas', 'gasUsed', 'gasLimit'])
    target //= 2
    if used == target:
        return base
    delta = base*abs(used-target)//target//8
    return base + max(delta, 1) if used > target else base - delta


def sign_legacy(key, chain_id, nonce, gas_price, gas, to, value, data):
    """An EIP-155 legacy transaction, signed deterministically (RFC 6979)."""
    fields = [nonce, gas_price, gas, bytes.fromhex(to[2:]) if to else b'', value, bytes.fromhex(data[2:])]
    signature = key.sign_msg_hash(keccak(rlp.encode(fields+[chain_id, 0, 0])))
    return '0x'+rlp.encode(fields+[signature.v+35+2*chain_id, signature.r, signature.s]).hex()


def state_probe(requirement, witness, states, expected, environments=(), topic='H12', **fields):
    """Which state (and block environment) a transaction or call ran against, read from `witness`
    (output words or a stateDiff account field) and matched against candidates derived from the chain."""
    return probe(topic, 'state', requirement, witness=witness, states=[list(s) for s in states],
                 environments=[list(e) for e in environments], expected=expected, **fields)


# Hive's public hivechain key for 0x84E75c28… (cmd/hivechain/accounts.go at the pinned Hive revision): funded in
# genesis and never a sender or recipient on chain a or branch B, so its nonce is 0 at every block.
WITNESS_KEY = keys.PrivateKey(bytes.fromhex('f6a8f1603b8368f3ca373292b7310c53bec7b508aecacd442554ebc1c5d0c856'))
WITNESS = '0x4a0f1452281bcec5bd90c3dce6162a5995bfe9df'  # A prefunded hivechain account with one-wei receipts.
WITNESS_WORDS = {'NUMBER': {'word': 0}, 'BALANCE': {'word': 1}, 'BASEFEE': {'word': 2}}
WITNESS_PRICE = 0x77359400
# Creation initcode returning NUMBER, BALANCE(witness) and BASEFEE as its deployed code.
WITNESS_CODE = asm('NUMBER', 0, 'MSTORE', int(WITNESS, 16), 'BALANCE', 32, 'MSTORE', 'BASEFEE', 64, 'MSTORE', 96, 0, 'RETURN')


def witness_call():
    """The witness creation as an unsigned call object."""
    return {'from': WITNESS_KEY.public_key.to_checksum_address().lower(), 'gas': '0x30d40', 'gasPrice': hex(WITNESS_PRICE), 'data': '0x'+WITNESS_CODE}


def simulations(call):
    """(case prefix, method, params for a block selector, probe fields) for the call in trace_call and as the one trace_callMany item."""
    return [('call', 'trace_call', lambda block: [call, ['trace'], block], {}),
            ('many', 'trace_callMany', lambda block: [[[call, ['trace']]], block], {'index': 0})]


# The extension probes record behavior; H12 keeps the explicit selector outside the baseline.
EXTENSION = 'Explicit third block selector (extension outside the two-argument baseline).'


def selector():
    """raw-selector (chain a): one signed creation from an account that never transacts on the chain,
    so it is valid at every block, returns NUMBER, BALANCE(witness) and BASEFEE. The witness account
    receives one-wei transfers in some blocks, so its balance names the state the transaction ran against."""
    chain = ROOT/'fixtures/chains/a'
    genesis = read(chain/'genesis.json')
    chain_id = genesis['config']['chainId']
    alloc = {'0x'+a.lower(): v for a, v in genesis['alloc'].items()}
    blocks = load_chain(chain/'chain.rlp')
    headers = {h['number']: h for h in read(chain/'headers.json')}
    head = read(chain/'headblock.json')
    headstate = {a.lower(): v for a, v in read(chain/'headstate.json')['accounts'].items()}
    top = int(head['number'], 16)
    key, witness = WITNESS_KEY, WITNESS
    sender = key.public_key.to_checksum_address().lower()
    transactions = [t for b in blocks.values() for t in b['transactions']]
    assert not any(sender in [t['sender'].lower(), str(t['to']).lower()] for t in transactions)
    assert 'code' not in alloc[witness] and not any(t['sender'].lower() == witness for t in transactions)
    # No withdrawal or internal transfer reaches the witness: its genesis balance plus the values sent to it
    # equals its head balance.
    received = {n: sum(t['value'] for b in blocks.values() if b['number'] <= n for t in b['transactions']
                       if str(t['to']).lower() == witness) for n in range(top+1)}
    balance = lambda n: int(alloc[witness]['balance'], 16) + received[n]
    assert balance(top) == int(headstate[witness]['balance'])
    # A block whose own transactions change the witness balance, with a later change before the head, so
    # the selected block's post-state, its parent's post-state (the selected block's pre-state) and latest differ.
    selected = next(n for n in range(top//2, top) if received[n] != received[n-1] and received[top] != received[n])
    number = hex(selected)
    gas_price = WITNESS_PRICE
    assert all(gas_price >= b['base_fee'] for b in blocks.values())
    raw = sign_legacy(key, chain_id, 0, gas_price, 0x30d40, None, 0, '0x'+WITNESS_CODE)

    def at(n):
        return {'NUMBER': hex(n), 'BASEFEE': headers[hex(n)]['baseFeePerGas']}
    states = [(f'the block {number} post-state', {'BALANCE': hex(balance(selected))}),
              (f'the block {hex(selected-1)} post-state (the block {number} pre-state)', {'BALANCE': hex(balance(selected-1))}),
              (f'the latest (block {head["number"]}) post-state', {'BALANCE': hex(balance(top))})]
    environments = [(f'the block {number} environment', at(selected)),
                    (f'the block {hex(selected+1)} environment', at(selected+1)),
                    (f'the head (block {head["number"]}) environment', at(top)),
                    (f'the pending block {hex(top+1)} environment', {'NUMBER': hex(top+1), 'BASEFEE': hex(next_base_fee(head))})]
    words = WITNESS_WORDS
    latest = {'state': states[2][0], 'environment': environments[2][0]}
    cases = []
    for label, address, field, block, value in [
            ('witness-balance-parent', witness, 'balance', hex(selected-1), hex(balance(selected-1))),
            ('witness-balance-selected', witness, 'balance', number, hex(balance(selected))),
            ('witness-balance-latest', witness, 'balance', 'latest', hex(balance(top))),
            ('sender-nonce-selected', sender, 'nonce', number, '0x0'),
            ('sender-nonce-latest', sender, 'nonce', 'latest', '0x0'),
            ('sender-balance-latest', sender, 'balance', 'latest', alloc[sender]['balance'])]:
        method = {'nonce': 'eth_getTransactionCount', 'balance': 'eth_getBalance'}[field]
        case(cases, '_control/'+label, method, [address, block], expected_control=value)
    case(cases, '_control/selected-block', 'eth_getBlockByNumber', [number, False],
         expected_control_fields={'hash': headers[number]['hash'], 'baseFeePerGas': headers[number]['baseFeePerGas']})
    baseline = ('The two-argument request runs against latest: the head block post-state and environment, '
                'as trace_call at latest (H31).')
    case(cases, 'raw-state-default', 'trace_rawTransaction', [raw, ['trace']],
         probes=[state_probe(baseline, words, states, latest, environments)])
    selected_state = {'state': states[0][0], 'environment': environments[0][0]}
    pending = {'state': states[2][0], 'environment': environments[3][0]}
    for name, block, expected, selector in [
            ('latest', 'latest', latest, 'latest'), ('number', number, selected_state, f'block {number} by number'),
            ('hash', headers[number]['hash'], selected_state, f'block {number} by hash'),
            ('hash-object', {'blockHash': headers[number]['hash']}, selected_state, f'block {number} as an EIP-1898 object'),
            ('pending', 'pending', pending, 'pending')]:
        case(cases, f'raw-state-{name}', 'trace_rawTransaction', [raw, ['trace'], block],
             probes=[state_probe('Record which state and block environment an explicit third selector uses.', words,
                                 states, expected, environments, default=latest, selector=selector,
                                 observe=EXTENSION, extension=True)])
    # The same creation, unsigned, through every block selector form the simulation methods' schema admits.
    digest = headers[number]['hash']
    unknown = '0x'+keccak(b'trace-interop unknown simulation block').hex()
    assert unknown not in {h['hash'] for h in headers.values()}
    honored = ('trace_call and trace_callMany accept a block number or a block hash, as a string or an EIP-1898 object: '
               'the call runs on the selected block’s post-state, in its environment.')
    for prefix, method, params, fields in simulations(witness_call()):
        for name, block, selector in [
                ('number', number, f'block {number} by number'), ('number-object', {'blockNumber': number}, f'block {number} as an EIP-1898 number object'),
                ('hash', digest, f'block {number} by hash'), ('hash-object', {'blockHash': digest}, f'block {number} as an EIP-1898 hash object'),
                ('hash-canonical', {'blockHash': digest, 'requireCanonical': True}, f'block {number} by hash with requireCanonical true'),
                ('hash-any', {'blockHash': digest, 'requireCanonical': False}, f'block {number} by hash with requireCanonical false')]:
            case(cases, f'{prefix}-state-{name}', method, params(block),
                 probes=[state_probe(honored, words, states, selected_state, environments, topic='H32', selector=selector, **fields)])
        for name, block in [('unknown-hash', unknown), ('unknown-hash-object', {'blockHash': unknown})]:
            case(cases, f'{prefix}-state-{name}', method, params(block),
                 probes=[probe('H06', 'error', 'An unknown block hash is an error (-32001), never an execution on another block.', required=-32001)])
    return {'description': f'H12: one signed creation, valid at every block, returns NUMBER, BALANCE({witness}) and '
                           f'BASEFEE, sent with two arguments and with latest, block {number} by number, hash and '
                           'EIP-1898 object, and pending. H32 and H06: the same creation as an unsigned trace_call and '
                           'trace_callMany item, selecting that block by number, hash and EIP-1898 object, and an unknown hash.',
            'cases': cases}


def annotate_initial():
    """H12 state witnesses for the initial corpus's signed transactions: the sender nonce a stateDiff
    starts from names the state the transaction ran against."""
    chain = ROOT/'fixtures/chains/initial'
    blocks = load_chain(chain/'chain.rlp')
    alloc = {'0x'+a.lower(): v for a, v in read(chain/'genesis.json')['alloc'].items()}
    top = int(read(chain/'headblock.json')['number'], 16)
    corpus = read(ROOT/'fixtures/corpora/initial.json')
    by_name = {c['name']: c for c in corpus['cases']}

    def nonce(sender, n):
        return int(alloc[sender].get('nonce', '0x0'), 16) + sum(
            t['sender'].lower() == sender for b in blocks.values() if b['number'] <= n for t in b['transactions'])

    def states(sender, numbers):
        return [((f'the latest (block {hex(n)}) post-state' if n == top else f'the block {hex(n)} post-state')
                 + f', sender nonce {nonce(sender, n)}', {'NONCE': hex(nonce(sender, n))}) for n in numbers]
    for name, selected in [('raw-valid', 0), ('raw-valid-current-nonce', None)]:
        request = by_name[name]['request']
        params = request['params']
        assert request['method'] == 'trace_rawTransaction' and 'stateDiff' in params[1]
        tx = decode_transaction(bytes.fromhex(params[0][2:]))
        sender = tx['sender'].lower()
        witness = {'NONCE': {'account': sender, 'field': 'nonce'}}
        if selected is None:
            candidates = states(sender, [top, top-1])
            assert len(params) == 2 and tx['nonce'] == nonce(sender, top) != nonce(sender, top-1)
            by_name[name]['probes'] = [state_probe('The two-argument request runs against the latest post-state.',
                                                   witness, candidates, {'state': candidates[0][0]})]
        else:
            candidates = states(sender, [int(params[2], 16), top])
            assert int(params[2], 16) == selected and tx['nonce'] == nonce(sender, selected) != nonce(sender, top)
            by_name[name]['probes'] = [state_probe('Record which state an explicit third selector uses.', witness, candidates,
                                                   {'state': candidates[0][0]}, default={'state': candidates[1][0]},
                                                   selector=f'block {params[2]} by number', observe=EXTENSION, extension=True)]
    return corpus


def hash_probe(requirement, block, **fields):
    """H33: which block a trace_filter blockHash selects. `block` is the {number, hash} the hash names
    (None for an unknown hash); the result must equal `reference`'s records at that block, equal
    `expected`, or, with `reject`, be an error."""
    return probe('H33', 'block-hash', requirement, block=block, **fields)


def replace_cases(corpus, cases):
    """The hand-written corpus with `cases` appended, replacing earlier generated cases of the same names."""
    names = {c['name'] for c in cases}
    return dict(corpus, cases=[c for c in corpus['cases'] if c['name'] not in names]+cases)


def annotate_blockhash():
    """H33 blockHash selection on chain a (h30) and across the reorg scenarios. Each hash case is
    compared with the numeric filter of the same block from the same build, so equality shows that
    the hash selected that block; the frozen chains name every hash and address."""
    chain = ROOT/'fixtures/chains/a'
    blocks = load_chain(chain/'chain.rlp')
    alternate = load_chain(ROOT/'fixtures/chains/b/chain.rlp')
    block = blocks['0x2']
    selected = {'number': '0x2', 'hash': block['hash']}
    genesis = {'number': '0x0', 'hash': blocks['0x1']['parent_hash']}
    head = read(chain/'headblock.json')
    senders = sorted({t['sender'].lower() for t in block['transactions']})
    recipients = sorted({t['to'].lower() for t in block['transactions'] if t['to']})
    coinbase = block['miner']
    # Every block after genesis on chain a is proof of stake, so none has a reward record; the coinbase, one of
    # block 2's recipients, matches a call and any synthetic reward a build emits (H05), as the numeric filter does.
    assert block['difficulty'] == 0 and all(b['difficulty'] == 0 for b in blocks.values())
    assert coinbase in recipients and all(t['sender'].lower() != coinbase for b in blocks.values() for t in b['transactions'])
    # The senders and recipients also transact in other blocks, so a build that scans a wider range than the
    # hashed block (Erigon 3.7.0 scans from genesis to latest when both bounds are omitted) returns more than the twin.
    elsewhere = [t for b in blocks.values() if b['number'] != 2 for t in b['transactions']]
    assert {t['sender'].lower() for t in elsewhere} >= set(senders) and {str(t['to']).lower() for t in elsewhere} & set(recipients)
    known = {b['hash'] for b in [*blocks.values(), *alternate.values()]} | {genesis['hash']}
    unknown = '0x'+keccak(b'trace-interop H33 unknown block').hex()
    assert unknown not in known and int(head['number'], 16) > 2
    cases = []
    discriminating = 'A blockHash selects exactly that block: the result equals the numeric single-block filter, each record localized with the requested hash, never another block’s records.'
    for suffix, extra, requirement, nonempty in [
            ('', {'count': 3}, discriminating, True),
            ('-address-from', {'fromAddress': senders},
             'Address matching applies to the hash-selected block as to the numeric single-block filter.', True),
            ('-address-to', {'toAddress': recipients},
             'Recipient matching, including a reward matched by its author, applies to the hash-selected block as to the numeric single-block filter.', True),
            ('-union', {'fromAddress': senders, 'toAddress': [coinbase], 'mode': 'union'},
             'mode union applies to the hash-selected block as to the numeric single-block filter.', True),
            ('-page', {'after': 1, 'count': 1},
             'after and count page the hash-selected block’s records as they page the numeric single-block filter.', True),
            ('-page-past-end', {'after': 1000, 'count': 1},
             'A page past the end of the hash-selected block is [], as for the numeric single-block filter; alone it cannot show which block was selected.', False),
            ('-empty', {'fromAddress': [coinbase]},
             'A known block without matching records returns [], not an error, as the numeric single-block filter does; alone it cannot show which block was selected.', False)]:
        twin = 'filter-block-2'+suffix
        case(cases, twin, 'trace_filter', [{'fromBlock': '0x2', 'toBlock': '0x2', **extra}])
        case(cases, 'filter-blockhash'+suffix, 'trace_filter', [{'blockHash': selected['hash'], **extra}],
             probes=[hash_probe(requirement, selected, reference=twin, nonempty=nonempty)])
    case(cases, 'filter-blockhash-genesis', 'trace_filter', [{'blockHash': genesis['hash']}],
         probes=[hash_probe('The genesis hash selects the genesis block, which has no trace records: [].', genesis, expected=[])])
    case(cases, 'filter-blockhash-and-range', 'trace_filter', [{'blockHash': selected['hash'], 'fromBlock': '0x2', 'count': 3}],
         probes=[hash_probe('A non-null blockHash with a non-null fromBlock or toBlock is rejected (-32602 recommended), never answered by either selector.',
                            selected, reject=True, recommended=-32602)])
    case(cases, 'filter-blockhash-null-bounds', 'trace_filter', [{'blockHash': selected['hash'], 'fromBlock': None, 'toBlock': None, 'count': 3}],
         probes=[hash_probe('Null fromBlock and toBlock are omitted, so a blockHash with null bounds selects that block.',
                            selected, reference='filter-block-2', nonempty=True)])
    case(cases, 'filter-blockhash-null', 'trace_filter', [{'blockHash': None, 'fromBlock': '0x2', 'toBlock': '0x2', 'count': 3}],
         probes=[hash_probe('A null blockHash is omitted, so the numeric range applies.', selected, reference='filter-block-2', nonempty=True)])
    for suffix, extra, requirement in [
            ('', {}, 'An unknown hash is an error (-32001), never [] or another block’s records.'),
            ('-count-zero', {'count': 0}, 'An unknown hash is an error even with count 0: the selector is validated before any count 0 shortcut, so [] does not pass.')]:
        case(cases, 'filter-blockhash-unknown'+suffix, 'trace_filter', [{'blockHash': unknown, **extra}],
             probes=[hash_probe(requirement, None, reject=True, required=-32001)])
    for suffix, value, requirement in [
            ('short', selected['hash'][:10], 'A blockHash that is not a 32-byte hash is rejected (-32602 recommended).'),
            ('object', {'blockHash': selected['hash']}, 'blockHash takes a bare 32-byte hash, not an EIP-1898 object: it is rejected (-32602 recommended).')]:
        case(cases, 'filter-blockhash-malformed-'+suffix, 'trace_filter', [{'blockHash': value}],
             probes=[hash_probe(requirement, selected, reject=True, recommended=-32602)])
    corpora = {'h30': replace_cases(read(ROOT/'fixtures/corpora/h30.json'), cases)}
    for name in ['reorg', 'reorg-safe']:
        corpus = read(ROOT/'fixtures/corpora'/(name+'.json'))
        # Branch B replaces A's tail at the same heights with empty blocks; a tail block with records on A
        # has none on B, so a replacement's [] is what a hash selection must never return for A.
        tail = next(c['request']['params'][0] for c in corpus['cases'] if c['name'] == 'before/block-tail')
        heads = {branch: {h['number']: h['hash'] for h in corpus['heads_'+branch]} for branch in 'ab'}
        a, b = ({'number': tail, 'hash': heads[branch][tail]} for branch in 'ab')
        assert a['hash'] == blocks[tail]['hash'] and b['hash'] == alternate[tail]['hash'] != a['hash']
        assert blocks[tail]['transactions'] and not alternate[tail]['transactions']
        assert {p['params'][0]['blockHash'] for p in corpus['plan']['payloads']} >= {b['hash']}
        cases = []
        for phase, branch, expectation, requirement in [
                ('before', a, 'reference', f'Before the switch, branch A’s block {tail} is canonical: its hash selects A’s records, as the numeric range does.'),
                ('after', a, 'reject', f'After the switch to branch B, A’s block {tail} is noncanonical: its hash is an error (-32001), never B’s [] or records.'),
                ('restored', a, 'reference', f'Once branch A is restored, the hash of its block {tail} selects A’s records again.'),
                ('before', b, 'reject', f'Before B’s payloads arrive, B’s block {tail} is unknown: an error (-32001).'),
                ('after', b, 'reference', f'After the switch, B’s block {tail} is canonical: its hash selects that block, which has no records, as the numeric range shows.'),
                ('restored', b, 'reject', f'Once branch A is restored, B’s block {tail} is noncanonical: an error (-32001), never A’s records.')]:
            fields = ({'reject': True, 'required': -32001} if expectation == 'reject'
                      else {'reference': phase+'/filter-tail', 'nonempty': branch is a})
            case(cases, f'{phase}/filter-hash-{"a" if branch is a else "b"}', 'trace_filter', [{'blockHash': branch['hash']}],
                 probes=[hash_probe(requirement, branch, **fields)])
        corpora[name] = replace_cases(corpus, cases + reorg_selectors(corpus, blocks, alternate, tail))
    return corpora


def reorg_selectors(corpus, blocks, alternate, tail):
    """Across the reorg phases: the witness creation on each branch's block `tail` by hash, as a string, an
    EIP-1898 object and with requireCanonical (H32, H06), and lookups of a transaction that only branch A
    includes (H06). Branch B's tail is empty, so the witness balance and the base fee name the branch."""
    chain = ROOT/'fixtures/chains/a'
    alloc = {'0x'+a.lower(): v for a, v in read(chain/'genesis.json')['alloc'].items()}
    sender, top = witness_call()['from'], max(b['number'] for b in blocks.values())
    branches = {'a': blocks, 'b': alternate}
    n = int(tail, 16)

    def balance(branch, number):
        return int(alloc[WITNESS]['balance'], 16) + sum(t['value'] for b in branches[branch].values() if b['number'] <= number
                                                        for t in b['transactions'] if str(t['to']).lower() == WITNESS)
    for branch, folder in [('a', 'a'), ('b', 'b')]:
        state = {a.lower(): v for a, v in read(ROOT/'fixtures/chains'/folder/'headstate.json')['accounts'].items()}
        transactions = [t for b in branches[branch].values() for t in b['transactions']]
        # No withdrawal or internal transfer reaches the witness on either branch, and the sender never transacts.
        assert balance(branch, top) == int(state[WITNESS]['balance'])
        assert not any(sender in [t['sender'].lower(), str(t['to']).lower()] for t in transactions)
        assert all(WITNESS_PRICE >= b['base_fee'] for b in branches[branch].values())
    states = {branch: (f'a branch {branch.upper()} state (witness balance …{balance(branch, n) % 1000})', {'BALANCE': hex(balance(branch, n))})
              for branch in 'ab'}
    # The balance does not change between the tail block and the head on either branch; the environment names the block.
    assert balance('a', n) != balance('b', n) and all(balance(branch, n) == balance(branch, top) for branch in 'ab')
    environments = {(branch, number): (f'branch {branch.upper()}’s {"head" if number == top else "block"} {hex(number)} environment',
                                       {'NUMBER': hex(number), 'BASEFEE': hex(branches[branch][hex(number)]['base_fee'])})
                    for branch in 'ab' for number in (n, top)}
    assert len({tuple(sorted(e[1].items())) for e in environments.values()}) == 4
    digest = {branch: branches[branch][tail]['hash'] for branch in 'ab'}
    lookup = corpus['tail_transaction']
    included = blocks[lookup['block']]
    assert included['transactions'][lookup['indexInBlock']]['hash'] == lookup['txhash'] and included['hash'] != alternate[lookup['block']]['hash']
    assert not any(t['hash'] == lookup['txhash'] for b in alternate.values() for t in b['transactions'])

    def runs(requirement, branch, **fields):
        return state_probe(requirement, WITNESS_WORDS, list(states.values()), {'state': states[branch][0], 'environment': environments[branch, n][0]},
                           list(environments.values()), topic='H32', **fields)
    cases = []
    for phase, canonical in [('before', 'a'), ('after', 'b'), ('restored', 'a')]:
        other = 'b' if canonical == 'a' else 'a'
        case(cases, f'{phase}/witness-balance', 'eth_getBalance', [WITNESS, 'latest'], expected_control=hex(balance(canonical, top)))
        for prefix, method, params, fields in simulations(witness_call()):
            name = lambda branch, suffix='': f'{phase}/{prefix}-hash-{branch}{suffix}'
            case(cases, name(canonical), method, params(digest[canonical]),
                 probes=[runs(f'The hash of branch {canonical.upper()}’s canonical block {tail} selects it: the call runs on that block.', canonical, **fields)])
            case(cases, name(canonical, '-canonical'), method, params({'blockHash': digest[canonical], 'requireCanonical': True}),
                 probes=[runs(f'requireCanonical true accepts a canonical hash: the call runs on branch {canonical.upper()}’s block {tail}.', canonical, **fields)])
            if phase == 'before':
                case(cases, name(other), method, params(digest[other]),
                     probes=[probe('H06', 'error', f'Before branch B’s payloads arrive its block {tail} is unknown: an error (-32001).', required=-32001)])
                continue
            for suffix, block in [('', digest[other]), ('-object', {'blockHash': digest[other]})]:
                case(cases, name(other, suffix), method, params(block),
                     probes=[runs(f'A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch {other.upper()}’s block {tail}, '
                                  'or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch.',
                                  other, or_unavailable=4444, or_dropped=f'{phase}/block-{other}-held', **fields)])
            case(cases, name(other, '-canonical'), method, params({'blockHash': digest[other], 'requireCanonical': True}),
                 probes=[probe('H06', 'error', f'requireCanonical true rejects branch {other.upper()}’s noncanonical block {tail}. '
                               'Accept -32001, or -32000 if eth_getBlockByHash still returns that block.',
                               required=-32001, noncanonical_if_held=f'{phase}/block-{other}-held')])
        if phase != 'before':
            # Read after the simulations: a client that has dropped the abandoned block by now may have reported it unknown above.
            case(cases, f'{phase}/block-{other}-held', 'eth_getBlockByHash', [digest[other], False])
        for label, method, params in [('transaction', 'trace_transaction', [lookup['txhash']]), ('get', 'trace_get', [lookup['txhash'], []]),
                                      ('replay', 'trace_replayTransaction', [lookup['txhash'], ['trace']])]:
            if canonical == 'a':
                fields = ({'kind': 'found'} if phase == 'before' else {'kind': 'same-result', 'reference': f'before/{label}-tail'})
                requirement = (f'The transaction is in branch A’s canonical block {lookup["block"]}: the lookup returns its traces'
                               + ('.' if phase == 'before' else ', the same as before the reorg.'))
            else:
                fields = {'kind': 'result', 'expected': None}
                requirement = (f'After the switch the transaction’s block {lookup["block"]} is replaced and branch B does not include it: '
                               'the lookup returns null, never branch A’s traces or an error.')
            case(cases, f'{phase}/{label}-tail', method, params, probes=[probe('H06', fields.pop('kind'), requirement, **fields)])
    return cases


def signed_quantity(value):
    return ('-' if value < 0 else '') + hex(abs(value))


def gas_frames(frame, address=()):
    record = {'type': frame.kind, 'traceAddress': list(address), 'subtraces': len(frame.children),
              'action': {'gas': hex(frame.entry), 'stateGasReservoir': hex(frame.baseline)},
              'result': {'gasUsed': hex(frame.used), 'stateGasUsed': signed_quantity(frame.state)}}
    if frame.error:
        record['error'] = frame.error
    return [record] + [f for i, child in enumerate(frame.children) for f in gas_frames(child, (*address, i))]


def gas_steps(frame, *, include_code=False):
    steps = []
    for op in frame.ops:
        step = dict(pc=op['pc'], op=op['op'], cost=op['cost'], stateGasCost=op['state'],
                    used=op['used'], stateUsed=op['reservoir'])
        if 'child' in op:
            step['sub'] = gas_steps(op['child'], include_code=include_code)
            if include_code:
                step['subCode'] = op['child'].code
        steps.append(step)
    return steps


def amsterdam():
    """Two-dimensional gas from Amsterdam (EIP-8037) on the draft's own fixture chain, whose last blocks run
    the fork. Each program is a creation, so it needs no deployed contract: its expected frames and vmTrace
    steps come from trace_interop.state_gas, and the same request on the last block before the fork must
    carry none of the state gas members."""
    from trace_interop import state_gas
    chain = ROOT/'fixtures/chains/spec'
    blocks = load_chain(chain/'chain.rlp')
    fork = read(chain/'genesis.json')['config']['amsterdamTime']
    head = max(blocks.values(), key=lambda b: b['number'])
    before = max((b for b in blocks.values() if b['timestamp'] < fork), key=lambda b: b['number'])
    assert before['number'] + 1 < head['number'] and blocks[hex(before['number']+1)]['timestamp'] >= fork
    frames, steps = gas_frames, gas_steps
    budget, above = 1_000_000, 30_000_000
    assert budget < state_gas.TX_MAX_GAS_LIMIT < above <= head['gas_limit']

    def creates(child):
        """Initcode that creates a child from `child` initcode and stops."""
        size = len(child)//2
        return asm(int(child, 16), 0, 'MSTORE', size, 32-size, 0, 'CREATE', 'STOP')
    stores = asm(1, 0, 'SSTORE')
    programs = {
        'sstore-new': (stores + asm('STOP'), 'a new storage slot'),
        'sstore-clear': (stores + asm(0, 0, 'SSTORE', 'STOP'), 'a slot set and cleared again, whose state charge is refilled'),
        'create-revert': (creates(stores + asm(0, 0, 'REVERT')), 'a child creation that writes a slot and reverts'),
        'create-deposit': (creates(asm(32, 0, 'RETURN')), 'a child creation that deposits 32 bytes of code'),
    }

    def silent(listed):
        """The steps with no state gas, in every frame."""
        return [dict(s, stateGasCost=0, stateUsed=0, **({'sub': silent(s['sub'])} if 'sub' in s else {})) for s in listed]

    def shape(frame, address=()):
        """The frames without any state gas member, as before the fork."""
        record = {'type': 'create', 'traceAddress': list(address), 'subtraces': len(frame.children),
                  'action': {'missing': ['stateGasReservoir']}, 'result': {'missing': ['stateGasUsed']}}
        return [record] + [f for i, child in enumerate(frame.children) for f in shape(child, (*address, i))]
    cases = []
    for label, (code, what) in programs.items():
        for prefix, method, params, fields in simulations({'gas': hex(budget), 'data': '0x'+code}):
            ran = state_gas.creation(budget, code, False)
            assert ran.baseline == 0 and not ran.error
            types = lambda block: [p if p != ['trace'] else ['trace', 'vmTrace'] for p in params(block)]
            if method == 'trace_callMany':
                types = lambda block: [[[params(block)[0][0][0], ['trace', 'vmTrace']]], block]
            case(cases, f'fork/{prefix}-{label}', method, types(hex(head['number'])), state_gas=True, probes=[
                probe('H10', 'frames', f'From Amsterdam every frame of {what} reports the execution gas and the state reservoir at entry, '
                      'and the execution gas and the signed state gas it used; a reverted frame used no state gas.', expected=frames(ran), **fields),
                probe('H20', 'steps', 'Each step reports its execution cost, its signed state gas cost, and the execution balance and state '
                      'reservoir after it; a state charge with an empty reservoir comes out of the execution balance.', expected=steps(ran), **fields),
                probe('H21', 'omits-zero', 'A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise.',
                      expected=steps(ran), **fields)])
            case(cases, f'before/{prefix}-{label}', method, types(hex(before['number'])), probes=[
                probe('H10', 'frames', 'Before Amsterdam no frame carries stateGasReservoir or stateGasUsed.', expected=shape(ran), **fields),
                probe('H21', 'omits-zero', 'Before Amsterdam no step carries stateGasCost or ex.stateUsed.',
                      expected=silent(steps(ran)), **fields)])
    # Above the transaction gas limit a signed transaction keeps the excess as its state reservoir; an unsigned call may lift the limit.
    code = programs['create-deposit'][0]
    for prefix, method, params, fields in simulations({'gas': hex(above), 'data': '0x'+code}):
        request = [[[params('x')[0][0][0], ['trace', 'vmTrace']]], hex(head['number'])] if method == 'trace_callMany' else [params('x')[0], ['trace', 'vmTrace'], hex(head['number'])]
        variants = [('Lifted the execution gas limit, as eth_call may: no reservoir.', state_gas.creation(above, code, False)),
                    ('Kept the execution gas limit: the excess gas is the state reservoir, and state charges draw it first.', state_gas.creation(above, code, True))]
        assert variants[0][1].baseline == 0 < variants[1][1].baseline
        alternatives = lambda build: [{'label': text, 'expected': build(ran)} for text, ran in variants]
        case(cases, f'fork/{prefix}-reservoir', method, request, state_gas=True, probes=[
            probe('H10', 'frames', 'With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty '
                  'reservoir or the capped budget with the excess as the reservoir, passed to the child in full.', alternatives=alternatives(frames), **fields),
            probe('H20', 'steps', 'A state charge draws the reservoir before the execution balance, and each step reports the reservoir left.',
                  alternatives=alternatives(steps), **fields),
            probe('H21', 'omits-zero', 'A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise.',
                  alternatives=alternatives(steps), **fields)])
    # A creation whose endowment its creator cannot pay fails the precheck: a frame before Amsterdam, none from it.
    code = asm(0, 0, 1, 'CREATE', 'STOP')
    for prefix, method, params, fields in simulations({'gas': hex(budget), 'data': '0x'+code}):
        root = {'type': 'create', 'traceAddress': []}
        case(cases, f'fork/{prefix}-create-precheck', method, params(hex(head['number'])), state_gas=True, probes=[
            probe('H29', 'frames', 'The failed precheck creates no child and does not fail its parent after activation.',
                  expected=[dict(root, subtraces=0, error=None)], **fields),
            probe('H09', 'frames', 'From Amsterdam a CREATE that fails its balance precheck opens no frame: the trace is the root alone.',
                  expected=[dict(root, subtraces=0)], **fields)])
        case(cases, f'before/{prefix}-create-precheck', method, params(hex(before['number'])), probes=[
            probe('H29', 'frames', 'Before activation the failed attempt occupies the first child position.',
                  expected=[dict(root, subtraces=1, error=None), dict(type='create', traceAddress=[0], subtraces=0)], **fields),
            probe('H09', 'frames', 'Before Amsterdam a CREATE that fails its balance precheck emits a create frame with an error, no result and no children.',
                  expected=[dict(root, subtraces=1), {'type': 'create', 'traceAddress': [0], 'subtraces': 0, 'error': '*', 'result': None}], **fields)])
    # A mined call on each side of the fork: a signed transaction below the gas limit enters with an empty reservoir.
    alloc = {'0x'+a.lower(): v for a, v in read(chain/'genesis.json')['alloc'].items()}
    for phase, block, extra in [('fork', blocks[hex(before['number']+2)], {'state_gas': True}), ('before', before, {})]:
        # A legacy call to a contract of the genesis allocation: no access list, no delegation and no account to create.
        tx = next(t for t in block['transactions'] if t['type'] == 0 and len(t['data']) > 2 and t['sender'] != t['to']
                  and len(alloc.get(t['to'], {}).get('code', '0x')) > 2 and not alloc[t['to']]['code'].startswith('0xef0100'))
        entry = tx['gas'] - state_gas.intrinsic(tx['data'], False, tx['value'])
        expected = ({'action': {'gas': hex(entry), 'stateGasReservoir': '0x0'}} if phase == 'fork'
                    else {'action': {'gas': hex(tx['gas'] - 21000 - sum(4 if b == 0 else 16 for b in bytes.fromhex(tx['data'][2:]))), 'missing': ['stateGasReservoir']},
                          'result': {'missing': ['stateGasUsed']}})
        case(cases, f'{phase}/transaction-call', 'trace_transaction', [tx['hash']], **extra, probes=[
            probe('H10', 'frame', 'A mined call’s root frame enters with the transaction gas less the intrinsic gas'
                  + (' of EIP-2780 and an empty state reservoir.' if phase == 'fork' else ' and carries no state gas member before Amsterdam.'),
                  select={'traceAddress': []}, expected=expected)])
    return {'description': 'Amsterdam two-dimensional gas (EIP-8037) on the draft’s fixture chain: the reservoir at entry, state charges that spill into '
            'execution gas, refills, reverted and depositing child creations, the creation precheck without a frame, and the absence of every state gas '
            'member before the fork.', 'cases': cases}


if __name__ == '__main__':
    checksums = read(ROOT/'fixtures/checksums.json')
    for name, corpus in [('probes-prague', prague()), ('probes-forks', forks()), ('raw-selector', selector()), ('amsterdam', amsterdam()),
                         ('initial', annotate_initial()), *annotate_blockhash().items()]:
        path = ROOT/'fixtures/corpora'/(name+'.json')
        if name in ['initial', 'h30', 'reorg', 'reorg-safe']:  # Hand-written: keep its key order and layout.
            path.write_text(json.dumps(corpus, indent=2)+'\n')
        else:
            write(path, corpus)
        checksums['corpora/'+name+'.json'] = sha(path)
    write(ROOT/'fixtures/checksums.json', checksums)

"""Rebuild the focused VM and RPC boundary cases from the frozen chains and public fixture keys."""
import rlp
from eth_hash.auto import keccak
from eth_keys import keys
from build_probe_fixtures import (ROOT, WITNESS_KEY, WITNESS_PRICE, asm, case, deploy, gas_frames, gas_steps,
                                  load_chain, probe, read, sha, sign_legacy, words, write)
from trace_interop import state_gas
from trace_interop.chain_model import decode_transaction
from trace_interop.execution_models import created_address
from trace_interop.vm_model import intrinsic


def signed(chain, gas, init, value=0):
    """Nonce-zero EIP-155 creation by an untouched fixture account, valid at the selected head."""
    path = ROOT/'fixtures/chains'/chain
    genesis = read(path/'genesis.json')
    sender = WITNESS_KEY.public_key.to_checksum_address().lower()
    account = genesis['alloc'][sender[2:]]
    assert not account.get('code') and int(account.get('nonce', '0x0'), 16) == 0
    assert int(account['balance'], 16) >= gas*WITNESS_PRICE+value
    header = read(path/'headblock.json')
    assert gas <= int(header['gasLimit'], 16) and WITNESS_PRICE >= int(header['baseFeePerGas'], 16)
    assert not any(t['sender'].lower() == sender for b in load_chain(path/'chain.rlp').values() for t in b['transactions'])
    return sign_legacy(WITNESS_KEY, genesis['config']['chainId'], 0, WITNESS_PRICE, gas, None, value, '0x'+init)


def vm_edges():
    cases = []
    # The identity precompile returns byte 0x2a. The output window is pre-filled with aabbccdd.
    # Both a full window and the copied prefix reconstruct the caller's post-call memory.
    setup = asm(42, 0, 'MSTORE', 0xaabbccdd, 32, 'MSTORE')
    def creation(name, program, *checks):
        case(cases, name, 'trace_call', [{'gas': hex(1_000_000), 'data': '0x'+program}, ['vmTrace'], 'latest'],
             probes=list(checks))

    def window(name, instruction, target, width, *, copy=None, write=False):
        # The CALL success word doubles as the next instruction's top operand. In
        # particular EXTCODECOPY consumes an address above its destination.
        before = asm(0, 0, 0) if copy == '3c' else asm(0, 0) if copy else asm(0x55) if write else ''
        args = asm(width, 60, 1, 31) + (asm(0) if instruction == 'f1' else '') + asm(target, 50_000)
        prefix = setup + before + args
        after = copy or ('53' if write else '50')
        init = prefix + instruction + after + asm(4, 60, 'RETURN')
        copied = target == 4 and width > 0
        returned = '2abbccdd' if copied else 'aabbccdd'
        mem = [{'off': 60, 'data': '0x'+returned[:2*width]}] if width else []
        if copied and width > 1:
            mem.append({'off': 60, 'data': '0x2a'})
        if not copied:
            mem.append(None)
        creation(name, init, probe('H20', 'call-window', 'The call reports only its own output window or the exact copied prefix. '
                                    'The next operation has independent memory effects and the caller returns the preserved tail.',
                                    pc=len(prefix)//2, mem=mem, following={'off': 1, 'data': '0x55'} if write else None,
                                    output='0x'+returned))
    for mnemonic, opcode in [('call', 'f1'), ('delegatecall', 'f4')]:
        for size in (0, 1, 4):
            for write in (False, True):
                window(f'{mnemonic}-window-{size}' + ('-mstore8' if write else ''), opcode, 4, size, write=write)
    for mnemonic, opcode in [('mcopy', '5e'), ('calldatacopy', '37'), ('codecopy', '39'),
                             ('extcodecopy', '3c'), ('returndatacopy', '3e')]:
        window('zero-'+mnemonic, 'f1', 4, 1, copy=opcode)
    window('empty-account', 'f1', 0xfeed, 4)
    window('funded-eoa', 'f1', int(WITNESS_KEY.public_key.to_address(), 16), 4)
    for label, child in [('invalid', 'fe'), ('underflow', '01')]:
        # Deploy a single opcode. Two calls at the same PC fail before the child executes
        # a step. The CALL is warm after CREATE, and neither failed call returns gas.
        loader = deploy(child)
        size = len(loader)//2
        prefix = asm(int(loader, 16), 0, 'MSTORE', size, 32-size, 0, 'CREATE', 0, 'MSTORE', 2)
        loop = asm('JUMPDEST', 0, 0, 0, 0, 0, 0) + '51' + asm(10_000)
        init = prefix + loop + asm('CALL', 'POP', 1, 'SWAP1', 'SUB', 'DUP1', len(prefix)//2, 'JUMPI', 'POP', 'STOP')
        creation('repeat-'+label, init, probe('H20', 'failed-children',
                 'Both calls at the same pc retain separate empty child traces, the forwarded gas charge and the parent continuation.',
                 pc=len(prefix+loop)//2, child='0x'+child, cost=10_100, stop=len(init)//2-1))
    # bn254 addition rejects this point. BLS G1 addition requires 256 bytes, so one byte cannot succeed.
    bn = next(c for c in read(ROOT/'fixtures/corpora/precompiles.json')['cases'] if c['name'] == 'root-failed')
    for label, target, data in [('bn254', 6, bn['request']['params'][0]['data']), ('bls', 11, '0x01')]:
        case(cases, 'root-'+label, 'trace_call', [{'gas': hex(1_000_000), 'to': '0x'+f'{target:040x}', 'data': data},
            ['trace', 'vmTrace'], 'latest'], probes=[
                probe('H09', 'precompile-halt', 'An exceptional root precompile halt returns empty output, with no revertReason or success result.'),
                probe('H20', 'empty-vm', 'A root precompile has empty code and no VM instructions even on failure.')])
    limit = int(read(ROOT/'fixtures/chains/a/headblock.json')['gasLimit'], 16)
    raw = signed('a', 200_000, '45'+asm(0, 'MSTORE', 32, 0, 'RETURN'))
    case(cases, 'signed-gaslimit', 'trace_rawTransaction', [raw, ['trace']], probes=[
        probe('H15', 'outputs', 'GASLIMIT in a signed simulation reads the selected block gas limit, independent of the transaction budget.',
              expected=[words(limit)])])
    return {'cases': cases}


def limits():
    cases = []
    cap = 2_000_000
    for label, gas in [('below', cap-1), ('at', cap), ('above', cap+1)]:
        init = asm('GAS', 0, 'MSTORE', 32, 0, 'RETURN')
        expected = words(gas - intrinsic('0x'+init, True) - 2)
        case(cases, 'signed-'+label, 'trace_rawTransaction', [signed('a', gas, init), ['trace']], probes=[
            probe('H13', 'signed-cap', 'A signed transaction within the limit executes with its original gas budget. '
                  'Above the configured cap it is rejected without clamping (-38026 recommended).', gas=gas, expected=expected)])
    # The CODECOPY source begins past the end of this short program. Its memory delta
    # is exactly size zero bytes and the JSON hex string alone crosses one MiB.
    for label, size in [('small', 4096), ('large', 0x81000)]:
        init = asm(size, 64, 0, 'CODECOPY', 'STOP')
        case(cases, 'response-'+label, 'trace_call', [{'data': '0x'+init, 'gas': hex(cap)}, ['vmTrace'], 'latest'],
             **({'late_failure': 'The CODECOPY delta alone exceeds a one MiB response budget.'} if label == 'large' else {}),
             probes=[probe('H25', 'response-size', 'A complete CODECOPY delta contains all bytes at the requested destination. '
                           'An enforced response limit requires an explicit error or an abort after output begins.',
                           size=size, code='0x'+init)])
    return {'cases': cases, 'rpc_limits': {'reth': {'gas': cap, 'response_mib': 1}, 'nethermind': {'gas': cap}}}


def signed_amsterdam():
    """The signed excess is state gas. Every request starts at the same frozen head."""
    cases = []
    chain = ROOT/'fixtures/chains/spec'
    genesis = read(chain/'genesis.json')
    assert int(read(chain/'headblock.json')['timestamp'], 16) >= genesis['config']['amsterdamTime']
    chain_id = genesis['config']['chainId']
    sender = WITNESS_KEY.public_key.to_address()
    parent = created_address(sender, 0)
    helper = created_address(parent, 1)
    # Public, deterministic fixture signer, never funded or used on a live network.
    authority = keys.PrivateKey(keccak(b'trace-interop: new Amsterdam fixture authority'))
    target = '0x'+f'{0xfeed:040x}'
    for name, address in [('sender', sender), ('beneficiary', target), ('authority', authority.public_key.to_address()),
                          ('contract', parent), ('helper', helper)]:
        case(cases, '_control/'+name+'-nonce', 'eth_getTransactionCount', [address, 'latest'], expected_control='0x0')
        case(cases, '_control/'+name+'-code', 'eth_getCode', [address, 'latest'], expected_control='0x')
        if name != 'sender':
            case(cases, '_control/'+name+'-balance', 'eth_getBalance', [address, 'latest'], expected_control='0x0')
    above = 30_000_000

    def record(label, raw, ran, what, *, suicide=False):
        tx = decode_transaction(bytes.fromhex(raw[2:]))
        assert tx['sender'] == sender and tx['nonce'] == 0
        frames = gas_frames(ran)
        if suicide:
            frames[0]['subtraces'] = 1
            frames.append(dict(type='suicide', traceAddress=[0], subtraces=0,
                               action=dict(address=parent, refundAddress=target, balance='0x1')))
        steps = gas_steps(ran, include_code=True)
        case(cases, label, 'trace_rawTransaction', [raw, ['trace', 'vmTrace']], state_gas=True, probes=[
            probe('H10', 'frames', 'The signed execution budget is capped at 2^24 before intrinsic gas. '+what,
                  expected=frames),
            probe('H20', 'steps', 'Every step includes the execution charge, signed state charge and remaining balances '
                  'through every child, with no extra operations.', expected=steps),
            probe('H21', 'omits-zero', 'A step reports each state gas member exactly when nonzero.', expected=steps)])

    def create(init):
        size = len(init)//2
        assert 0 < size <= 32
        return asm(int(init, 16), 0, 'MSTORE', size, 32-size, 0, 'CREATE')

    def program(name, code, what, *, gas=above, value=0, suicide=False):
        ran = state_gas.creation(gas, code, True)
        record(name, signed('spec', gas, code, value), ran, what, suicide=suicide)
        return ran

    store = asm(1, 0, 'SSTORE')
    stop = asm('STOP')
    program('signed-reservoir', store+stop, 'A new slot consumes the reservoir left after account creation.')
    deep = create(create(store+stop)+stop)+stop
    ran = program('nested-create', deep, 'Both CREATEs pass the full remaining reservoir to the child. '
                  'The grandchild charges a fresh storage slot.')
    assert ran.children[0].children[0].state == state_gas.STORAGE_SET
    # Deploy a helper that clears slot zero. DELEGATECALL uses the storage of the creating frame.
    runtime = asm(0, 0, 'SSTORE', 'STOP')
    size = len(runtime)//2
    loader = asm(int(runtime, 16), 0, 'MSTORE', size, 32-size, 'RETURN')
    code = create(loader) + asm('POP') + store + asm(0, 0, 0, 0, int(helper, 16), 100_000) + 'f4' + stop
    for label, gas in [('delegate-refill', above), ('delegate-spill', 1_000_000)]:
        ran = program(label, code, 'The delegate clears its parent’s fresh slot and reports negative stateGasUsed. '
                      'The refill repays outstanding execution gas before increasing the reservoir.', gas=gas)
        assert ran.children[1].state == -state_gas.STORAGE_SET
    program('value-call', asm(0, 0, 0, 0, 1, 0xfeed, 50_000, 'CALL', 'STOP'),
            'The CALL creates the recipient before entry and gives the child its stipend.', value=1)
    program('selfdestruct', asm(0xfeed, 'SELFDESTRUCT'),
            'SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account.', value=1, suicide=True)

    # The authority is distinct from both sender and destination. No code executes after the pre-frame charges.
    auth = [chain_id, bytes.fromhex(parent[2:]), 0]
    auth += list(authority.sign_msg_hash(keccak(b'\x05'+rlp.encode(auth))).vrs)
    fields = [chain_id, 0, 0, WITNESS_PRICE, above, bytes.fromhex(target[2:]), 0, b'', [], [auth]]
    fields += list(WITNESS_KEY.sign_msg_hash(keccak(b'\x04'+rlp.encode(fields))).vrs)
    raw = '0x04'+rlp.encode(fields).hex()
    assert decode_transaction(bytes.fromhex(raw[2:]))['authorizations'][0]['authority'] == authority.public_key.to_address()
    record('authorization', raw, state_gas.authorization(above),
           'A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage.')
    return {'cases': cases}


if __name__ == '__main__':
    checksums = read(ROOT/'fixtures/checksums.json')
    for name, corpus in [('vm-edges', vm_edges()), ('rpc-limits', limits()), ('amsterdam-signed', signed_amsterdam())]:
        path = ROOT/'fixtures/corpora'/f'{name}.json'
        write(path, corpus)
        checksums['corpora/'+path.name] = sha(path)
    write(ROOT/'fixtures/checksums.json', checksums)

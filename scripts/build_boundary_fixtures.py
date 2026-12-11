"""Rebuild the focused VM and RPC boundary cases from the frozen chains and public fixture keys."""
from build_probe_fixtures import (ROOT, WITNESS_KEY, WITNESS_PRICE, asm, case, deploy, load_chain,
                                  probe, read, sha, sign_legacy, words, write)


def signed(chain, gas, init):
    """Nonce-zero EIP-155 creation by an untouched fixture account, valid at the selected head."""
    path = ROOT/'fixtures/chains'/chain
    genesis = read(path/'genesis.json')
    sender = WITNESS_KEY.public_key.to_checksum_address().lower()
    account = genesis['alloc'][sender[2:]]
    assert not account.get('code') and int(account.get('nonce', '0x0'), 16) == 0
    assert int(account['balance'], 16) >= gas*WITNESS_PRICE
    header = read(path/'headblock.json')
    assert gas <= int(header['gasLimit'], 16) and WITNESS_PRICE >= int(header['baseFeePerGas'], 16)
    assert not any(t['sender'].lower() == sender for b in load_chain(path/'chain.rlp').values() for t in b['transactions'])
    return sign_legacy(WITNESS_KEY, genesis['config']['chainId'], 0, WITNESS_PRICE, gas, None, 0, '0x'+init)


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
        from trace_interop.vm_model import intrinsic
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
             probes=[probe('H25', 'response-size', 'A complete CODECOPY trace contains the exact destination and a final STOP. '
                           'An enforced response limit requires an explicit error or an abort after output begins.',
                           size=size, code='0x'+init)])
    return {'cases': cases, 'rpc_limits': {'reth': {'gas': cap, 'response_mib': 1}, 'nethermind': {'gas': cap}}}


if __name__ == '__main__':
    checksums = read(ROOT/'fixtures/checksums.json')
    for name, corpus in [('vm-edges', vm_edges()), ('rpc-limits', limits())]:
        path = ROOT/'fixtures/corpora'/f'{name}.json'
        write(path, corpus)
        checksums['corpora/'+path.name] = sha(path)
    write(ROOT/'fixtures/checksums.json', checksums)

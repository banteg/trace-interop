"""Independent H15 oracles for the frozen, empty-block Prague chain.

No trace response supplies expected gas or balances. Tiny creation programs make
upfront payment and prior-call settlement observable even without stateDiff.
"""
import re

from .execution_models import balance_delta, created_address, quantity
from .rules import mapping, recommended_note, rejection, violation
from .vm_model import intrinsic

SENDER = '0x7e5f4552091a69125d5dfcb7b8c2659029395bdf'
MINER = '0x' + '00' * 20
EMPTY = '0x' + '00' * 18 + '4444'
BALANCE = 10**18
GAS = 200_000
LOOP = 5000


def loop_program(iterations):
    """A counted loop: PUSH2 n, then JUMPDEST PUSH1 1 SWAP1 SUB DUP1 PUSH1 3 JUMPI until the counter is zero."""
    return f'0x61{iterations:04x}5b600190038060035700'


PROGRAMS = {
    # Seven words: gas price, base fee, number, timestamp, gas limit,
    # CALLER BALANCE (after upfront payment/value), COINBASE BALANCE (before tip).
    'environment': '0x3a60005248602052436040524260605245608052333160a052413160c05260e06000f3',
    'refund': '0x6001600055600060005560006000f3',
    'revert': '0x602a60005260206000fd',
    'out-of-gas': '0x63ffffffff51',
    # Seven vmTrace steps per iteration, megabytes in all, so a streaming server commits output while it runs.
    'loop': loop_program(LOOP),
}
# Recommended eth_simulateV1 codes for the fee/funding violations of trace_call and trace_callMany
# validation; tip above cap recommends invalid params. The violation is required, the code is not (H14).
SIMULATE_CODES = {'funds': -38014, 'base_fee': -38012, 'priority': -32602}
# Defects that make the call object invalid regardless of state; they take precedence over
# state-dependent rejections when a call violates several rules (H14).
STATELESS = {'priority'}


def gas_used(program, gas_limit=GAS):
    if program == 'transfer':
        return 21000
    if program == 'out-of-gas':
        return gas_limit
    initial = intrinsic(PROGRAMS[program], True)
    if program == 'environment':
        # Five 2-gas reads, two warm BALANCE reads (CALLER/COINBASE),
        # seven PUSH/MSTORE pairs, seven new memory words and RETURN pushes.
        return initial + 5*2 + 2*(2+100) + 7*6 + 7*3 + 6 + 224*200
    if program == 'revert':
        return initial + 18
    if program == 'loop':
        # PUSH2, then per iteration JUMPDEST (1), PUSH1, SWAP1, SUB, DUP1, PUSH1 (3 each) and JUMPI (10); STOP is free.
        return initial + 3 + LOOP*26
    # Cold zero->one SSTORE (22100), warm dirty reset (100), six PUSH1s.
    # Reset-to-original refund is 19900, limited to 1/5 of spent gas (EIP-3529).
    spent = initial + 22100 + 100 + 18
    return spent - min(19900, spent//5)


def expected_steps(case):
    """Compute execution expectations from requests and frozen header/prestate."""
    params = case['request']['params']
    pairs = params[0] if case['request']['method'] == 'trace_callMany' else [[params[0], params[1]]]
    env = case['context']['_environment']
    base = env['BASEFEE']
    sender_balance = BALANCE
    miner_balance = 0
    nonce = 10
    steps = []
    for (call, modes), program in zip(pairs, case['fee_policy']['programs'], strict=True):
        sender = call['from']
        if sender != SENDER:
            before, tx_nonce = 0, 0
        else:
            before, tx_nonce = sender_balance, nonce
        cap = int(call.get('gasPrice', call.get('maxFeePerGas', '0x0')), 16)
        tip_cap = int(call.get('gasPrice', call.get('maxPriorityFeePerGas', '0x0')), 16)
        price = min(cap, base + tip_cap)
        gas_limit = int(call['gas'], 16)
        value = int(call.get('value', '0x0'), 16)
        used = gas_used(program, gas_limit)
        failed = program in ['revert', 'out-of-gas']
        sent = 0 if failed else value
        paid = used * price
        tip = used * max(price-base, 0)
        output = '0x'
        if program == 'environment':
            words = [price, 0 if price == 0 else base, env['NUMBER'], env['TIMESTAMP'], env['GASLIMIT'],
                     before-gas_limit*price-value, miner_balance]
            output += ''.join(f'{word:064x}' for word in words)
        elif program == 'revert':
            output += f'{42:064x}'
        recipient = call.get('to') or created_address(sender, tx_nonce)
        steps.append(dict(output=output, modes=modes, failed=failed, used=used,
                          sender=sender, before=before, after=before-paid-sent,
                          nonce=tx_nonce, miner_before=miner_balance, miner_after=miner_balance+tip,
                          recipient=recipient, sent=sent, burn=used*min(price, base)))
        if sender == SENDER:
            sender_balance = before-paid-sent
            nonce += 1
        miner_balance += tip
    return steps


def first_invalid(case):
    """Identify the first invalid call and every constraint it violates, without consulting any response.

    Among several violations, a stateless defect takes precedence (`reportable`).
    """
    params = case['request']['params']
    calls = [p[0] for p in params[0]] if case['request']['method']=='trace_callMany' else [params[0]]
    balances = {SENDER:BALANCE}
    base = case['context']['_environment']['BASEFEE']
    for index, (call, program) in enumerate(zip(calls, case['fee_policy']['programs'], strict=True)):
        cap = int(call.get('gasPrice', call.get('maxFeePerGas', '0x0')),16)
        tip = int(call.get('gasPrice', call.get('maxPriorityFeePerGas', '0x0')),16)
        value, limit = int(call.get('value','0x0'),16), int(call['gas'],16)
        balance = balances.get(call['from'],0)
        violations = ({'priority'} if tip>cap else set()) | ({'base_fee'} if cap<base and (cap or tip) else set())
        if balance<value+limit*cap:
            violations.add('funds')
        if violations:
            return index, violations
        balances[call['from']] = balance-gas_used(program,limit)*min(cap,base+tip)-(0 if program in ['revert','out-of-gas'] else value)
    raise ValueError('Rejection fixture has no independent violation: '+case['name'])


def reportable(violations):
    """The violations a rejection may name: the stateless defects if any, otherwise every violation."""
    return violations & STATELESS or violations


def assess(case, observation):
    policy = case.get('fee_policy')
    if not policy:
        return []
    checks = []
    def add(ok, requirement, detail=''):
        checks.append(dict(topic='H15', status='matches' if ok else 'change_needed',
                           requirement=requirement, detail=detail))
    status = observation.get('status')
    if status not in ['result', 'rpc_error']:
        return [dict(topic='H15', status='blocked', requirement='Inspect the fee-policy response.', detail=str(status))]
    response = mapping(observation.get('response'))
    if policy['admission'] == 'reject':
        error = mapping(response.get('error'))
        index, violations = first_invalid(case)
        if status != 'rpc_error':
            add(False, 'Reject this independently invalid fee/funding request before execution.', policy['reason'])
            return checks
        message = str(error.get('message','')).lower()
        kind = violation(message)
        if not rejection(status, response) or kind not in SIMULATE_CODES:
            return [dict(topic='H15',status='blocked',requirement='Identify a fee/funding validation rejection.',
                         detail='A generic/internal/crash error does not prove validation: '+message)]
        named_index = re.search(r'(?:call |txindex )(\d+)', message)
        expected = reportable(violations)
        precedence = f' {kind} is violated too, but {" and ".join(sorted(expected))} takes precedence.' if kind in violations - expected else ''
        code = error.get('code')
        data = error.get('data')
        if case['request']['method'] == 'trace_callMany' and isinstance(data, dict) and 'index' in data:
            reported = data['index']
            checks.append(dict(topic='H16', status='matches' if type(reported) is int and reported == index else 'change_needed',
                               requirement='A supplied error.data.index must identify the failing decoded item; the field is recommended.',
                               detail=f'Expected item {index}; reported {reported!r}.'))
        add(kind in expected and (named_index is None or int(named_index[1]) == index),
            'Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. '
            'The eth_simulateV1 code is recommended.',
            f'Expected call {index}: {" or ".join(sorted(expected))}; observed {kind} with code {code}'
            f'{recommended_note(code, SIMULATE_CODES[kind])}.'+precedence+' '+policy['reason'])
        return checks
    result = response.get('result')
    envelopes = result if case['request']['method'] == 'trace_callMany' else [result]
    steps = expected_steps(case)
    admitted = status == 'result' and isinstance(envelopes, list) and len(envelopes) == len(steps) and all(
        isinstance(e, dict) and 'output' in e and 'error' not in e for e in envelopes)
    add(admitted, 'Execute each valid simulation and return one envelope per call.')
    if not admitted:
        return checks
    def account_bounds(account, before, after, field='balance'):
        change = account.get(field, '=')
        if before == after:
            return change == '=' or change == {'+': hex(after)} or change == {'*': {'from': hex(before), 'to': hex(after)}}
        if change == {'+': hex(after)}:
            return before == 0
        pair = change.get('*') if isinstance(change, dict) else None
        return isinstance(pair, dict) and quantity(pair.get('from')) == before and quantity(pair.get('to')) == after
    for i, (envelope, step) in enumerate(zip(envelopes, steps, strict=True)):
        add(envelope.get('output') == step['output'],
            f'Call {i}: use BASEFEE zero for zero fees and the selected base fee for priced calls; preserve other block fields and expose upfront payment and prior settlement through BALANCE.',
            f'Expected output {step["output"]}; independently charged gas {step["used"]}.')
        if 'trace' in step['modes']:
            trace = envelope.get('trace')
            roots = [f for f in trace if isinstance(f, dict) and f.get('traceAddress') == []] if isinstance(trace, list) else []
            add(len(roots) == 1 and bool(roots[0].get('error')) == step['failed'],
                f'Call {i}: distinguish admission from the known execution success/failure.')
        if 'stateDiff' not in step['modes']:
            continue
        diff = envelope.get('stateDiff')
        if not isinstance(diff, dict) or any(not isinstance(a, dict) for a in diff.values()):
            add(False, f'Call {i}: return the requested stateDiff.')
            continue
        # Addresses are case-insensitive: a client may key stateDiff by EIP-55 checksums.
        accounts = {address.lower(): account for address, account in diff.items()}
        sender = accounts.get(step['sender'].lower(), {})
        miner = accounts.get(MINER, {})
        deltas = [balance_delta(a.get('balance', '=')) for a in diff.values()]
        add(account_bounds(sender, step['before'], step['after'])
            and account_bounds(sender, step['nonce'], step['nonce']+1, 'nonce')
            and account_bounds(miner, step['miner_before'], step['miner_after'])
            and (not step['sent'] or balance_delta(accounts.get(step['recipient'].lower(), {}).get('balance', '=')) == step['sent'])
            and all(d is not None for d in deltas) and sum(deltas) == -step['burn'],
            f'Call {i}: settle exact gas, unused-gas/refund credits, transferred value, nonce, beneficiary tip and base-fee burn.',
            f'Sender {step["before"]}->{step["after"]}; miner {step["miner_before"]}->{step["miner_after"]}; burn {step["burn"]}.')
    return checks


def assess_compatibility(case, observation, peers):
    """Compare observable call semantics, without treating agreement as correctness."""
    reference = case.get('fee_reference')
    if not reference:
        return []
    def outcome(obs, eth=False):
        response = mapping(obs.get('response'))
        status = obs.get('status', 'not_observed')
        if status == 'result':
            result = response.get('result')
            if not eth and isinstance(result, dict):
                roots = [f for f in result.get('trace', []) if isinstance(f, dict)
                         and f.get('traceAddress') == []] if isinstance(result.get('trace'), list) else []
                if len(roots) > 1:
                    return None, 'multiple root frames for one call'
                if len(roots) == 1 and roots[0].get('error'):
                    # This is a failed EVM execution, not a validation rejection.
                    # Empty output bytes alone cannot establish successful execution.
                    if str(roots[0]['error']).lower() == 'insufficient balance for transfer':
                        return ('halt', 'funds'), ''
                    # Any root failure differs from output or a rejection; only another halt may be this one.
                    return ('halt', None), 'unclassified root execution error: '+str(roots[0]['error'])
            output = result if eth else result.get('output') if isinstance(result, dict) and 'error' not in result else None
            if isinstance(output, str) and re.fullmatch(r'0x(?:[0-9a-fA-F]{2})*', output):
                return ('output', output.lower()), ''
            return None, 'invalid execution output'
        if status == 'rpc_error':
            error = mapping(response.get('error'))
            message = str(error.get('message', '')).lower()
            if rejection(status, response) and message == 'evm error: outoffunds':
                return ('halt', 'funds'), ''
            kind = violation(message)
            # Compare the condition the message identifies; error codes are only recommended.
            if rejection(status, response) and kind in SIMULATE_CODES:
                return ('rejection', kind), ''
            return None, 'unclassified RPC error: '+message
        return None, status
    left, left_error = outcome(peers.get(reference, {}), eth=True)
    right, right_error = outcome(observation)
    if left and left[0] == 'halt' and right == ('output', '0x'):
        result = mapping(observation.get('response')).get('result')
        roots = [f for f in result.get('trace', []) if isinstance(f, dict)
                 and f.get('traceAddress') == []] if isinstance(result, dict) and isinstance(result.get('trace'), list) else []
        if not roots:
            requested = 'trace' in case['request']['params'][1]
            reason = 'The requested root is missing' if requested else 'This selection omits the root'
            right, right_error = None, reason + '. Empty bytes alone cannot distinguish a halt from an empty return'
    def describe(value, error):
        if value is None or value[1] is None:
            return error
        if value[0] == 'output':
            return f'execution output ({(len(value[1])-2)//2} bytes)'
        if value[0] == 'halt':
            return f'{value[1]} execution halt'
        return f'{value[1]} rejection'
    detail = f'eth_call: {describe(left,left_error)}; trace_call: {describe(right,right_error)}.'
    if left and right and left[0] == right[0] == 'output':
        if left == right:
            detail += ' Output bytes agree.'
        elif len(left[1]) == len(right[1]) == 450:
            names = ['GASPRICE','BASEFEE','NUMBER','TIMESTAMP','GASLIMIT','sender BALANCE','beneficiary BALANCE']
            differences = [f'{name}: eth_call {int(left[1][2+i*64:2+(i+1)*64],16)}, trace_call {int(right[1][2+i*64:2+(i+1)*64],16)}'
                           for i,name in enumerate(names) if left[1][2+i*64:2+(i+1)*64] != right[1][2+i*64:2+(i+1)*64]]
            detail += ' Differing words: '+'; '.join(differences)+'.'
        else:
            detail += ' Output bytes differ.'
    unknown = left is None or right is None or None in (left[1], right[1]) and left[0] == right[0]
    status = 'blocked' if unknown else 'matches' if left == right else 'change_needed'
    return [dict(topic='H15', status=status,
                 requirement='The identical eth_call and trace_call request has the same observable execution output, identifiable execution halt or fee/funding rejection class.',
                 detail=detail)]

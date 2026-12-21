"""Declarative probe expectations carried by the corpus, never learned from a response.

A case lists `probes`: each names its decision topic, a kind and the expected values
its generator derived from frozen chain data, fixture bytecode or the bounded VM
model. Each kind checks one property, so a verdict names the property that differs.
An `error` probe requires an error response; its optional `recommended` code is reported, not required,
its optional `required` code must match (the draft requires -32001 for an unknown block),
and its optional `names` (a rules.violation kind) requires the message to report that violation.
For `requireCanonical`, `noncanonical_if_held` names the block lookup that permits -32000
alongside -32001 when the client still serves the requested hash.
A probe with `or_rejected` (a recommended code) is also met by an error response, for a request the
draft lets a server either honor or reject, such as a member name in another letter case (H14).
A probe may declare `depends` ({topic, reason}): an error response then blocks it, since
the error cannot separate its property from that dependency. A dependent `same-output` probe whose
eth_call twin is rejected for the same violation meets eth_call parity instead, and any other
dependent probe on a response rejected for a known violation has no executed result to judge. A probe with `observe` (a
reason) records its outcome as an observation, never as a verdict; with `extension` it is
extension evidence, which does not hold a topic's verdict open (presentation.verdict). A probe with
`control` (a reason) records its outcome as supporting evidence, such as an eth_call parity twin,
which neither judges the build nor holds the topic open.
A `state` probe names the state and block environment a request ran against; with `or_unavailable` (a
recommended code) an error for state the client no longer holds also meets it, and with `or_dropped` (a case
reading the block by hash) so does -32001 from a client that no longer holds the block. A `found` probe requires a
non-null result and a `result` probe its exact `expected` value.
A `steps` probe compares the root vmTrace steps' execution cost, signed state gas cost and both balances after each
step, and an `omits-zero` probe requires the state gas members to be omitted exactly when zero (EIP-8037).
A `block-hash` probe (H33) classifies which block a trace_filter blockHash selected. An
`extra-charge` probe compares an account's stateDiff balance change with a reference twin's
that runs the same gas at the same price, so the difference isolates one fee, such as the blob fee.
"""
import json
import re

from .execution_models import balance_delta
from .rules import (
    call_object,
    deleted_storage_shape,
    embedded_error,
    page_dependencies,
    recommended_note,
    rejection,
    unavailable_state,
    violation,
)
from .vm_model import UnsupportedProgram, execute, store_words, words, same as exact


def mapping(value):
    return value if isinstance(value, dict) else {}


def sequence(value):
    return value if isinstance(value, list) else []


def same(actual, expected):
    """Compare a frame against its expected subset. Hex strings compare case-insensitively
    (addresses), labels exactly; `error: None` requires no error and `error: '*'` any non-empty label;
    `absent` lists result keys that must be missing and `missing` keys of the object itself; `result: None`
    requires an omitted or null result."""
    for key, want in expected.items():
        if key == 'absent':
            if set(want) & set(mapping(actual.get('result'))):
                return False
        elif key == 'missing':
            if set(want) & set(actual):
                return False
        elif key == 'error' and want is None:
            if 'error' in actual:
                return False
        elif key == 'error' and want == '*':
            if not isinstance(actual.get('error'), str) or not actual['error']:
                return False
        elif key == 'result' and want is None:
            if actual.get('result') is not None:
                return False
        elif isinstance(want, dict):
            if not isinstance(actual.get(key), dict) or not same(actual[key], want):
                return False
        elif isinstance(want, str) and want.startswith('0x') and isinstance(actual.get(key), str):
            if actual[key].lower() != want.lower():
                return False
        elif actual.get(key) != want or type(actual.get(key)) is not type(want):
            return False
    return True


def first_difference(actual, expected):
    if not isinstance(actual, list):
        return f'expected a list of {len(expected)} records, got {type(actual).__name__}'
    for i, want in enumerate(expected):
        if i >= len(actual):
            return f'record {i} missing; expected {want}'
        if not isinstance(actual[i], dict) or not same(actual[i], want):
            return f'record {i}: expected {want}, got {actual[i]}'
    if len(actual) > len(expected):
        return f'{len(actual)-len(expected)} unexpected extra records, first {actual[len(expected)]}'
    return ''


def step_difference(ops, expected, path=''):
    """The first vmTrace step whose execution cost, signed state cost or balances after the step differ,
    in the frame or in a child frame a step entered (`sub`, compared the same way).
    An omitted state member reads as zero; `omission_difference` owns whether it is omitted."""
    if not exact([mapping(o).get('pc') for o in ops], [e['pc'] for e in expected]):
        return f'{path}expected steps at pc {[e["pc"] for e in expected]}, got {[mapping(o).get("pc") for o in ops]}'
    for op, want in zip(ops, expected):
        ex = mapping(op.get('ex'))
        got = {'cost': op.get('cost'), 'stateGasCost': op.get('stateGasCost', 0), 'used': ex.get('used'), 'stateUsed': ex.get('stateUsed', 0)}
        if not exact(got, {k: want[k] for k in got}):
            return f'{path}pc {want["pc"]} {want["op"]}: expected {({k: want[k] for k in got})}, got {got}'
        if 'sub' in want:
            if 'subCode' in want and (mapping(op.get('sub')).get('code') != want['subCode']
                                      or not isinstance(mapping(op.get('sub')).get('ops'), list)):
                return f'{path}pc {want["pc"]} {want["op"]}: missing child VM or different child code'
            inner = step_difference(sequence(mapping(op.get('sub')).get('ops')), want['sub'], f'{path}pc {want["pc"]} {want["op"]} sub, ')
            if inner:
                return inner
    return ''


def omission_difference(ops, expected, path=''):
    """The first step, in the frame or a child frame, that reports a zero state member or omits a nonzero one."""
    if len(ops) != len(expected):
        return f'{path}expected {len(expected)} steps to check state members, got {len(ops)}'
    for op, want in zip(ops, expected):
        for holder, member in [(mapping(op), 'stateGasCost'), (mapping(mapping(op).get('ex')), 'stateUsed')]:
            if (member in holder) != (want[member] != 0) or member in holder and (type(holder[member]) is not int or holder[member] == 0):
                return f'{path}pc {want["pc"]} {want["op"]}: {member} is {"reported as "+str(holder[member]) if member in holder else "omitted"}; expected {want[member]}'
        if 'sub' in want:
            inner = omission_difference(sequence(mapping(mapping(op).get('sub')).get('ops')), want['sub'], f'{path}pc {want["pc"]} {want["op"]} sub, ')
            if inner:
                return inner
    return ''


def quantity(value):
    try:
        return int(value, 16) if isinstance(value, str) else None
    except ValueError:
        return None


def gas_word(value):
    """The GAS witness returns exactly one 32-byte DATA word."""
    if isinstance(value, str) and re.fullmatch('0x[0-9a-fA-F]{64}', value):
        return int(value, 16)
    return None


def witness_values(witness, result):
    """Each named witness read from a result: a 32-byte output word, or the value a stateDiff
    account field changed from, i.e. its value in the state the transaction ran against."""
    output = mapping(result).get('output')
    data = output[2:] if isinstance(output, str) and output.startswith('0x') else ''
    diff = mapping(mapping(result).get('stateDiff'))
    values = {}
    for name, source in witness.items():
        if 'word' in source:
            value = quantity('0x'+data[64*source['word']:64*source['word']+64]) if len(data) >= 64*source['word']+64 else None
        else:
            value = quantity(mapping(mapping(mapping(diff.get(source['account'])).get(source['field'])).get('*')).get('from'))
        values[name] = value
    return values


def candidate(candidates, values):
    """The first candidate label whose every witness equals the observed value, or None."""
    return next((label for label, want in candidates
                 if all(values.get(k) is not None and values[k] == quantity(v) for k, v in want.items())), None)


def state_check(probe, status, response, result, dropped=False):
    """Which state, and with `environments` which block environment, a request ran against (H12, H32).
    An `observe` probe classifies an explicit selector against its `expected` and `default` (the
    two-argument choice) candidates as honored, ignored or rejected; otherwise the expected
    candidates are required. Witness values are shown only when no candidate explains them."""
    expected, observe = probe['expected'], 'observe' in probe
    prefix = 'Selector '+probe['selector']+': ' if 'selector' in probe else ''
    if status != 'result' or embedded_error(response):
        error = mapping(response.get('error') or mapping(result).get('error'))
        code, message = error.get('code'), str(error.get('message', ''))[:120]
        if code == -32602:
            detail = f'rejected as invalid params (-32602: {message}).'
        elif violation(message):
            detail = f'rejected as {violation(message)} ({code}: {message}), although valid at the expected state.'
        else:
            detail = f'{status} {code}: {message}.'
        if observe:
            return {'topic': probe['topic'], 'status': 'observation', 'requirement': probe['requirement'],
                    'detail': prefix+detail, **({'extension': True} if probe.get('extension') else {})}
        if 'or_unavailable' in probe and status == 'rpc_error' and unavailable_state(error):
            return {'topic': probe['topic'], 'status': 'matches', 'requirement': probe['requirement'], 'role': 'rejection',
                    'detail': prefix+f'Reported the state as unavailable ({code}: {message})'+recommended_note(code, probe['or_unavailable'])+'.'}
        if dropped and status == 'rpc_error' and code == -32001:
            return {'topic': probe['topic'], 'status': 'matches', 'requirement': probe['requirement'], 'role': 'rejection',
                    'detail': prefix+f'No longer holds the block (eth_getBlockByHash returns null) and reported it as unknown ({code}: {message}).'}
        return {'topic': probe['topic'], 'status': 'change_needed', 'requirement': probe['requirement'],
                'detail': prefix+'Expected an execution; '+detail, 'role': 'result'}
    values = witness_values(probe['witness'], result)
    state = candidate(probe['states'], values)
    environment = candidate(probe['environments'], values)
    ran = (state or 'an unrecognised state') + (
        ' in ' + (environment or 'an unrecognised environment') if probe['environments'] else '')
    if state is None or probe['environments'] and environment is None:
        ran += ' (' + ', '.join(f'{k} {"none" if v is None else hex(v)}' for k, v in values.items()) + ')'
    matched = state == expected['state'] and environment == expected.get('environment')
    if not observe:
        target = expected['state'] + (' in '+expected['environment'] if 'environment' in expected else '')
        return {'topic': probe['topic'], 'status': 'matches' if matched else 'change_needed',
                'requirement': probe['requirement'], 'role': 'result',
                'detail': f'Ran against {ran}.' if matched else f'Expected {target}; ran against {ran}.'}
    default = probe.get('default', {})
    if matched:
        detail = f'honored: {ran}.'
    elif state == default.get('state') and environment == default.get('environment'):
        detail = f'ignored, running as the two-argument request: {ran}.'
    elif state == expected['state']:
        detail = f'state honored, environment not: {ran}.'
    else:
        detail = f'neither the selected nor the two-argument state: {ran}.'
    return {'topic': probe['topic'], 'status': 'observation', 'requirement': probe['requirement'],
            'detail': prefix+detail, **({'extension': True} if probe.get('extension') else {})}


def block_hash_check(probe, case, status, response, result, reference):
    """H33: whether a trace_filter blockHash selected exactly the block it names. A selection is
    compared with the numeric filter `reference` of the same build, restricted to that block, or with
    `expected`; with `reject` the request must be an error. The detail classifies the response as
    honored, rejected, answered another block (records localized elsewhere, such as the head),
    [] where the block has records, or partial (the block's records, but not the equivalent's)."""
    block = probe['block']
    wanted = (int(block['number'], 16), block['hash']) if block else None
    head = mapping(case.get('context', {}).get('_head')).get('number')

    def at(record):
        return (mapping(record).get('blockNumber'), mapping(record).get('blockHash'))

    def name(number, digest=None):
        text = f'block {hex(number)}' if type(number) is int else f'block {number!r}'
        if type(number) is int and head and number == int(head, 16):
            text += ' (the head)'
        if wanted and number == wanted[0] and digest != wanted[1]:
            text += f' with hash {str(digest)[:10]}…'
        return text

    def described(records):
        places = list({repr(place): place for place in map(at, records)}.values())  # a client value may be unhashable
        count = f'{len(records)} {"record" if len(records) == 1 else "records"}'
        numbers = [n for n, _ in places if type(n) is int]
        if len(places) > 3 and len(numbers) == len(places):
            return f'{count} from {len(places)} blocks, {name(min(numbers))} to {name(max(numbers))}'
        return f'{count} from {", ".join(name(*place) for place in places)}'
    requested = f'block {block["number"]}' if block else 'the requested block'

    def verdict(ok, detail, role):
        return {'topic': probe['topic'], 'status': 'matches' if ok else 'change_needed',
                'requirement': probe['requirement'], 'detail': detail, 'role': role}

    def blocked(detail):
        return {'topic': probe['topic'], 'status': 'blocked', 'requirement': probe['requirement'], 'detail': detail}
    role = 'rejection' if probe.get('reject') else 'result'
    # What a selection must return, established before the response is judged: without the twin's
    # records, neither a rejection nor a result shows how the member behaves. None requires an error.
    has = None
    if not probe.get('reject'):
        if 'expected' in probe:
            expected, source = probe['expected'], requested
        elif reference is None:
            return blocked(f'The numeric equivalent {probe["reference"]} returned no result.')
        else:
            expected, source = [r for r in reference if at(r) == wanted], f'the numeric equivalent {probe["reference"]}'
            if probe.get('nonempty') and not expected:
                return blocked(f'The numeric equivalent {probe["reference"]} has no records from {requested}, so it cannot show which block was selected.')
        has = f'{source} has ' + (described(expected) if expected else '[]')
    if status == 'rpc_error' or embedded_error(response):
        error = mapping(response.get('error') or mapping(result).get('error'))
        code, message = error.get('code'), str(error.get('message', ''))[:120]
        if not rejection(status, response):
            return verdict(False, f'Failed with {code}: {message}, a server failure rather than a rejection.', role)
        if has is None and probe.get('required') is not None and code != probe['required']:
            return verdict(False, f'Rejected ({code}: {message}); the code must be {probe["required"]}.', role)
        if has is None:
            return verdict(True, f'Rejected ({code}: {message}){recommended_note(code, probe.get("recommended"))}.', role)
        return verdict(False, f'Rejected ({code}: {message}), where {has}.', role)
    if status != 'result' or not isinstance(result, list) or not all(isinstance(r, dict) for r in result):
        return verdict(False, f'Expected a list of trace records; observed {status} {str(result)[:120]}.', role)
    elsewhere = [r for r in result if at(r) != wanted]
    if has is None:
        if not result:
            count = mapping(sequence(case['request'].get('params'))[0]).get('count')
            return verdict(False, 'Accepted: returned []' + (', the count 0 shortcut before validating the selector.' if count == 0 else '.'), role)
        if elsewhere:
            return verdict(False, f'Accepted: answered another block, {described(result)}.', role)
        return verdict(False, f'Accepted: answered {requested}’s {len(result)} records.', role)
    if result == expected:
        return verdict(True, f'Honored: {described(result) if result else "[]"}, the same as {source}'
                       + ('.' if result else '; an empty result alone cannot show which block was selected.'), role)
    if elsewhere:
        return verdict(False, f'Answered another block: {described(result)}, where {has}.', role)
    if not result:
        return verdict(False, f'Returned [] where {has}.', role)
    index = next((i for i, (got, want) in enumerate(zip(result, expected)) if got != want), min(len(result), len(expected)))
    return verdict(False, f'Partial: {described(result)}, where {has}; they first differ at record {index}.', role)


def limit_checks(case, probe, status, response):
    """An enforced limit, the returned bytes and VM completeness are independent properties."""
    limits = case.get('context', {}).get('_limits', {})
    error = mapping(response.get('error'))
    message = str(error.get('message', '')).lower()
    result = mapping(response.get('result'))

    def check(ok, detail, **tags):
        return dict(topic=probe['topic'], status='matches' if ok else 'change_needed',
                    requirement=probe['requirement'], detail=detail, **tags)

    if probe['kind'] == 'signed-cap':
        cap = limits.get('gas')
        if cap is not None and probe['gas'] > cap:
            reached = error.get('code') == -38026 or 'gas' in message and any(k in message for k in ('limit', 'cap', 'exceed', 'too high'))
            yield check(rejection(status, response) and reached,
                        f'Signed gas {probe["gas"]} exceeds cap {cap}. Observed {status} {str(error)[:160]}', role='rejection')
        else:
            output = result.get('output')
            yield check(status == 'result' and output == probe['expected'],
                        f'Expected GAS word {probe["expected"]} with signed gas {probe["gas"]}, got {output}.')
        return

    bound = limits.get('response_mib')
    over = bound is not None and 2*probe['size'] > bound*1024*1024
    if status == 'rpc_error':
        reached = any(k in message for k in ('too large', 'size', 'too big', 'response limit'))
        yield check('late_failure' in case and rejection(status, response) and reached,
                    f'Observed {str(error)[:180]}', role='rejection')
        if 'late_failure' in case and rejection(status, response) and reached:
            yield dict(topic='H20', status='not_applicable', requirement='Inspect a completed VM trace.',
                       detail='The client rejected the large response, so there are no VM operations to inspect.')
        return
    vm = mapping(result.get('vmTrace'))
    ops = sequence(vm.get('ops'))
    length = len(bytes.fromhex(probe['code'][2:]))
    copies = [mapping(mapping(op).get('ex')).get('mem') for op in ops if mapping(op).get('pc') == length-2]
    complete = exact(copies, [{'off': 0, 'data': '0x'+'00'*probe['size']}])
    yield check(status == 'result' and complete and not over,
                f'Expected {probe["size"]} copied bytes. Full delta: {complete}. Above configured limit: {over}.')
    pcs = [mapping(op).get('pc') for op in ops]
    ok = vm.get('code') == probe['code'] and exact(pcs, [0, length-6, length-4, length-2, length-1])
    yield dict(topic='H20', status='matches' if ok else 'change_needed',
               requirement='A successful CODECOPY trace includes all three pushes, the copy and the final STOP.',
               detail=f'Observed pcs {pcs[:8]}.')


def filter_tag_check(context, probe, control, observation):
    """Anchor the tag to an independent header, then check the selected chain from the frozen RLP."""
    def verdict(status, detail):
        return dict(topic='H32', status=status, requirement=probe['requirement'], detail=detail, role='result')

    tag = probe['tag']
    response = mapping(observation.get('response'))
    header = mapping(control.get('response')).get('result')
    if control.get('status') != 'result' or not isinstance(header, dict):
        if tag in ('safe','finalized') and control.get('status') == 'result' and header is None:
            rejected = rejection(observation.get('status'), response)
            return verdict('matches' if rejected else 'change_needed', f'No {tag} header is available. The filter must reject the request.')
        return verdict('blocked', f'No independent {tag} header.')
    blocks = context['_blocks']
    if tag == 'earliest':
        if header.get('number') != '0x0' or header.get('hash') != blocks['0x1']['parent_hash']:
            return verdict('blocked', 'The earliest control does not identify the fixture genesis.')
        selected = [blocks['0x1'], blocks['0x2']]
    elif tag in ('safe','finalized') and header.get('number') == '0x0' and header.get('hash') == blocks['0x1']['parent_hash']:
        # The replica's finalized block can still be genesis.
        selected = []
    else:
        # A replica has no forkchoice API and can expose different safe/finalized heights.
        number = header.get('number')
        block = blocks.get(number) if isinstance(number, str) else None
        if (not block or header.get('hash') != block['hash']
                or tag == 'latest' and number != context['_head']['number']):
            return verdict('blocked', f'The {tag} control does not identify a frozen canonical block.')
        selected = [block]
    expected = [dict(blockHash=b['hash'], blockNumber=b['number'], transactionHash=t['hash'],
                     transactionPosition=i, traceAddress=[])
                for b in selected for i,t in enumerate(b['transactions'])]
    result = response.get('result')
    if observation.get('status') != 'result' or not isinstance(result, list):
        return verdict('change_needed', f'{tag} is available at {header["number"]}. Got {observation.get("status")} {str(response.get("error",""))[:120]}.')
    # The presence of a synthetic reward belongs to H05. Every other record
    # (including children) must belong to a transaction in the selected range.
    records = [mapping(f) for f in result if mapping(f).get('type') != 'reward']
    roots = [f for f in records if f.get('traceAddress') == [] and f.get('type') in ('call','create')]
    detail = first_difference(roots, expected)
    if not selected and result:
        detail = 'The fixture genesis has no trace records.'
    if not detail:
        locations = [{k: v for k,v in root.items() if k != 'traceAddress'} for root in expected]
        if any(not any(same(f, location) for location in locations) for f in records):
            detail = 'An inner record is outside the selected range.'
    return verdict('change_needed' if detail else 'matches',
                   f'{tag} at {header["number"]}, {len(expected)} expected roots. '+detail[:480]) | {'rpc_result': True}


def inclusion_difference(method, result, expected):
    """Localized records identify the inclusion. Replay proves the context with NUMBER and TIMESTAMP."""
    want = dict(expected, error=None, subtraces=0)
    if method == 'trace_replayTransaction':
        envelope = mapping(result)
        # H07 owns the required transactionHash on the envelope. Replay frames are unlocalized.
        if envelope.get('output') != want['result']['output']:
            return f'Expected output {want["result"]["output"]}, got {str(envelope.get("output"))[:90]}.'
        result = envelope.get('trace')
        want = {k: want[k] for k in ('type', 'traceAddress', 'result', 'error', 'subtraces')}
    elif method == 'trace_get':
        result = [result]
    return first_difference(result, [want])


def moving_head_check(probe, observation):
    """Time the RPC and forkchoice requests, without inferring when execution inside the client began."""
    times = observation.get('overlap_ns')
    def verdict(status, detail):
        return dict(topic=probe['topic'], status=status, requirement=probe['requirement'], detail=detail)
    if not isinstance(times, list) or len(times) != 4 or any(type(n) is not int for n in times):
        return verdict('blocked', 'Missing or invalid monotonic timing for this transition.')
    written, start, done, visible = times
    if not (0 <= written <= start < done and start < visible):
        return verdict('blocked', f'The capture does not establish overlapping requests. Times in ns {times}.')
    records = mapping(observation.get('response')).get('result')
    # Synthetic rewards are judged separately by H05. They must still carry
    # the same block identity as every transaction in this response.
    transactions = [r for r in sequence(records) if mapping(r).get('type') != 'reward']
    for head in probe['heads']:
        expected = [dict(type='call', traceAddress=[], subtraces=0, error=None,
                         blockHash=head['hash'], blockNumber=head['number'],
                         transactionPosition=i, transactionHash=h, result={'output':head['output']})
                    for i, h in enumerate(probe['hashes'])]
        consistent = all(same(mapping(r), dict(blockHash=head['hash'], blockNumber=head['number'])) for r in sequence(records))
        if observation.get('status') == 'result' and consistent and not first_difference(transactions, expected):
            timing = 'visible by reply' if visible <= done else 'confirmed after reply'
            return verdict('matches', f'Complete branch {head["hash"][:12]} at height {head["number"]}. Updated head {timing}.')
    return verdict('change_needed', f'Expected one complete branch with {len(probe["hashes"])} roots. '
                   f'Observed {observation.get("status")} with {len(sequence(records))} records.')


def model_steps(case):
    model = case['model']
    call = call_object(case['request']['params'][0])
    environment = {'FRESH_ACCOUNT': 'to' not in call}
    return execute(model['code'], 10_000_000, '0x' if 'to' not in call else call.get('data', call.get('input', '0x')), environment)[0]['ops']


def assess(case, observation, peers):
    probes = case.get('probes')
    if not probes:
        return []
    method = case['request']['method']
    status = observation.get('status')
    response = mapping(observation.get('response'))
    result = response.get('result')
    checks = []

    def add(topic, ok, requirement, detail='', **tags):
        if 'observe' in probe or 'control' in probe:
            checks.append({'topic': topic, 'status': 'observation' if 'observe' in probe else 'control', 'requirement': requirement,
                           'detail': probe.get('observe', probe.get('control'))+(' Observed: '+detail if detail else '')})
            return
        checks.append({'topic': topic, 'status': 'matches' if ok else 'change_needed',
                       'requirement': requirement, 'detail': detail, **{k: v for k, v in tags.items() if v}})

    def envelope(index):
        if method == 'trace_callMany':
            return mapping(result[index]) if isinstance(result, list) and index is not None and index < len(result) else {}
        return mapping(result)

    def peer_result(name):
        peer = mapping(peers.get(name))
        return mapping(peer.get('response')).get('result') if peer.get('status') == 'result' else None

    def rejected_alike(name):
        """The violation this response and its peer `name` are both rejected for, or None."""
        peer = mapping(peers.get(name))
        if status != 'rpc_error' or peer.get('status') != 'rpc_error':
            return None
        kind = violation(mapping(response.get('error')).get('message'))
        return kind if kind and kind == violation(mapping(mapping(peer.get('response')).get('error')).get('message')) else None

    parity = next((rejected_alike(p['reference']) for p in probes
                   if p['kind'] == 'same-output' and 'depends' in p and rejected_alike(p['reference'])), None)

    for probe in probes:
        topic, kind = probe['topic'], probe['kind']
        requirement = probe['requirement']
        if kind == 'filter-tag':
            control = mapping(peers.get('_control/'+probe['tag']+'-header'))
            checks.append(filter_tag_check(case['context'], probe, control, observation))
            continue
        if kind in ('signed-cap', 'response-size'):
            checks.extend(limit_checks(case, probe, status, response))
            continue
        if kind == 'moving-head':
            checks.append(moving_head_check(probe, observation))
            continue
        if kind == 'state':
            held = mapping(peers.get(probe.get('or_dropped')))
            checks.append(state_check(probe, status, response, envelope(probe['index']) if 'index' in probe else result,
                                      held.get('status') == 'result' and mapping(held.get('response')).get('result') is None))
            continue
        if kind == 'block-hash':
            reference = peer_result(probe['reference']) if 'reference' in probe else None
            checks.append(block_hash_check(probe, case, status, response, result,
                                           reference if isinstance(reference, list) else None))
            continue
        if kind == 'error':
            # Any error response satisfies the rule, unless `names` requires it to report that violation;
            # a `recommended` code is reported, never required.
            error = mapping(response.get('error'))
            named = 'names' not in probe or violation(error.get('message')) == probe['names']
            codes = [probe['required']] if 'required' in probe else []
            if 'noncanonical_if_held' in probe:
                selector = case['request']['params'][-1]
                held = mapping(peer_result(probe['noncanonical_if_held']))
                if selector.get('requireCanonical') is True and same(held, {'hash': selector['blockHash']}):
                    codes.append(-32000)
            coded = not codes or error.get('code') in codes
            add(topic, rejection(status, response) and named and coded, requirement,
                f'Observed {status}' + (f' {error.get("code")}: {str(error.get("message"))[:120]}'
                                        + recommended_note(error.get('code'), probe.get('recommended')) if status == 'rpc_error'
                                        else f' with output {str(mapping(result).get("output", result))[:140]}')
                + ('' if named or status != 'rpc_error' else '; the rejection does not report the defect the requirement names.')
                + ('' if coded or status != 'rpc_error' else '; the code must be ' + ' or '.join(map(str, codes)) + '.'),
                role='rejection')
            continue
        if status != 'result' or embedded_error(response):
            # An error envelope wrapped as a result (H25) carries no result either.
            error = mapping(response.get('error') or mapping(result).get('error'))
            observed = f'{status} {error.get("code", "")} {str(error.get("message", ""))[:120]}'.strip()
            rejected_for = violation(error.get('message')) if status == 'rpc_error' else None
            if 'or_rejected' in probe and rejection(status, response):
                add(topic, True, requirement, f'Rejected: {observed}' + recommended_note(error.get('code'), probe['or_rejected']),
                    role='rejection')
                continue
            if 'depends' in probe and kind == 'same-output' and parity:
                add(topic, True, requirement, f'Rejected for {parity}, as its eth_call twin {probe["reference"]} is: {observed}.',
                    role='rejection')
                continue
            if 'depends' in probe and kind != 'same-output' and rejected_for:
                checks.append({'topic': topic, 'status': 'not_applicable', 'requirement': requirement,
                               'detail': f'Rejected for {rejected_for}, so there is no executed result to judge: {observed}.'})
                continue
            if 'depends' in probe and not (kind == 'same-output' and isinstance(peer_result(probe['reference']), str)):
                checks.append({'topic': topic, 'status': 'blocked', 'requirement': requirement,
                               'detail': f'Depends on {probe["depends"]["topic"]}: {probe["depends"]["reason"]} Observed {observed}.'})
                continue
            add(topic, False, requirement, f'Expected a result; observed {observed}', role='result')
            continue
        if kind == 'withdrawal':
            # H05 owns synthetic rewards. Check all transaction records against
            # both the funded spend and the canonical single-block projections.
            def transactions(value):
                return [r for r in value if mapping(r).get('type') != 'reward'] if isinstance(value, list) else None
            actual = transactions(result)
            detail = first_difference(actual, probe['expected'])
            refs = [transactions(peer_result(n)) for n in probe.get('blocks', [])]
            if not detail and refs:
                if None in refs:
                    checks.append(dict(topic=topic, status='blocked', requirement=requirement,
                                       detail='The single-block comparison is unavailable.'))
                    continue
                if not exact(actual, [rec for records in refs for rec in records]):
                    detail = 'The ordered range differs from its per-block transactions.'
            add(topic, not detail, requirement, detail, role='result')
        elif kind == 'resolved':
            e = envelope(probe.get('index'))
            vm = mapping(e.get('vmTrace'))
            if 'pc' in probe:
                children = [mapping(op).get('sub') for op in sequence(vm.get('ops')) if mapping(op).get('pc') == probe['pc']]
                vm = mapping(children[0]) if len(children) == 1 else {}
            frames = sequence(e.get('trace'))
            ok = (vm.get('code') == probe['code'] and e.get('output') == probe['output'] and frames
                  and bool(mapping(frames[0]).get('error')) == probe.get('failed', False))
            add(topic, ok, requirement, f'Expected {probe["code"]}, observed {str(vm.get("code"))[:100]}, output {str(e.get("output"))[:100]}.')
            if probe.get('failed') or probe['code'] == '0x':
                add('H20', vm.get('ops') == [], 'An empty target or an immediate invalid instruction executes no operations.',
                    f'Observed {len(sequence(vm.get("ops")))} operations.')
            else:
                add('H20', exact([mapping(op).get('pc') for op in sequence(vm.get('ops'))], [0,2,4,5,7,9]),
                    'The delegated return42 implementation executes its six instructions in order.')
        elif kind == 're-included':
            detail = inclusion_difference(method, result, probe['expected'])
            add(topic, not detail, requirement, detail)
        elif kind == 'empty-vm':
            vm = envelope(probe.get('index')).get('vmTrace')
            add(topic, exact(vm, {'code': '0x', 'ops': []}), requirement, f'Got {str(vm)[:160]}')
        elif kind == 'precompile-halt':
            e = envelope(probe.get('index'))
            frames = sequence(e.get('trace'))
            ok = (e.get('output') == '0x' and 'revertReason' not in e and len(frames) == 1
                  and same(mapping(frames[0]), {'traceAddress': [], 'error': '*', 'result': None, 'missing': ['revertReason']}))
            add(topic, ok, requirement, f'Output {e.get("output")}, root {str(frames)[:200]}')
        elif kind == 'call-window':
            e = envelope(probe.get('index'))
            ops = sequence(mapping(e.get('vmTrace')).get('ops'))
            indices = [i for i, o in enumerate(ops) if mapping(o).get('pc') == probe['pc']]
            i = indices[0] if indices else -1
            call = mapping(ops[i]) if i >= 0 else {}
            effect = mapping(call.get('ex'))
            after = mapping(mapping(ops[i+1]).get('ex')) if 0 <= i < len(ops)-1 else {}
            ok = (len(indices) == 1 and 0 <= i < len(ops)-1 and words(effect.get('push')) == [1] and 'mem' in effect
                  and any(exact(effect['mem'], allowed) for allowed in probe['mem'])
                  and exact(call.get('sub'), {'code': '0x', 'ops': []})
                  and mapping(ops[i+1]).get('pc') == probe['pc']+1)
            ok = ok and 'mem' in after and exact(after['mem'], probe['following']) and e.get('output') == probe['output']
            add(topic, ok, requirement, f'Call at pc {probe["pc"]} with mem {effect.get("mem")}, next mem {after.get("mem")}, output {e.get("output")}.')
        elif kind == 'failed-children':
            ops = sequence(mapping(envelope(probe.get('index')).get('vmTrace')).get('ops'))
            calls = [i for i, o in enumerate(ops) if mapping(o).get('pc') == probe['pc']]
            def retained(i):
                if not 0 < i < len(ops)-1:
                    return False
                op = mapping(ops[i])
                before, after = (mapping(mapping(ops[j]).get('ex')).get('used') for j in (i-1, i))
                return (exact(op.get('sub'), {'code': probe['child'], 'ops': []})
                        and words(mapping(op.get('ex')).get('push')) == [0]
                        and type(before) is type(after) is int and before-after == op.get('cost') == probe['cost']
                        and mapping(ops[i+1]).get('pc') == probe['pc']+1)
            add(topic, len(calls) == 2 and all(map(retained, calls)) and mapping(ops[-1]).get('pc') == probe['stop'],
                requirement, f'Expected two calls at pc {probe["pc"]} costing {probe["cost"]} each, then STOP at {probe["stop"]}. '
                f'Got calls at indices {calls}, costs {[ops[i].get("cost") for i in calls]}.')
        elif kind == 'records':
            detail = first_difference(result, probe['expected'])
            depends = [] if topic == 'H23' else page_dependencies(method, case['request'].get('params', []), probe['expected'])
            add(topic, not detail, requirement, detail, depends=depends)
        elif kind == 'outputs':
            expected = probe['expected']
            if method == 'trace_callMany':
                outputs = [mapping(e).get('output') for e in result] if isinstance(result, list) else None
            else:  # A plain read such as eth_getStorageAt returns its word as the result.
                outputs = [mapping(result).get('output') if method.startswith('trace_') else result]
            ok = outputs is not None and len(outputs) == len(expected) and all(
                want is None or isinstance(got, str) and got.lower() == want for got, want in zip(outputs, expected))
            add(topic, ok, requirement, f'Expected {expected}; got {outputs}')
        elif kind == 'same-output':
            reference = peer_result(probe['reference'])
            reference = mapping(reference).get('output') if isinstance(reference, dict) else reference
            if not isinstance(reference, str):
                checks.append({'topic': topic, 'status': 'blocked', 'requirement': requirement,
                               'detail': 'The reference '+probe['reference']+' returned no successful output.'})
                continue
            output = envelope(probe.get('index')).get('output')
            add(topic, output == reference, requirement, f'Reference {reference[:140]}; got {str(output)[:140]}')
        elif kind == 'gas-output-bound':
            reference = peer_result(probe['reference'])
            output = envelope(probe.get('index')).get('output') if method.startswith('trace_') else result
            cap = gas_word(reference)
            if cap is None:
                checks.append({'topic': topic, 'status': 'blocked', 'requirement': requirement,
                               'detail': 'The cap reference '+probe['reference']+' returned no GAS word.'})
                continue
            observed = gas_word(output)
            ok = observed is not None and observed <= cap
            add(topic, ok, requirement, f'Cap GAS word {reference}; got {str(output)[:140]}')
        elif kind == 'same-result':
            # The whole result equals the reference request's, e.g. explicit nulls against omitted members.
            reference = peer_result(probe['reference'])
            if reference is None:
                checks.append({'topic': topic, 'status': 'blocked', 'requirement': requirement,
                               'detail': 'The reference '+probe['reference']+' returned no result.'})
                continue
            add(topic, status == 'result' and result == reference, requirement,
                f'Reference {str(reference)[:140]}; got ' + (str(result)[:140] if status == 'result' else f'{status} {mapping(response.get("error")).get("code")}'))
        elif kind == 'found':
            add(topic, result is not None, requirement, 'Returned null.' if result is None else '')
        elif kind == 'result':
            add(topic, result == probe['expected'], requirement, f'Expected {json.dumps(probe["expected"])}; got {str(result)[:140]}')
        elif kind == 'extra-charge':
            def charge(value, address=probe['address']):
                diff = mapping(value).get('stateDiff')
                delta = balance_delta(mapping(diff.get(address)).get('balance', '=')) if isinstance(diff, dict) else None
                return -delta if delta is not None else None
            reference = charge(peer_result(probe['reference']))
            if reference is None:
                checks.append({'topic': topic, 'status': 'blocked', 'requirement': requirement,
                               'detail': 'The reference '+probe['reference']+' returned no readable balance change.'})
                continue
            got = charge(envelope(probe.get('index')))
            add(topic, got is not None and got - reference == probe['expected'], requirement,
                f'Expected {probe["expected"]} wei beyond the reference charge {reference}; '
                + (f'charged {got}, {got - reference:+} against the reference.' if got is not None else 'no readable balance change was returned.'))
        elif kind in ['frames', 'steps', 'omits-zero']:
            def difference(probe, expected):
                if probe['kind'] == 'frames':
                    return first_difference(envelope(probe.get('index')).get('trace'), expected)
                ops = sequence(mapping(envelope(probe.get('index')).get('vmTrace')).get('ops'))
                return (step_difference if probe['kind'] == 'steps' else omission_difference)(ops, expected)
            if 'alternatives' not in probe:
                detail = difference(probe, probe['expected'])
                add(topic, not detail, requirement, detail)
                continue
            # `alternatives` ({label, expected}) are whole accountings of the response. One of them holds for
            # every probe that offers it: the one the fewest of them differ from, the first listed on a tie.
            offering = [p for p in case['probes'] if 'alternatives' in p]
            differing = lambda label: sum(bool(difference(p, v['expected'])) for p in offering for v in p['alternatives'] if v['label'] == label)
            label = min([v['label'] for v in probe['alternatives']], key=differing)
            detail = difference(probe, next(v['expected'] for v in probe['alternatives'] if v['label'] == label))
            add(topic, not detail, requirement, f'{detail}. The rest of the response follows this accounting: {label}' if detail else label)
        elif kind == 'frame':
            # One frame's fields, where another probe owns whether the frame exists.
            listed = result if method == 'trace_transaction' else envelope(probe.get('index')).get('trace')
            frame = next((f for f in sequence(listed) if isinstance(f, dict) and same(f, probe['select'])), None)
            if frame is None:
                checks.append({'topic': topic, 'status': 'blocked', 'requirement': requirement,
                               'detail': f'No frame matches {probe["select"]}.'})
                continue
            add(topic, same(frame, probe['expected']), requirement, f'Expected {probe["expected"]}; got {frame}')
        elif kind == 'depth':
            # Attempts beyond the call depth limit: under the deepest executed frame, one failed frame per
            # attempt, with an error, no result and no children. With `labels`, only their error labels are
            # judged, and a missing attempt is blocked because the frame probe owns its presence.
            frames = [f for f in sequence(envelope(probe.get('index')).get('trace')) if isinstance(f, dict)]
            path = lambda f: sequence(f.get('traceAddress'))
            executed = [f for f in frames if not f.get('error')]
            deepest = max(executed, key=lambda f: len(path(f)), default=None)
            depth = len(path(deepest)) if deepest else -1
            attempts = [f for f in frames if deepest and path(f)[:-1] == path(deepest)]
            shapes = [(f.get('type'), f.get('error'), f.get('result'), f.get('subtraces')) for f in attempts]
            ok = (depth == probe['depth'] and [f.get('type') for f in attempts] == probe['attempts']
                  and all(f.get('error') and f.get('result') is None and f.get('subtraces') == 0 for f in attempts)
                  and deepest.get('subtraces') == len(attempts))
            if 'labels' in probe:
                if [f.get('type') for f in attempts] != probe['attempts']:
                    checks.append({'topic': topic, 'status': 'blocked', 'requirement': requirement,
                                   'detail': f'No failed attempts {probe["attempts"]} under the deepest executed frame at depth {depth}.'})
                    continue
                add(topic, [f.get('error') for f in attempts] == probe['labels'], requirement,
                    f'Expected labels {probe["labels"]}; got {[f.get("error") for f in attempts]}.')
            else:
                add(topic, ok, requirement, f'Deepest executed frame at depth {depth} with subtraces {deepest.get("subtraces") if deepest else None}; attempts beyond it (type, error, result, subtraces): {shapes}.')
        elif kind == 'gas-bound':
            # A frame spends at most the gas it was given; a larger gasUsed is negative gas wrapped to unsigned.
            frames = [f for f in sequence(envelope(probe.get('index')).get('trace')) if isinstance(f, dict)]
            spent = [(sequence(f.get('traceAddress')), quantity(mapping(f.get('action')).get('gas')), quantity(mapping(f.get('result')).get('gasUsed'))) for f in frames]
            over = [(len(path), gas, used) for path, gas, used in spent if gas is not None and used is not None and used > gas]
            add(topic, bool(frames) and not over, requirement,
                f'{len(over)} of {len(frames)} frames; first at depth {over[0][0]}: gasUsed {over[0][2]} of {over[0][1]} gas.' if over else '')
        elif kind == 'deleted-storage':
            diff = envelope(probe.get('index')).get('stateDiff')
            storage = mapping(mapping(diff).get(probe['address'])).get('storage')
            add(topic, deleted_storage_shape(storage), requirement, f'Expected storage {{}}; got {storage}')
        elif kind == 'account':
            diff = envelope(probe.get('index')).get('stateDiff')
            account = mapping(mapping(diff).get(probe['address']))
            ok = isinstance(diff, dict) and bool(account) and same(account, probe['expected'])
            add(topic, ok, requirement, f'Expected {probe["expected"]}; got {account or diff}')
        elif kind == 'subs':
            ops = sequence(mapping(envelope(probe.get('index')).get('vmTrace')).get('ops'))
            by_pc = {op.get('pc'): op for op in ops if isinstance(op, dict)}
            missing = [pc for pc in probe['null'] + probe['object'] if pc not in by_pc]
            wrong = [pc for pc in probe['null'] if pc in by_pc and by_pc[pc].get('sub') is not None]
            wrong += [pc for pc in probe['object'] if pc in by_pc and not isinstance(by_pc[pc].get('sub'), dict)]
            add(topic, not missing and not wrong, requirement,
                f'Operations missing at pc {missing}; wrong sub at pc {wrong}.' if missing or wrong else '')
        elif kind == 'ex':
            def op_at(path):
                trace, op = envelope(probe.get('index')).get('vmTrace'), None
                for pc in path:
                    op = next((o for o in sequence(mapping(trace).get('ops')) if mapping(o).get('pc') == pc), None)
                    if op is None:
                        return None
                    trace = op.get('sub')
                return op
            ops = {tuple(path): op_at(path) for path in probe['null'] + probe['object']}
            missing = [list(path) for path, op in ops.items() if op is None]
            wrong = [path for path in probe['null'] if ops[tuple(path)] is not None and ops[tuple(path)].get('ex') is not None]
            wrong += [path for path in probe['object'] if ops[tuple(path)] is not None and not isinstance(ops[tuple(path)].get('ex'), dict)]
            add(topic, not missing and not wrong, requirement,
                f'Operations missing at pc path {missing}; wrong ex at pc path {wrong}.' if missing or wrong else '')
        elif kind in ['push', 'store', 'end']:
            vm = mapping(mapping(result).get('vmTrace'))
            ops = vm.get('ops')
            try:
                model = model_steps(case)
            except UnsupportedProgram as exc:
                checks.append({'topic': topic, 'status': 'unassessed', 'requirement': requirement,
                               'detail': 'The bounded VM model cannot establish this program: '+str(exc)})
                continue
            # Only `end` reads past the modelled program; push and store judge every root operation.
            if not isinstance(ops, list) or [mapping(o).get('pc') for o in (ops[:len(model)] if kind == 'end' else ops)] != [o['pc'] for o in model]:
                add(topic, False, requirement, f'Root operations do not follow the modelled pcs {[o["pc"] for o in model]}; got {[mapping(o).get("pc") for o in sequence(ops)]}')
                continue
            if kind == 'end':
                code_size = len(vm.get('code', '0x'))//2-1 if isinstance(vm.get('code'), str) else None
                extra = [mapping(o).get('pc') for o in ops[len(model):]]
                add(topic, not extra, requirement,
                    f'Extra operations after the last instruction at pc {extra}; code size {code_size}.' if extra else '')
                continue
            bad = []
            for got, want in zip(ops, model):
                ex = mapping(mapping(got).get('ex'))
                if kind == 'push' and want['op'].startswith(('PUSH', 'DUP', 'SWAP')) and words(ex.get('push')) != words(want['ex']['push']):
                    bad.append(f'{want["op"]} at pc {want["pc"]}: expected {want["ex"]["push"]}, got {ex.get("push")}')
                if kind == 'store' and (store_words(ex.get('store')) != store_words(want['ex']['store'])
                                        or ex.get('store') is not None and store_words(ex['store']) is None):
                    bad.append(f'{want["op"]} at pc {want["pc"]}: expected {want["ex"]["store"]}, got {ex.get("store")}')
            add(topic, not bad, requirement, '; '.join(bad[:4]))
        else:
            raise ValueError('unknown probe kind: '+kind)
    return checks

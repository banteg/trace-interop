"""Explicit proposed assertions. These are not a client-majority oracle."""
from __future__ import annotations

import json
import re

from .chain_model import resolve_block
from .oracles import anchor, IDENTITY, REVERT_OUTPUT, REVERT_GAS
from .vm_model import DATA, QUANTITY, UnsupportedProgram, encoding_valid, execute

ADDRESS = re.compile(r'0x[0-9a-fA-F]{40}')


def is_extension_request(request):
    return request['method'] == 'trace_rawTransaction' and len(request.get('params', [])) > 2


def mapping(value):
    return value if isinstance(value, dict) else {}


def sequence(value):
    return value if isinstance(value, list) else []


def call_object(call):
    """A simulation call object with its explicit null members omitted (H14), so a null to creates a contract."""
    return {k: v for k, v in mapping(call).items() if v is not None}


def distinct(values):
    """Distinct JSON values in first-seen order; a client's values may be unhashable."""
    return list({json.dumps(v, sort_keys=True): v for v in values}.values())


def state_account(diff, address):
    """An address's stateDiff account, matched by its bytes since a client may checksum (EIP-55) its keys. None when
    absent; several spellings of one address contradict each other and yield their list, which no account check accepts."""
    found = [v for k, v in mapping(diff).items() if isinstance(address, str) and k.lower() == address.lower()]
    return found[0] if len(found) == 1 else found or None


def creation_difference(frame):
    """H10's first difference in a create frame, or '': every creation names its creationMethod, and a successful
    one reports its address, deployed code and gasUsed."""
    where = f'traceAddress {frame.get("traceAddress")}: '
    method = mapping(frame.get('action')).get('creationMethod')
    if method not in ('create', 'create2'):
        return where+f'creationMethod {json.dumps(method)}'
    if 'error' in frame:
        return ''
    value = mapping(frame.get('result'))
    return next((where+f'result.{k} {json.dumps(value.get(k))}' for k, form in [('address', ADDRESS), ('code', DATA), ('gasUsed', QUANTITY)]
                 if not (isinstance(value.get(k), str) and form.fullmatch(value[k]))), '')


def pos_selection(method, params, context):
    """The frozen transactions whose frames a trace_block or trace_filter PoS selection must hold: none for an
    address-filtered or paged filter, and None when no frozen block resolves the selection."""
    if method == 'trace_block':
        return mapping(resolve_block(context, params[0])).get('transactions')
    filt = mapping(params[0])
    if sequence(filt.get('fromAddress')) or sequence(filt.get('toAddress')) or {'after', 'count'} & set(filt):
        return []
    low, high = (mapping(resolve_block(context, filt.get(k))).get('number') for k in ['fromBlock', 'toBlock'])
    if low is None or high is None:
        return None
    return [t for b in sorted(context['_blocks'].values(), key=lambda b: b['number']) if low <= b['number'] <= high for t in b['transactions']]


def pos_check(result, transactions):
    """H05's (status, detail) for the records of a PoS selection. A malformed list or a synthetic reward differs. A list
    without the frames of every selected transaction, or an empty one no frozen block bounds, shows no omitted reward:
    its inventory is another decision's (H02 for blocks, H03/H04/H27 for filters)."""
    if not isinstance(result, list) or not all(isinstance(f, dict) for f in result):
        return 'change_needed', f'Expected a list of frame objects; got {json.dumps(result)[:120]}.'
    rewards = sum(f.get('type') == 'reward' for f in result)
    if rewards:
        return 'change_needed', f'{rewards} reward records.'
    if transactions is None and not result:
        return 'unassessed', 'No frozen block shows whether this empty result omits records.'
    hashes = [str(f.get('transactionHash')).lower() for f in result]
    missing = [t['hash'] for t in transactions or [] if t['hash'] not in hashes]
    if missing:
        return 'blocked', f'No frames for {len(missing)} of the {len(transactions)} selected transactions, first {missing[0]}; the result cannot show that rewards are omitted.'
    return 'matches', ''


def deleted_storage_shape(storage):
    """Deletion wipes every slot, so a deleted account lists none."""
    return storage == {}


# Signed-transaction fixtures and the independent violation each one carries.
RAW_VIOLATIONS = [
    ('raw-nonce-high', 'nonce_high'), ('raw-wrong-chain', 'chain'), ('raw-insufficient-funds', 'funds'),
    ('raw-low-gas', 'intrinsic'), ('raw-below-basefee', 'base_fee'), ('raw-valid-default-block', 'nonce_low'),
    ('nonce below selected state', 'nonce_low'), ('creation nonce below selected state', 'nonce_low'),
    ('nonce above selected state', 'nonce_high'), ('creation nonce above selected state', 'nonce_high'),
    ('wrong chain identity', 'chain'), ('insufficient balance for value alone', 'funds'),
    ('value is affordable but upfront gas plus value is not', 'funds'),
    ('gas limit below 21000 intrinsic gas', 'intrinsic'), ('gas price below selected block base fee', 'base_fee'),
    ('EIP-3607 ordinary-code sender (not delegation)', 'sender')]
# Records whose filter membership follows per-action from/to equivalents (H23), not action.from/to.
SPECIAL_ACTIONS = ('create', 'suicide', 'reward')
VM_OP_MEMBERS = {'pc', 'cost', 'op', 'ex', 'sub'}
# A case that runs from Amsterdam declares `state_gas`: its steps may carry the EIP-8037 state charge.
STATE_GAS_MEMBERS = {False: set(), True: {'stateGasCost'}}
# The draft's failure labels other than "Reverted".
HALT_LABELS = {'Out of gas', 'Bad instruction', 'Bad jump destination', 'Stack underflow', 'Out of stack',
               'Mutable Call In Static Context', 'Built-in failed', 'Out of bounds', 'Contract address collision',
               'Invalid code', 'Nonce overflow', 'Insufficient balance for transfer', 'Max call depth exceeded'}
# Unsigned simulations; H16 defers their fee accounting to H15's policy.
SIMULATIONS = ('trace_call', 'trace_callMany')
# Recommended eth_sendRawTransaction error groups (execution-apis #650); -32003 is the generic fallback.
RAW_CODES = {'nonce_low': 1, 'nonce_high': 2, 'intrinsic': 800, 'priority': 804, 'base_fee': 806, 'funds': 809}
# Violations that are call-object field combinations no transaction can carry (H14), by the fields they combine:
# a gasPrice beside dynamic fee fields, and blob fields without a versioned hash.
FIELD_COMBINATIONS = {'fee_fields': 'fee field', 'blob_hashes': 'blob field'}


# JSON-RPC 2.0 base-protocol errors: parse error, invalid request, method not found and internal error.
# They report a failure of the protocol or server, not a rejection of the request, so they never
# serve as an error the draft requires; any other code does, since the draft only recommends codes.
PROTOCOL_FAILURES = (-32700, -32600, -32601, -32603)


def rejection(status, response):
    """Whether a response is an error that rejects the request, whatever its (recommended) code."""
    return status == 'rpc_error' and mapping(mapping(response).get('error')).get('code') not in PROTOCOL_FAILURES


def recommended_note(code, recommended):
    """A note when an error's code differs from the recommended one. The draft requires the error
    response and recommends its code (H14), so a different code is reported, never a failure."""
    wanted = recommended if isinstance(recommended, list) else [recommended]
    return '' if recommended is None or code in wanted else f' ({" or ".join(map(str, wanted))} recommended)'


def unavailable_state(error):
    """Whether an error reports history or state the client no longer holds: the pruned-history codes, or a
    client's own pruning diagnostic."""
    message = error.get('message') if isinstance(error, dict) else None
    message = message.lower() if isinstance(message, str) else ''
    return isinstance(error, dict) and (error.get('code') in (4444, -32002) or 'prun' in message or 'insufficient changesets to revert' in message)


def violation(message):
    """Classify a validation error message; None when it names no known violation."""
    message = str(message).lower()
    # A gasPrice beside dynamic fee fields is a field combination (H14), whatever fee its message names.
    for kind, pattern in [('fee_fields', r'both gasprice and'),
                          ('blob_hashes', r'(?:missing|without|requires|at least (?:one|1)) blob|blob count'),
                          ('nonce_low', r'nonce too low'), ('nonce_high', r'nonce too high'),
                          ('chain', r'chain ?id'), ('intrinsic', r'intrinsic gas|not enough gas to perform calculation'),
                          ('funds', r'insufficient (?:funds|balance)|exceeds account balance|not enough cash'),
                          ('priority', r'(?:priority|\btip\b).*(?:fee|cap)'),
                          ('base_fee', r'base ?fee'), ('sender', r'\beoa\b|sender (?:0x[0-9a-f]+ )?has deployed code')]:
        if re.search(pattern, message):
            return kind
    # Nimbus reports either nonce order with one message that carries both nonces.
    if (nonces := re.search(r'nonce mismatch\. txnonce=(\d+), accnonce=(\d+)', message)):
        return 'nonce_low' if int(nonces[1]) < int(nonces[2]) else 'nonce_high'
    return None


# The block parameter's position for each method that selects one block.
BLOCK_PARAMETER = {'trace_block': 0, 'trace_replayBlockTransactions': 0, 'trace_call': 2, 'trace_callMany': 1}


def accounting_topic(method):
    """The decision that judges a response's fee accounting: H16 for signed and mined transactions,
    H15 for unsigned simulations, whose policy H16 defers to."""
    return 'H15' if method in SIMULATIONS else 'H16'


def page_dependencies(method, params, records):
    """Decisions a trace_filter page depends on besides its own. An address-filtered page shifts when a
    CREATE, SELFDESTRUCT or reward record in its range matches differently, so a page over such records
    depends on H23's per-action matching."""
    filt = mapping(params[0]) if method == 'trace_filter' and params else {}
    paged = {'after', 'count'} & set(filt)
    filtered = sequence(filt.get('fromAddress')) or sequence(filt.get('toAddress'))
    return ['H23'] if paged and filtered and any(mapping(r).get('type') in SPECIAL_ACTIONS for r in records) else []


def selects_pending(method, params):
    position = BLOCK_PARAMETER.get(method)
    return position is not None and len(params) > position and params[position] == 'pending'


def observed_number(call, output, context):
    """Which block NUMBER a simulated program observed, from the bounded VM model of its code:
    'head', 'next' or 'neither'; None when the model cannot tell them apart."""
    head = mapping(context.get('_environment')).get('NUMBER')
    call = call_object(call)
    data = call.get('data', call.get('input', '0x'))
    code = data if 'to' not in call else mapping(context.get('_codes')).get(str(call['to']).lower())
    if head is None or not isinstance(code, str):
        return None
    try:
        outputs = {label: execute(code, 10_000_000, '0x' if 'to' not in call else data,
                                  {'NUMBER': number, 'FRESH_ACCOUNT': 'to' not in call})[1]
                   for label, number in [('head', head), ('next', head+1)]}
    except (UnsupportedProgram, ValueError):
        return None
    if outputs['head'] == outputs['next']:
        return None
    return next((label for label, value in outputs.items() if value == output), 'neither')


def pending_check(method, params, status, response, result, context, peers=None):
    """H32: a block method or simulation accepts `pending` only with a real pending environment, the
    block after the head; a client without one rejects it (-32602 recommended) rather than substituting latest."""
    requirement = ('Accept pending only with a real pending environment, the block after the head; '
                   'otherwise reject it (-32602 recommended), never evaluating latest instead.')
    head = mapping(context.get('_environment')).get('NUMBER')

    def verdict(value, detail):
        return {'topic': 'H32', 'status': value, 'requirement': requirement, 'detail': detail, 'role': 'rejection'}
    if status == 'rpc_error':
        code = mapping(response.get('error')).get('code')
        return verdict('matches' if rejection(status, response) else 'change_needed', f'RPC error {code}{recommended_note(code, -32602)}.')
    if status != 'result' or head is None:
        return verdict('blocked', f'No block witness: {status}.')
    if method in ['trace_call', 'trace_callMany']:
        if method == 'trace_callMany' and len(sequence(result)) != len(sequence(params[0])):
            return verdict('change_needed', 'A pending simulation needs exactly one reply per call.')
        first = sequence(params[0])[:1] if method == 'trace_callMany' else [[params[0]]]
        call = mapping(sequence(first[0])[0]) if first and sequence(first[0]) else {}
        execution = mapping(result) if method == 'trace_call' else mapping(sequence(result)[0]) if sequence(result) else {}
        if context.get('pending_recipient'):
            requirement = ('A pending simulation executes at head + 1 on the post-state of the pooled transfer, '
                           'or rejects pending when it is unavailable.')
            output = execution.get('output')
            if output == f'0x{head+1:064x}{1:064x}':
                return verdict('matches', f'NUMBER {head+1}, recipient balance 1 wei.') | {'rpc_result': True}
            if output == f'0x{head+1:064x}{0:064x}':
                # A transaction in the pool alone cannot establish that the
                # client's pending block included it at simulation time.
                def included(phase):
                    peer = mapping(mapping(peers).get(phase+'/header'))
                    header = mapping(mapping(peer.get('response')).get('result'))
                    return (peer.get('status') == 'result' and header.get('number') == hex(head+1)
                            and header.get('parentHash') == context['_head']['hash']
                            and header.get('transactions') == [context['pending_transaction']])
                if not all(included(phase) for phase in ('before','after')):
                    return verdict('blocked', f'NUMBER {head+1}, balance zero. Pending headers do not establish inclusion on both sides.')
                return verdict('change_needed', f'NUMBER {head+1} but balance zero. Both pending headers contain the transfer.')
            return verdict('change_needed', f'Expected NUMBER {head+1} and balance 1 wei. Observed {str(output)[:140]}.')
        observed = observed_number(call, execution.get('output'), context)
        if observed is None:
            return verdict('unassessed', 'The bounded VM model cannot show which block number this program observes.')
        return verdict('matches' if observed == 'next' else 'change_needed',
                       {'next': 'Executed in the pending block.', 'head': 'Executed at the head block, as latest.',
                        'neither': 'The output matches neither the head nor the pending block.'}[observed])
    if not isinstance(result, list):
        return verdict('change_needed', f'Expected a list; got {str(result)[:80]}.')
    if not result:
        return verdict('blocked', 'An empty result names no block, so it cannot show a pending environment.')
    # A scenario that pooled a transaction first expects the pending block to hold it.
    pooled = context.get('pending_transaction')
    missing = f' The pooled transaction {pooled} is missing.'
    if method == 'trace_block':
        numbers = sorted(distinct(mapping(f).get('blockNumber') for f in result), key=str)
        absent = pooled is not None and pooled not in [str(mapping(f).get('transactionHash')).lower() for f in result]
        # Records carry the hash of the one block the client built, never a canonical hash such as its parent's.
        hashes = distinct(mapping(f).get('blockHash') for f in result)
        canonical = [h for h in hashes if str(h).lower() in {b.get('hash') for b in mapping(context.get('_blocks')).values()}]
        built = len(hashes) == 1 and isinstance(hashes[0], str) and re.fullmatch('0x[0-9a-fA-F]{64}', hashes[0])
        return verdict('matches' if numbers == [head+1] and built and not canonical and not absent else 'change_needed',
                       f'Records from blocks {numbers} with hashes {hashes}; the head is {head}.'
                       + (f' {canonical[0]} is a canonical block hash.' if canonical else '')+(missing if absent else ''))
    hashes = [mapping(e).get('transactionHash') for e in result]
    if not all(isinstance(h, str) and re.fullmatch('0x[0-9a-fA-F]{64}', h) for h in hashes):
        return verdict('change_needed', f'Expected envelopes with transactionHash strings; got {json.dumps(result)[:80]}.')
    canonical = {t['hash'] for b in mapping(context.get('_blocks')).values() for t in b['transactions']}
    replayed = {h.lower() for h in hashes}
    if len(hashes) != len(replayed):
        return verdict('change_needed', 'Duplicate transaction hash in pending replay.')
    absent = pooled is not None and pooled not in replayed
    return verdict('change_needed' if canonical & replayed or absent else 'matches',
                   f'{len(result)} envelopes, {len(canonical & replayed)} of them canonical transactions.'+(missing if absent else ''))


def embedded_error(response):
    value = mapping(response).get('result')
    return isinstance(value, dict) and value.get('jsonrpc') == '2.0' and 'error' in value


def calltree_frames(method, params, result, context):
    """Each complete frame list of the fixture calltree transaction in a mined-trace result.

    An address-filtered trace_filter can drop the calltree's children, so only an unfiltered
    range is complete; a list without the calltree root does not contain the transaction.
    """
    hashes = {t.get('txhash') for t in sequence(mapping(context.get('txinfo')).get('tx-calltree')) if isinstance(t, dict)}
    if method in ['trace_transaction', 'trace_block'] or (
            method == 'trace_filter' and params and not {'fromAddress', 'toAddress'} & set(mapping(params[0]))):
        lists = [[f for f in sequence(result) if isinstance(f, dict) and f.get('transactionHash') == h] for h in hashes]
    elif method == 'trace_replayTransaction' and params and params[0] in hashes:
        lists = [sequence(mapping(result).get('trace'))]
    elif method == 'trace_replayBlockTransactions':
        lists = [sequence(r.get('trace')) for r in sequence(result) if isinstance(r, dict) and r.get('transactionHash') in hashes]
    else:
        return []
    return [[f for f in frames if isinstance(f, dict)] for frames in lists
            if any(isinstance(f, dict) and f.get('traceAddress') == [] for f in frames)]


def aborted(observation):
    """The status and the count of body bytes that had arrived when the client closed the connection on a
    response it had begun, as the capture's simulator records them; None for any other failed exchange.
    A refused connection, a reply that never began and a timeout show no abort."""
    match = re.search(r'response aborted after status (\d+) and (\d+) body bytes', observation.get('raw_log', ''))
    return match and tuple(map(int, match.groups()))


def inconclusive(observation):
    """Whether a failed exchange shows nothing of the client: a harness fault, or a transport failure
    other than a demonstrated abort. Scoring leaves it unjudged and the capture counts it as a gap."""
    return observation['status'] == 'harness_error' or observation['status'] == 'transport_error' and not aborted(observation)


def evaluate(case, observation, peers, invalid_params=None):
    """Return independently scoped rule checks; absence means no automated assertion."""
    name, request = case['name'], case['request']
    context = case.get('context', {})
    method, params = request['method'], request.get('params', [])
    response = mapping(observation.get('response'))
    result = response.get('result')
    status = observation['status']
    checks = []

    def check(topic, ok, requirement, detail='', **tags):
        # tags: `role` and `depends`, which coverage.isolate and report.assess_runs resolve.
        checks.append({'topic': topic, 'status': 'matches' if ok else 'change_needed',
                       'requirement': requirement, 'detail': detail, **{k: v for k, v in tags.items() if v}})

    def rejected(topic, requirement, recommended, **tags):
        # The draft requires the error response itself; its code is only recommended.
        code = mapping(response.get('error')).get('code')
        note = recommended_note(code, recommended) if status == 'rpc_error' else ''
        check(topic, rejection(status, response), requirement, f'Code {code}{note}.' if note else '', **tags)

    if method.startswith('trace_'):
        if status == 'unsupported':
            checks.append({'topic': 'H01', 'status': 'unsupported', 'requirement': method,
                           'detail': 'Method coverage remains a profile decision.'})
            return checks
        late = 'A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport.'
        if status == 'transport_error' and 'late_failure' in case and aborted(observation):
            check('H25', True, late, 'Aborted the transport after status %d and %d body bytes of the response had arrived. ' % aborted(observation)
                  + case['late_failure'])
        if status in ['harness_error', 'transport_error']:
            return checks
        if status == 'rpc_error' and 'late_failure' in case:
            check('H25', True, late, 'Returned one complete error. '+case['late_failure'])
        if status == 'result' and 'late_failure' in case:
            # Whether the bundle may be accepted is the decision that owns the failure, not this one.
            checks.append({'topic': 'H25', 'status': 'not_applicable', 'requirement': late,
                           'detail': 'Completed the bundle, so no failure occurred after output existed.'})
        if method == 'trace_rawTransaction' or embedded_error(response) or status in ['malformed_json','invalid_envelope']:
            check('H25', status not in ['malformed_json', 'invalid_envelope'] and not embedded_error(response),
                  'Return one complete JSON-RPC response; never wrap an error envelope as a successful result.')
        if status in ['malformed_json', 'invalid_envelope']:
            return checks

    if is_extension_request(request):
        # A case with an H12 state probe (probes.state_check) classifies which state the selector used.
        if not any(p['topic'] == 'H12' for p in case.get('probes', [])):
            if status == 'result':
                detail = 'The third-argument request returned a result; this does not prove which block state was used.'
            elif status == 'rpc_error' and mapping(response.get('error')).get('code') == -32602:
                detail = 'The third-argument request was rejected as invalid params.'
            else:
                detail = 'The third-argument request returned an error; extension support is not established.'
            checks.append({'topic': 'H12', 'status': 'observation', 'extension': True,
                           'requirement': 'Observe the explicit block-selector extension separately from the two-argument baseline.',
                           'detail': detail})
        return checks

    def other(n):
        obs = mapping(peers.get(n))
        return mapping(obs.get('response')).get('result') if obs.get('status') == 'result' else None

    mismatched = []
    def reference(n):
        frames, mismatch = anchor(context, peers, n)
        if mismatch: mismatched.append(f'{n}: {mismatch}')
        return frames

    if selects_pending(method, params):
        checks.append(pending_check(method, params, status, response, result, context, peers))
    if method == 'trace_filter' and params and isinstance(params[0], dict) and 'pending' in (params[0].get('fromBlock'), params[0].get('toBlock')):
        rejected('H32', 'trace_filter range bounds exclude pending, as eth_getLogs does (-32602 recommended).', -32602, role='rejection')
    if invalid_params:
        # The schema-derived check yields to a decision that owns this rejection, such as pending_check
        # for the block methods, whose schema omits pending (coverage.isolate).
        code = mapping(response.get('error')).get('code')
        note = recommended_note(code, -32602) if status == 'rpc_error' else ''
        check('H14', rejection(status, response), 'Malformed input returns an error (-32602 recommended).',
              '; '.join(invalid_params) + (f'. Code {code}{note}.' if note else ''), role='schema')
        if method == 'trace_filter' and params and isinstance(params[0],dict) and 'mode' in params[0]:
            rejected('H03', 'Unknown mode values are rejected (-32602 recommended).', -32602, role='rejection')
        return checks

    if context.get('_chain') == 'h30':
        number_48 = '0x' + f'{48:064x}'
        if name == 'filter-no-bounds':
            head = other('filter-head-only')
            check('H30', status == 'result' and isinstance(result, list) and len(result) == 3
                  and all(isinstance(frame, dict) and frame.get('blockNumber') == 48 for frame in result)
                  and result == head,
                  'Omitting both range bounds selects latest only, as an explicit head-only query does.', role='result')
        if name == 'filter-to-2-implicit-from':
            rejected('H30', 'An omitted fromBlock resolves to latest; an earlier explicit toBlock is a reversed range and is rejected '
                     '(-32602 recommended, as eth_getLogs), not a historical search.', -32602)
        if name in ['call-number-default', 'call-number-latest']:
            check('H31', status == 'result' and mapping(result).get('output') == number_48,
                  'An omitted or explicit latest trace_call block uses the frozen head (NUMBER 48).', role='result')
        if name in ['many-number-default', 'many-number-latest']:
            check('H31', status == 'result' and isinstance(result, list) and len(result) == 1
                  and mapping(result[0]).get('output') == number_48,
                  'trace_callMany accepts an omitted block and uses latest (NUMBER 48).', role='result')
        if name == 'filter-earliest':
            explicit = other('filter-0-to-2')
            check('H32', status == 'result' and isinstance(result, list) and isinstance(explicit, list)
                  and result == explicit,
                  'The earliest tag resolves like explicit block 0 on this fixture.', role='result')
        if name == 'filter-safe':
            check('H32', status == 'result' and isinstance(result, list) and len(result) == 3
                  and all(isinstance(frame, dict) and frame.get('blockNumber') == 48 for frame in result),
                  'The safe tag resolves to the fixture safe head, block 48.', role='result')

    if method == 'trace_get' and len(params) > 1 and isinstance(params[1], list) and all(isinstance(x,str) and re.fullmatch(r'0x(?:0|[1-9a-f][0-9a-f]*)', x) for x in params[1]):
        path = [int(x, 16) for x in params[1]]
        missing = 'missing' in name or '0xffff' in params[1]
        if missing and name != 'get-missing-tx':
            # A missing path within an existing transaction is path selection; a missing transaction is H06's.
            check('H02', status == 'result' and result is None, 'A missing selected frame is null, not an empty collection.')
        elif not missing and not any(p['kind'] == 'result' and p['expected'] is None for p in case.get('probes', [])):
            # A lookup whose probe expects null has no tree to select from: that is H06's as well.
            # The tree is the one traced in the same scenario phase, since a reorg changes it.
            phase = name.rpartition('/')[0]
            tree_name = next((c['name'] for c in context.get('cases', [])
                              if c['request']['method'] == 'trace_transaction' and c['request']['params'] == params[:1]
                              and c['name'].rpartition('/')[0] == phase), 'transaction-tree')
            tree = reference(tree_name)
            tx_frames = [f for f in tree if isinstance(f,dict) and f.get('transactionHash') == params[0]] if isinstance(tree,list) else []
            if tx_frames:
                expected = next((f for f in tx_frames if f.get('traceAddress') == path),None)
                check('H02', status == 'result' and result == expected,
                      f'Return the transaction-tree record at {path}, or null if absent.',
                      'Compared with the same client and transaction; precompile inclusion can shift sibling indexes.', role='result')
            else:
                checks.append({'topic': 'H02', 'status': 'unassessed',
                               'requirement': 'Compare the requested path with the transaction tree.',
                               'detail': 'The reference tree did not establish the independent fixture inventory; path selection was not assessed.'})
    if name in ['transaction-missing','replay-missing','get-missing-tx']:
        check('H06', status == 'result' and result is None, 'Unknown transaction returns null, not an empty collection or RPC error.')
    if method == 'trace_replayTransaction' and isinstance(result, dict):
        got = result.get('transactionHash', 'absent')
        check('H07', got == params[0], 'Individual replay includes its transactionHash.',
              '' if got == params[0] else f'transactionHash {got!r}, expected {params[0]}.')
    if method in ['trace_call','trace_rawTransaction','trace_replayTransaction'] and isinstance(result,dict):
        modes = params[1] if len(params) > 1 else None
        if isinstance(modes,list):
            if 'trace' not in modes: check('H08', result.get('trace') == [], 'Unrequested trace is an empty array.')
            for key in ['vmTrace','stateDiff']:
                if key not in modes: check('H08', key in result and result[key] is None, f'Unrequested {key} is null.')
            check('H08', isinstance(result.get('output'),str) and re.fullmatch(r'0x(?:[0-9a-f]{2})*',result['output']) is not None,
                  'Output remains a byte string under every trace selection.')
    if name in ['state-only-nonempty-output','vm-only-nonempty-output']:
        check('H08', isinstance(result,dict) and result.get('output') == '0x'+f'{42:064x}', 'The return42 contract still returns word 42.', role='result')
    if name in ['empty-types','call-empty-types','call-empty-types-priced']:
        expected = '0x'+f'{42:064x}' if name == 'empty-types' else '0xffee'
        check('H11', status == 'result' and mapping(result).get('output') == expected,
              'An empty trace-type selection executes and preserves the fixture return bytes.',
              'Expected '+expected, role='result')
    if context.get('_chain') in ['precompiles','precompile-values'] and method in ['trace_call','trace_callMany']:
        execution = result
        if 'execution_index' in case:
            index=case['execution_index']
            execution=result[index] if isinstance(result,list) and len(result)>index else None
        frames = [f for f in sequence(mapping(execution).get('trace')) if isinstance(f, dict)]
        root = next((f for f in frames if f.get('traceAddress') == []),None)
        if name.startswith('nested-'):
            value = case['precompile_value'] if 'precompile_value' in case else int(params[0].get('value','0x0'),16)
            children = [f for f in frames if f.get('traceAddress') != []]
            expected = 1 if value else 0
            check('H29', root is not None and root.get('subtraces') == expected and len(children) == expected
                  and (not expected or children[0].get('traceAddress') == [0]),
                  'Omit nested zero-value precompiles; retain nonzero transferred/inherited value and number the emitted tree.')
            if expected:
                child = children[0] if len(children) == 1 else {}
                action = mapping(child.get('action'))
                call_type = name.split('-')[1]
                caller = case.get('funded_creation_address', '0xe3a8b633a20d3bc82cfd6d6cb315dd9784b3ea41')
                success = case.get('expected_call_success', name.endswith('-success'))
                input_bytes = '0x'+f'{0 if success else 42:064x}'+'0'*192
                check('H29', child.get('type') == 'call' and all(action.get(k) == v for k,v in
                      [('from',caller), ('to','0x'+'0'*39+'6'), ('callType',call_type), ('value',hex(value)), ('input',input_bytes)])
                      and (not child.get('error') and mapping(child.get('result')).get('output') == '0x'+'0'*128 if success
                           else isinstance(child.get('error'), str) and bool(child['error'])),
                      'The retained child identifies the fixture precompile call-site, opcode, input, value and execution outcome.')
            check('H24', root is not None and 'error' not in root,
                  'A handled precompile failure must not mark the successful parent as failed.')
            if 'expected_call_success' in case:
                check('H29', mapping(execution).get('output') == '0x'+f'{int(case["expected_call_success"]):064x}',
                      'The constructor returns the precompile call success bit; a funded successful call must return one.')
                if 'funded_creation_address' in case:
                    funding=mapping(result[0]) if isinstance(result,list) and result else {}
                    funding_frames=sequence(funding.get('trace'))
                    funding_root=next((f for f in funding_frames if isinstance(f,dict) and f.get('traceAddress')==[]),{})
                    target=case['funded_creation_address']
                    created=mapping(mapping(root).get('result')).get('address')
                    code_change=mapping(state_account(mapping(execution).get('stateDiff'), target)).get('code')
                    installed=mapping(mapping(code_change).get('*')).get('to', mapping(code_change).get('+'))
                    creation_verified=created == target if created is not None else installed == mapping(execution).get('output') and isinstance(installed,str)
                    check('H29', creation_verified and 'error' not in funding_root and mapping(funding_root.get('action')).get('to') == case['funded_creation_address']
                          and mapping(funding_root.get('action')).get('value') == '0x1',
                          'The preceding simulated transfer funds the actual zero-value creation address with one wei.')
        else:
            check('H29', len(frames) == 1 and root is not None, 'Retain the root precompile frame, even with zero value.')
            if name == 'root-failed':
                check('H09', root is not None and bool(root.get('error')),
                      'A failed root precompile reports its own execution error.')
    for frames in calltree_frames(method, params, result, context):
        check('H29', not any(mapping(f.get('action')).get('to') == IDENTITY for f in frames),
              'Mined traces follow the same frame policy as simulations: omit the calltree’s nested zero-value identity call.',
              ', '.join(f'frame {f.get("traceAddress")} calls the identity precompile' for f in frames if mapping(f.get('action')).get('to') == IDENTITY))
    if name == 'call-identity':
        frames = [f for f in sequence(mapping(result).get('trace')) if isinstance(f, dict)]
        check('H22', bool(frames) and mapping(frames[0].get('result')).get('output') == params[0].get('data', params[0].get('input','0x')),
              'The identity precompile call frame preserves its input as return bytes.', role='result')
    if name == 'call-siblings-revert-ok':
        frames = [f for f in sequence(mapping(result).get('trace')) if isinstance(f, dict)]
        good = next((f for f in frames if f.get('traceAddress') == [1]),None)
        check('H24', good is not None and 'error' not in good and mapping(good.get('result')).get('output') == '0x'+f'{42:064x}',
              'The successful second sibling retains its output and has no error.', role='result')
    if name in ['constructor','call-constructor','call-constructor-priced'] and isinstance(result,dict) and result.get('vmTrace') is not None:
        check('H19', mapping(result['vmTrace']).get('code') == params[0].get('data',params[0].get('input','0x')), 'Creation vmTrace.code is executing initcode.')
    if method == 'trace_call' and isinstance(result,dict):
        raw_frames = result.get('trace', [])
        if not isinstance(raw_frames, list) or any(not isinstance(f, dict) for f in raw_frames):
            check('H08', False, 'The execution trace is an array of frame objects.')
        creations = [f for f in sequence(raw_frames) if isinstance(f, dict) and f.get('type') == 'create']
        for frame in creations:
            detail = creation_difference(frame)
            check('H10', not detail, 'Every creation names its creationMethod; a successful one uses address, code and gasUsed.', detail)
        modes = params[1] if len(params) > 1 else []
        if not creations and isinstance(modes, list) and 'trace' in modes and mapping(params[0]).get('to') is None:
            check('H10', False, 'A creation call’s requested trace contains its CREATE frame.')
    if name == 'call-mcopy' and isinstance(result,dict):
        vm = mapping(result.get('vmTrace'))
        op = next((o for o in sequence(vm.get('ops')) if isinstance(o, dict) and o.get('pc') == 11),{})
        check('H20', mapping(op.get('ex')).get('mem') == {'off':32,'data':'0x'+f'{42:064x}'}, 'MCOPY reports its same-step write of word 42 at offset 32.')
    if isinstance(result,dict) and result.get('vmTrace'):
        stack = [(result['vmTrace'], 'root')]
        invalid = []  # each offending step, named by its pc path from the root
        while stack:
            vm, where = stack.pop(0)
            if not isinstance(vm, dict) or not isinstance(vm.get('ops'), list):
                invalid.append(f'{where}: no ops list')
                continue
            for op in vm['ops']:
                if not isinstance(op, dict):
                    invalid.append(f'{where}: step {op!r}')
                    continue
                if not encoding_valid(op.get('ex')):
                    invalid.append(f'{where} pc {op.get("pc")}: ex {json.dumps(op.get("ex"))[:200]}')
                if not isinstance(op.get('op'), str) or set(op) - VM_OP_MEMBERS - STATE_GAS_MEMBERS[bool(case.get('state_gas'))]:
                    invalid.append(f'{where} pc {op.get("pc")}: members {sorted(op)}')
                if op.get('sub') is not None: stack.append((op['sub'], f'{where} pc {op.get("pc")} sub'))
        check('H21', not invalid, 'Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth.',
              f'First at {invalid[0]} ({len(invalid)} in total).' if invalid else '')
    if method == 'trace_filter' and params and isinstance(params[0],dict):
        filt = params[0]
        filter_cases = ['filter-both','filter-from','filter-to','filter-empty','filter-all',
                        'filter-from-null','filter-to-null','filter-both-null',
                        'filter-from-empty-to-set','filter-to-empty-from-set','filter-created-to',
                        'filter-creator-from','filter-suicide-from','filter-suicide-beneficiary',
                        'filter-from-only-intersection','filter-to-only-intersection',
                        'filter-from-only-union','filter-to-only-union',
                        'filter-intersection','filter-union']
        if name in filter_cases:
            def address(value):
                return value.lower() if isinstance(value, str) else None
            def matches(frame):
                action=mapping(mapping(frame).get('action')); kind=mapping(frame).get('type')
                frm=action.get('from'); to=action.get('to')
                # A failed CREATE has no recipient, even if a client reports its would-be address.
                if kind=='create': to=None if 'error' in frame else mapping(frame.get('result')).get('address')
                if kind=='suicide': frm,to=action.get('address'),action.get('refundAddress')
                if kind=='reward': frm,to=None,action.get('author')
                senders=[address(v) for v in sequence(filt.get('fromAddress'))]
                recipients=[address(v) for v in sequence(filt.get('toAddress'))]
                sides=[s for s,values in [(address(frm) in senders, senders), (address(to) in recipients, recipients)] if values]
                return any(sides) if filt.get('mode') == 'union' and sides else all(sides)
            baseline = reference('block-tree')
            if not isinstance(baseline, list): baseline = reference('block-2')
            topic='H23' if any(t in name for t in ['created','creator','suicide']) else 'H04' if any(t in name for t in ['empty','null']) else 'H03'
            if isinstance(baseline,list) and all(isinstance(f,dict) for f in baseline):
                expected=[f for f in baseline if matches(f)]
                identity=lambda f:(mapping(f).get('transactionHash'),mapping(f).get('traceAddress'),mapping(f).get('type'),mapping(f).get('action'))
                listed=isinstance(result,list) and all(isinstance(f,dict) for f in result)
                requirement='Compare address bytes: OR within each list, AND across lists by default and OR under mode union; missing/null/empty lists are unrestricted.'
                if topic == 'H23':
                    check(topic, listed and [identity(f) for f in result] == [identity(f) for f in expected],
                          requirement, f'Expected {len(expected)} records from this client\'s block trace.')
                else:
                    # A CREATE, SELFDESTRUCT or reward record matches by its own from/to equivalents (H23), so
                    # this case's list semantics are judged on the ordinary records and H23 on the rest.
                    special=lambda f:mapping(f).get('type') in SPECIAL_ACTIONS
                    ordinary=lambda frames:[identity(f) for f in frames if not special(f)]
                    ok=listed and ordinary(result) == ordinary(expected)
                    check(topic, ok, requirement,
                          f'Expected {sum(not special(f) for f in expected)} ordinary records from this client\'s block trace.')
                    actions=[identity(f) for f in expected if special(f)]
                    got=[identity(f) for f in result if special(f)] if listed else []
                    if actions or got:
                        requirement='A CREATE, SELFDESTRUCT or reward record matches the lists by its own from/to equivalents.'
                        if ok:
                            check('H23', got == actions, requirement, f'Expected {len(actions)} such records from this client\'s block trace; got {len(got)}.')
                        else:
                            checks.append({'topic': 'H23', 'status': 'blocked', 'requirement': requirement,
                                           'detail': f'The {topic} list semantics differ, so the special-action records cannot be judged separately.'})
            else:
                checks.append({'topic': topic, 'status': 'unassessed', 'requirement': 'Compare filtering with the block trace.',
                               'detail': 'The reference block trace did not establish the independent fixture inventory.'})
    if name == 'filter-two-blocks':
        a,b=reference('block-2'),reference('block-3')
        if isinstance(a,list) and isinstance(b,list):
            check('H27', result == a+b, 'Range traces equal concatenated per-block traces in canonical order.', role='result')
    if name == 'filter-two-blocks' and not any(c['topic']=='H27' for c in checks):
        checks.append({'topic':'H27','status':'unassessed','requirement':'Compare anchored per-block traces.', 'detail':'Independent reference inventory unavailable.'})
    # H15 deliberately submits invalid and blob-default requests, and optional extensions a server may reject.
    # An RPC rejection there must not become a spurious sequential-envelope failure, and
    # a case whose probe requires a rejection has no envelopes to count. A state probe judges the
    # selector, so a rejected selector is its finding alone.
    rejects = any(p['kind'] == 'error' for p in case.get('probes', []))
    optional = selects_pending(method, params) or any('or_rejected' in p or p['kind'] == 'state' for p in case.get('probes', []))
    if (method == 'trace_callMany' and context.get('_chain') != 'h30' and params and isinstance(params[0], list)
            and not rejects and (not (case.get('fee_policy') or optional) or status == 'result')):
        check('H16', status == 'result' and isinstance(result,list) and len(result) == len(params[0])
              and all(isinstance(r,dict) and isinstance(r.get('output'),str) and isinstance(r.get('trace'),list) for r in sequence(result)),
              'Return one execution envelope per input call, in order.', role='result')
    probe = name.rsplit('/',1)[-1]
    if probe == 'many-storage-write-read':
        check('H16', isinstance(result,list) and [mapping(r).get('output') for r in result] == ['0x'+f'{42:064x}']*2,
              'The second call reads the first call’s simulated write.', role='result')
    if probe == 'many-storage-write-revert-read':
        check('H16', isinstance(result,list) and [mapping(r).get('output') for r in result] == ['0x'+f'{42:064x}','0x','0x'+f'{42:064x}'], 'Sequential calls retain prior writes and roll back reverted writes.', role='result')
    if probe in ['many-storage-write-read','many-storage-write-revert-read']:
        # Both storage probes use nonce 133 at the frozen chain-a head. No gas
        # accounting policy is inferred: only nonce progression and storage are checked.
        sender, target = params[0][0][0]['from'], params[0][0][0]['to']
        slot, value = '0x'+'00'*32, '0x'+f'{42:064x}'
        diffs = [mapping(r).get('stateDiff') for r in sequence(result)]
        valid = len(diffs) == len(params[0]) and all(isinstance(d,dict) for d in diffs)
        nonce = context.get('nonce')
        check('H16', valid and isinstance(nonce,int) and all(
            mapping(state_account(d, sender)).get('nonce') == {'*':{'from':hex(nonce+i),'to':hex(nonce+i+1)}}
            for i,d in enumerate(diffs)), 'Each call reports its own sender nonce transition, including a reverted call.', role='result')
        storage = [mapping(state_account(d, target)).get('storage',{}) for d in diffs]
        # The target account exists at both endpoints, so its slots change with '*'
        # even from zero, as in Parity and every native client; slots never use '='.
        first = storage[0] if storage else None
        check('H16', valid and first == {slot:{'*':{'from':slot,'to':value}}}
              and all(s == {} for s in storage[1:]),
              'Only the first call writes slot zero; reverted writes and later reads add no storage transition.', role='result')
    if context.get('_chain') == 'callmany-isolation' and case.get('isolation_after'):
        before, simulation = case['isolation_before'], case['isolation_after']
        phases = context.get('_scenario_phases')
        ordered = phases == context.get('scenario_phases') and isinstance(phases,list)
        phases_needed = [n.split('/')[0] for n in [before,simulation,name]]
        ordered = ordered and all(p in phases for p in phases_needed)
        ordered = ordered and phases.index(phases_needed[0]) < phases.index(phases_needed[1]) < phases.index(phases_needed[2])
        word42 = '0x'+f'{42:064x}'
        executions = other(simulation)
        ran = isinstance(executions,list) and len(executions) == (3 if 'revert' in simulation else 2)
        # The write must actually have executed; an unsupported/error response
        # followed by an unchanged slot cannot establish simulation isolation.
        ran = ran and all(isinstance(r,dict) for r in executions) and executions[0].get('output') == word42 and executions[-1].get('output') == word42
        if ordered and other(before) == '0x'+'00'*32 and ran:
            check('H16', status == 'result' and result == '0x'+'00'*32,
                  'Canonical storage remains unchanged after the ordered multi-call simulation.', role='result')
        else:
            checks.append({'topic':'H16','status':'unassessed',
                           'requirement':'Check canonical storage after the ordered simulation.',
                           'detail':'Ordered capture, initial zero slot or successful simulated write/read not established.'})
    if name in ['get-path-wrong-type','call-wrong-type','call-unknown-mode','call-scalar-mode','raw-invalid']:
        rejected('H14', 'Malformed input returns an error (-32602 recommended).', -32602)
    expected_violation = next((kind for label, kind in RAW_VIOLATIONS
                               if name == label or name.startswith(label+'-') or case.get('reason') == label), None)
    if method == 'trace_rawTransaction' and expected_violation:
        requirement = 'Reject a signed transaction that fails execution validity at the selected state before EVM execution, for its own violation.'
        reason = case.get('reason') or 'Known invalid signed-transaction fixture; validation is separate from local transaction-pool policy.'
        error = mapping(response.get('error'))
        observed = violation(error.get('message'))
        if status != 'rpc_error':
            check('H13', False, requirement, reason)
        elif observed is None or not rejection(status, response):
            checks.append({'topic': 'H13', 'status': 'blocked', 'requirement': requirement,
                           'detail': f'The error does not identify a validation failure: {error.get("code")} '+str(error.get('message'))[:120]})
        else:
            # The eth_sendRawTransaction error group, or -32003, is recommended, not required.
            codes = ([RAW_CODES[expected_violation]] if expected_violation in RAW_CODES else []) + [-32003]
            check('H13', observed == expected_violation, requirement,
                  f'Expected {expected_violation}; the error identifies {observed}; code {error.get("code")}'
                  f'{recommended_note(error.get("code"), codes)}. {reason}')
    if method == 'trace_rawTransaction' and case.get('validation') == 'execute':
        check('H13', status == 'result' and mapping(result).get('output') == case['expected_output'] and not embedded_error(response),
              'The valid signed control executes and returns the marker or constructor ADDRESS bytes under every selection.')
        modes = params[1] if isinstance(params[1], list) else []
        if 'stateDiff' in modes:
            diff = mapping(result).get('stateDiff')
            check('H13', isinstance(diff, dict) and bool(diff), 'Requested stateDiff records the signed execution state changes.')
            if case.get('expected_execution_error'):
                marker = state_account(diff, case['marker'])
                check('H13', marker is None or isinstance(marker, dict) and marker.get('storage', {}) == {},
                      'The first-opcode out-of-gas control cannot commit a marker storage write.')
            else:
                if 'signed_create_address' in case:
                    account = mapping(state_account(diff, case['signed_create_address']))
                    code = mapping(account.get('code'))
                    ok = code.get('+', mapping(code.get('*')).get('to')) == case['expected_output']
                    requirement = 'Creation stateDiff installs the constructor ADDRESS bytes at the signed creation address.'
                else:
                    slot = mapping(mapping(state_account(diff, case['marker'])).get('storage')).get('0x'+'0'*64)
                    ok = mapping(slot).get('*') == {'from':'0x'+'0'*64, 'to':'0x'+f'{42:064x}'} or mapping(slot).get('+') == '0x'+f'{42:064x}'
                    requirement = 'Marker stateDiff records slot zero changing from zero to word 42.'
                check('H13', ok, requirement)
        if 'vmTrace' in modes:
            vm = mapping(mapping(result).get('vmTrace'))
            code = '0x3060005260206000f3' if 'signed_create_address' in case else '0x602a600055602a60005260206000f3'
            expected_pcs = [0] if case.get('expected_execution_error') else [0,1,3,4,6,8] if 'signed_create_address' in case else [0,2,4,5,7,9,10,12,14]
            pcs = [mapping(op).get('pc') for op in sequence(vm.get('ops'))]
            # What vmTrace holds is not a validation property: its bytecode is H19's, its operations H20's.
            check('H19', vm.get('code') == code, 'Requested vmTrace holds the executing fixture bytecode.',
                  f'Expected {code}; got {vm.get("code")}.')
            check('H20', pcs == expected_pcs, 'Requested vmTrace lists every operation that began executing, in order.',
                  f'Expected pcs {expected_pcs}; got {pcs}.')
        if isinstance(params[1], list) and 'trace' in params[1]:
            trace = sequence(mapping(result).get('trace'))
            root = next((f for f in trace if isinstance(f, dict) and f.get('traceAddress') == []), {})
            root_ok = bool(root) and 'error' not in root and isinstance(root.get('result'), dict)
            if case.get('expected_execution_error'):
                root_ok = bool(root) and isinstance(root.get('error'), str) and bool(root['error'])
            check('H13', root_ok, 'The valid signed control reports its expected execution success or halt in a root frame.')
            if 'signed_create_address' in case:
                check('H13', str(mapping(root.get('result')).get('address', '')).lower() == case['signed_create_address'].lower(),
                      'Valid creation uses the address derived from the matching signed and state nonce.')

    if name.startswith('missing-block-') and method == 'trace_filter':
        rejected('H06', 'A range bound beyond the head returns an error (-32602 recommended), as eth_getLogs does; never a clamped or partial result.', -32602)
    elif name.startswith('missing-block-'):
        # The one required code: fixtures compare it exactly.
        code = mapping(response.get('error')).get('code') if status == 'rpc_error' else None
        check('H06', code == -32001, 'An unknown selected block returns an error with code -32001, never null or a result.',
              '' if code == -32001 else f'Code {code}.' if status == 'rpc_error' else f'Status {status}.')
    if name == 'call-unknown-field':
        check('H14', status == 'result' and mapping(result).get('output') == '0x'+f'{42:064x}',
              'Unknown call-object fields are ignored without changing execution output.')

    if method == 'trace_block' and isinstance(result,list):
        block=params[0]
        headers=context.get('headers',[])
        header=next((h for h in headers if h.get('number')==block),None)
        if header is None and context.get('_chain')=='initial':
            header={'difficulty':'0x0'}
        if header and int(header.get('difficulty','0x1'),16)==0:
            verdict, detail = pos_check(result, pos_selection(method, params, context))
            checks.append({'topic': 'H05', 'status': verdict, 'requirement': 'A PoS block has no synthetic PoW reward records.', 'detail': detail})
    envelopes = [result] if isinstance(result, dict) else sequence(result) if method in ['trace_callMany', 'trace_replayBlockTransactions'] else []
    frame_values = [mapping(e).get('trace', []) for e in envelopes]
    if method in ['trace_block', 'trace_transaction', 'trace_filter']:
        frame_values = [result] if isinstance(result, list) else []
    elif method == 'trace_get' and isinstance(result, dict):
        frame_values = [[result]]
    frames = [f for values in frame_values for f in sequence(values) if isinstance(f, dict)]
    failed = [f for f in frames if 'error' in f]
    def first(frames, ok):
        bad = next((f for f in frames if not ok(f)), None)
        if bad is None:
            return ''
        result_text = json.dumps(bad['result'])[:200] if 'result' in bad else 'omitted'
        return f'First at traceAddress {bad.get("traceAddress")}: error {bad.get("error")!r}, result {result_text}.'
    if failed:
        # An unrecognized label could be a mislabeled revert, so only the specified halt labels pin result null.
        detail = first(failed, lambda f: isinstance(f['error'], str) and bool(f['error'])
                       and ('result' in f and f['result'] is None if f['error'] in HALT_LABELS
                            else f.get('result') is None or isinstance(f['result'], dict)))
        check('H09', not detail, 'Failed frames have an error string; an exceptional halt carries result null.', detail)
        reverted = [f for f in failed if f['error'] == 'Reverted']
        if reverted:
            detail = first(reverted, lambda f: isinstance(f.get('result'), dict) and {'gasUsed', 'output'} <= set(f['result'])
                           and not {'address', 'code'} & set(f['result']))
            check('H09', not detail, 'A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code.', detail)
    special = [f for f in frames if f.get('type') in ('reward', 'suicide')]
    if special:
        detail = first(special, lambda f: 'result' in f and f['result'] is None)
        check('H09', not detail, 'Reward and SELFDESTRUCT records carry result null.', detail)
    if method in ['trace_block', 'trace_filter'] and isinstance(result, list):
        rewards = [f for f in result if isinstance(f, dict) and f.get('type') == 'reward']
        detail = first(rewards, lambda f: all(k in f and f[k] is None for k in ('transactionHash', 'transactionPosition')))
        if rewards:
            check('H05', not detail, 'Reward records carry null transactionHash and transactionPosition.', detail, metadata=True)
    # Identify known REVERT paths from the fixture, never from implementation-specific error text.
    revert_path = [] if name == 'transaction-revert' or name.startswith('replay-revert-') else [0] if name == 'call-siblings-revert-ok' else [1] if name == 'call-siblings-ok-revert' else None
    trace_selected = method in ['trace_transaction','trace_block','trace_filter','trace_get'] or (len(params)>1 and isinstance(params[1],list) and 'trace' in params[1])
    if revert_path is not None and trace_selected and status == 'result':
        reverted = next((f for f in frames if f.get('traceAddress') == revert_path), None)
        value = mapping(mapping(reverted).get('result'))
        expected_output, expected_gas = ('0x', '0x6') if name.startswith('call-siblings-') else (REVERT_OUTPUT, REVERT_GAS)
        check('H09', reverted is not None and isinstance(reverted.get('error'), str)
              and bool(reverted['error']) and value.get('output') == expected_output and value.get('gasUsed') == expected_gas,
              'The fixture REVERT frame preserves its exact return bytes and opcode gas, regardless of error wording.',
              f'Expected output {expected_output}, gasUsed {expected_gas}; derived from frozen bytecode.')
    calls = params[:1] if method == 'trace_call' else [p[0] for p in params[0] if isinstance(p,list) and p] if method == 'trace_callMany' and params and isinstance(params[0],list) else []
    # A case that requires a rejection (an error probe) is judged by that probe's decision, not as an accepted call.
    if (not case.get('fee_policy') and not any(p['kind'] == 'error' for p in case.get('probes', []))
            and any(mapping(call).get('gasPrice') == '0x0' for call in calls)):
        ok = status == 'result' and not embedded_error(response) and (isinstance(result,dict) if method == 'trace_call' else isinstance(result,list) and len(result) == len(calls))
        check('H15', ok, 'Explicit zero-fee unsigned execution is accepted; fee environment and accounting are checked separately.')
    contracts=context.get('contracts',{})
    if name=='prefunded-empty' and isinstance(result,dict):
        change=state_account(result.get('stateDiff'), params[0]['to'])
        check('H17', mapping(change).get('code')=='=' and mapping(change).get('nonce')=='=', 'An existing prefunded account does not acquire creation markers for empty code or zero nonce.')
    if name in ['auth-set','auth-replace','auth-clear','auth-set-revert'] and contracts:
        authority='undelegated' if name in ['auth-set','auth-set-revert'] else 'delegated'
        destination={'auth-set':'return42','auth-replace':'revert','auth-set-revert':'revert'}.get(name)
        before='0x'+contracts[authority]['code'];after='0xef0100'+contracts[destination]['address'][2:] if destination else '0x'
        change=state_account(result.get('stateDiff'), contracts[authority]['address']) if isinstance(result,dict) else {}
        change = mapping(change).get('code') if isinstance(result,dict) else None
        check('H18', change=={'*':{'from':before,'to':after}}, 'EIP-7702 reports the actual delegation-code transition, including clear and changes surviving execution revert.')
    if name in ['destroy-trace-55','destroy-trace-56']:
        change=mapping(state_account(result.get('stateDiff'), params[0]['to'])) if isinstance(result,dict) else {}
        before_cancun=name.endswith('55')
        requirement='Report the exact deleted balance, code and nonce and storage {} before Cancun. Preserve an existing account after EIP-6780.'
        # This fixture account has genesis code 0x611008ff, nonce zero and no storage;
        # it is untouched by the mined fixture transactions.
        balance=mapping(mapping(context.get('_alloc')).get(params[0]['to'].lower())).get('balance')
        if before_cancun and balance is None:
            checks.append({'topic':'H26','status':'unassessed','requirement':requirement,
                           'detail':'The frozen genesis allocation does not give the deleted account’s balance.'})
        else:
            check('H26', (change.get('code') == {'-':'0x611008ff'}
                and change.get('nonce') == {'-':'0x0'}
                and change.get('balance') == {'-':hex(int(balance,16))}
                and deleted_storage_shape(change.get('storage'))) if before_cancun else change.get('code')=='=' and change.get('nonce')=='=',
                requirement)
    diffs = [mapping(e).get('stateDiff') for e in ([result] if isinstance(result, dict) else sequence(result)
                                                   if method in ['trace_callMany', 'trace_replayBlockTransactions'] else [])]
    deleted = [(address, account) for diff in diffs for address, account in mapping(diff).items()
               if any(isinstance(mapping(account).get(k), dict) and '-' in account[k] for k in ['balance', 'nonce', 'code'])]
    if deleted:
        check('H26', all(deleted_storage_shape(mapping(account).get('storage')) for _, account in deleted),
              'A deleted account reports storage {}; account deletion wipes every slot.',
              '; '.join(address for address, account in deleted if not deleted_storage_shape(mapping(account).get('storage')))[:200])
    if name.startswith('filter-across-'):
        boundary=int(name.rsplit('-',1)[1]); a,b=reference('block-'+str(boundary-1)),reference('block-'+str(boundary))
        if isinstance(a,list) and isinstance(b,list):check('H27', result==a+b, 'A fork-crossing range equals the corresponding per-block traces.', role='result')
    if name.startswith('filter-') and name.removeprefix('filter-').isdigit():
        block=reference('block-'+name.removeprefix('filter-'))
        if isinstance(block,list):check('H27', result==block, 'A single-block filter agrees with trace_block at the same fork.', role='result')
    if (name.startswith('filter-across-') or name.removeprefix('filter-').isdigit()) and not any(c['topic']=='H27' for c in checks):
        checks.append({'topic':'H27','status':'unassessed','requirement':'Compare anchored per-block traces.', 'detail':'Independent reference inventory unavailable.'})
    if name.startswith('system-beacon-'):
        _,_,block,slot=name.split('-'); headers=context.get('headers',[])
        h=next((h for h in headers if h.get('number')=='0x38'),None)
        if h:
            expected='0x'+('0'*64 if int(block)<56 else f'{560:064x}' if slot=='560' else h['parentBeaconBlockRoot'][2:])
            check('H28', status=='result' and result==expected, 'Historical beacon-root storage excludes the following block system update.', role='result')
    if name in ['beacon-call-55','beacon-call-56']:
        h=next((h for h in context.get('headers',[]) if h.get('number')=='0x38'),None)
        if h:check('H28', isinstance(result,dict) and result.get('output')==('0x' if name.endswith('55') else h['parentBeaconBlockRoot']), 'Historical trace_call uses only system changes through the selected block.', role='result')
    if context.get('_chain') in ('pruned','pruned-long') and method.startswith('trace_') and name.startswith('old-'):
        rejected('H06', 'Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.', 4444)
    # A reference that contradicts its anchored fixture actions is a client
    # difference, not an unestablished inventory.
    for c in checks:
        if c['status'] == 'unassessed' and mismatched:
            c.update(status='change_needed', detail='Reference frames contradict the fixture: '+'; '.join(mismatched))
    return checks

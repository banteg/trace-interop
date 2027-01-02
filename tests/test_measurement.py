"""Regressions for independent setup, response shape and semantic assessment."""
import copy
import json
import unittest
from pathlib import Path

from trace_interop.isolation import isolate
from trace_interop.rules import evaluate
from trace_interop.presentation import outcome

ROOT = Path(__file__).resolve().parents[1]


def assess(name, result, method='trace_call', params=None, peers=None, context=None):
    return evaluate({'name': name, 'context':context or {}, 'request': {'method': method, 'params': params or [{}, ['trace']]}},
                    {'status': 'result', 'response': {'result': result}}, peers or {})


def reference_context(frames):
    return {'cases':[{'name':'block-tree','request':{'method':'trace_block','params':['0x2']}}],
            'txinfo':{'tx-transfer-legacy':[{'txhash':f['transactionHash'],'sender':f['action']['from'],'block':'0x2'} for f in frames]}}


class RuleSafetyTests(unittest.TestCase):
    def test_signed_invalid_cases_require_rejection_under_each_selection(self):
        for name, message, group in [('raw-nonce-high', 'nonce too high', 2), ('raw-valid-default-block', 'nonce too low', 1),
                                     ('raw-wrong-chain', 'invalid chain id for signer', None),
                                     ('raw-insufficient-funds', 'insufficient funds for gas * price + value', 809),
                                     ('raw-low-gas', 'intrinsic gas too low', 800),
                                     ('raw-below-basefee', 'max fee per gas less than block base fee', 806)]:
            for selection in [['trace'], ['stateDiff'], ['vmTrace'], ['trace', 'stateDiff', 'vmTrace']]:
                case = {'name': name, 'request': {'method': 'trace_rawTransaction', 'params': ['0x01', selection]}}
                # The violation decides; the error group or -32003 is only recommended, so -32000 matches too.
                for code in [-32003, -32000] + ([group] if group else []):
                    observation = {'status': 'rpc_error', 'response': {'error': {'code': code, 'message': message}}}
                    checks = [c for c in evaluate(case, observation, {}) if c['topic'] == 'H13']
                    self.assertEqual([c['status'] for c in checks], ['matches'])
                    self.assertEqual('recommended' in checks[0]['detail'], code == -32000)
                checks = assess(name, {'output': '0x', 'trace': []}, 'trace_rawTransaction', case['request']['params'])
                self.assertEqual([c['status'] for c in checks if c['topic'] == 'H13'], ['change_needed'])

    def test_signed_rejection_must_name_its_own_violation(self):
        case = {'name': 'raw-nonce-high', 'request': {'method': 'trace_rawTransaction', 'params': ['0x01', ['trace']]}}
        for message, statuses in [('intrinsic gas too low', ['change_needed']),
                                  ('internal error', ['blocked'])]:
            observation = {'status': 'rpc_error', 'response': {'error': {'code': -32003, 'message': message}}}
            self.assertEqual([c['status'] for c in evaluate(case, observation, {}) if c['topic'] == 'H13'], statuses)
        # Another violation's error group is only noted: the recommended group for nonce too high is 2.
        observation = {'status': 'rpc_error', 'response': {'error': {'code': 1, 'message': 'nonce too high'}}}
        checks = [c for c in evaluate(case, observation, {}) if c['topic'] == 'H13']
        self.assertEqual([c['status'] for c in checks], ['matches'])
        self.assertIn('(2 or -32003 recommended)', checks[0]['detail'])

    def test_nimbus_rejection_wordings_name_their_violation(self):
        from trace_interop.rules import violation
        for message, kind in [('invalid tx: account nonce mismatch. txNonce=9, accNonce=10', 'nonce_low'),
                              ('invalid tx: account nonce mismatch. txNonce=134, accNonce=133', 'nonce_high'),
                              ('invalid tx: not enough cash for gas. avail=0, require=42000000000000', 'funds'),
                              ('invalid tx: not enough cash to send. avail=1000000000000000000, availMinusGas=999923437499900000, require=10000000000000', 'funds'),
                              ('invalid tx: not enough gas to perform calculation. avail=20999, require=21000', 'intrinsic')]:
            self.assertEqual(violation(message), kind, message)

    def test_eip3607_rejection_wordings_name_the_sender_violation(self):
        from trace_interop.cli import ROOT, read
        cases = {c['name']: c for c in read(ROOT/'fixtures/corpora/raw-validation.json')['cases']}
        case = dict(cases['raw-validation-code-sender-trace'], context={})
        for message in ['sender not an eoa', 'sender has deployed code',
                        'Sender account not authorized to send transactions (Sender 0x2b5ad5c4795c026514f8317c7a215e218dccd6cf has deployed code 0x00)']:
            observation = {'status': 'rpc_error', 'response': {'error': {'code': -32000, 'message': message}}}
            self.assertEqual([c['status'] for c in evaluate(case, observation, {}) if c['topic'] == 'H13'], ['matches'], message)

    def test_pruned_history_references_are_not_compared(self):
        from trace_interop.coverage import supplement
        reference = {'name': '_reference/block/0x3', 'role': 'reference', 'request': {'method': 'trace_block', 'params': ['0x3']}}
        observation = {'status': 'rpc_error', 'response': {'error': {'code': -32603, 'message': 'pruned'}}}
        for chain, status in [('pruned', 'not_applicable'), ('a', 'blocked')]:
            case = dict(reference, context={'_chain': chain})
            checks = supplement(case, observation, {}, evaluate(case, observation, {}), ['H27'])
            self.assertEqual([c['status'] for c in checks if c['topic'] == 'H27'], [status], chain)

    def test_beyond_head_range_recommends_and_unknown_block_requires_its_code(self):
        for name, method, params, accepted in [
                ('missing-block-filter', 'trace_filter', [{'fromBlock': '0x2f', 'toBlock': '0xffff'}], -32602),
                ('missing-block-block', 'trace_block', ['0xffff'], -32001),
                ('filter-to-2-implicit-from', 'trace_filter', [{'toBlock': '0x2'}], -32602)]:
            case = {'name': name, 'context': {'_chain': 'h30'}, 'request': {'method': method, 'params': params}}
            for code in [-32602, -32001]:
                observation = {'status': 'rpc_error', 'response': {'error': {'code': code, 'message': 'x'}}}
                checks = [c for c in evaluate(case, observation, {}) if c['topic'] in ['H06', 'H30']]
                if method == 'trace_block':
                    # An unknown block requires -32001: fixtures compare the code exactly.
                    self.assertEqual([c['status'] for c in checks], ['matches' if code == accepted else 'change_needed'])
                    continue
                # Any error matches; a code other than the recommended one is only noted.
                self.assertEqual([c['status'] for c in checks], ['matches'])
                self.assertEqual(checks[0]['detail'], '' if code == accepted else f'Code {code} ({accepted} recommended).')
            observation = {'status': 'result', 'response': {'result': []}}
            self.assertEqual([c['status'] for c in evaluate(case, observation, {}) if c['topic'] in ['H06', 'H30']], ['change_needed'])

    def test_unknown_block_lookup_is_an_error_never_null_or_a_collection(self):
        for method, params in [('trace_block', ['0xffff']), ('trace_replayBlockTransactions', ['0xffff', ['trace']])]:
            for value, expected in [(None, 'change_needed'), ([], 'change_needed'), ({}, 'change_needed')]:
                checks = assess('missing-block-block', value, method, params)
                self.assertEqual([c['status'] for c in checks if c['topic'] == 'H06'], [expected])
        for method, params in [('trace_call', [{}, ['trace'], '0xffff']),
                               ('trace_callMany', [[[{}, ['trace']]], '0xffff']),
                               ('trace_filter', [{'fromBlock': '0xffff', 'toBlock': '0xffff'}])]:
            checks = assess('missing-block-call', None, method, params)
            self.assertEqual([c['status'] for c in checks if c['topic'] == 'H06'], ['change_needed'])

    def test_nested_and_partial_results_are_not_validation_rejection(self):
        for result in [None, {}, {'jsonrpc': '2.0', 'error': {'code': -32003}},
                       {'output': '0x', 'trace': [{'error': 'insufficient funds', 'traceAddress': []}]}]:
            checks = assess('raw-insufficient-funds', result, 'trace_rawTransaction', ['0x01', ['trace']])
            self.assertEqual([c['status'] for c in checks if c['topic'] == 'H13'], ['change_needed'])

    def test_malformed_response_does_not_prove_validation_was_skipped(self):
        case = {'name': 'raw-low-gas', 'request': {'method': 'trace_rawTransaction', 'params': ['0x01', ['trace']]}}
        checks = evaluate(case, {'status': 'malformed_json', 'raw_response': '{'}, {})
        self.assertEqual([c['status'] for c in checks if c['topic'] == 'H25'], ['change_needed'])
        self.assertFalse(any(c['topic'] == 'H13' for c in checks))

    def test_malformed_signed_input_remains_invalid_params(self):
        case = {'name': 'raw-invalid', 'request': {'method': 'trace_rawTransaction', 'params': ['0x00', ['trace']]}}
        checks = evaluate(case, {'status': 'rpc_error', 'response': {'error': {'code': -32602}}}, {})
        self.assertEqual([c['status'] for c in checks if c['topic'] == 'H14'], ['matches'])
        self.assertFalse(any(c['topic'] == 'H13' for c in checks))

    def test_malformed_trace_is_a_failure(self):
        for trace in [None, {}, 1, 'bad', [None], [1]]:
            checks = assess('call', {'trace': trace, 'output': '0x'})
            self.assertTrue(any(c['status'] == 'change_needed' for c in checks))

    def test_failed_frame_null_and_non_string_error(self):
        for error in [1, None, {}, []]:
            checks = assess('call', {'trace': [{'error': error, 'result': None}]})
            self.assertIn('change_needed', [c['status'] for c in checks if c['topic'] == 'H09'])
        for frame, expected in [({'error': 'Out of gas', 'result': None}, 'matches'), ({'error': 'Out of gas'}, 'change_needed'),
                                ({'error': 'Out of gas', 'result': {'gasUsed': '0x0', 'output': '0x'}}, 'change_needed')]:
            checks = assess('call', {'trace': [frame]})
            self.assertEqual([c['status'] for c in checks if c['topic'] == 'H09'], [expected], frame)

    def test_revert_frames_keep_gas_and_output_without_creation_fields(self):
        for frame, expected in [({'type': 'call', 'result': {'gasUsed': '0x6', 'output': '0x'}}, 'matches'),
                                ({'type': 'create', 'result': {'gasUsed': '0x6', 'output': '0x'}}, 'matches'),
                                ({'type': 'call'}, 'change_needed'), ({'type': 'call', 'result': None}, 'change_needed'),
                                ({'type': 'create', 'result': {'gasUsed': '0x6', 'address': '0x'+'11'*20, 'code': '0x'}}, 'change_needed'),
                                ({'type': 'create', 'result': {'gasUsed': '0x6', 'output': '0x', 'address': '0x'+'11'*20}}, 'change_needed')]:
            checks = assess('call', {'trace': [dict(frame, error='Reverted')]})
            self.assertEqual([c['status'] for c in checks if c['topic'] == 'H09'], ['matches', expected], frame)

    def test_revert_bytes_do_not_depend_on_error_wording(self):
        frame = {'traceAddress': [0], 'error': 'client specific label', 'result': None}
        checks = assess('call-siblings-revert-ok', {'trace': [frame]})
        self.assertIn('change_needed', [c['status'] for c in checks if c['topic'] == 'H09'])
        frame['result'] = {'output': '0x', 'gasUsed': '0x6'}
        self.assertTrue(all(c['status'] == 'matches' for c in assess('call-siblings-revert-ok', {'trace': [frame]}) if c['topic'] == 'H09'))

    def test_revert_frame_is_only_required_when_trace_is_selected(self):
        for selection in [['stateDiff'], ['vmTrace'], []]:
            checks=assess('replay-revert-stateDiff', {'trace':[], 'output':'0x'},
                          'trace_replayTransaction', ['0x'+'11'*32, selection])
            self.assertFalse(any(c['topic']=='H09' and c['status']=='change_needed' for c in checks))
        checks=assess('replay-revert-trace', {'trace':[], 'output':'0x'},
                      'trace_replayTransaction', ['0x'+'11'*32, ['trace']])
        self.assertIn('change_needed', [c['status'] for c in checks if c['topic']=='H09'])

    def test_nested_error_is_never_a_success(self):
        result = {'jsonrpc': '2.0', 'id': 1, 'error': {'code': -32000, 'message': 'bad'}}
        checks = assess('call-many', result, 'trace_callMany', [[[]]])
        self.assertIn('change_needed', [c['status'] for c in checks if c['topic'] == 'H25'])
        entry = {'record': {'eligible': True, 'status': 'result'}, 'observation': {'response': {'result': result}}}
        self.assertEqual(outcome(entry), 'Error envelope nested inside result')

    def test_missing_transaction_has_one_h06_check(self):
        checks = assess('get-missing-tx', None, 'trace_get', ['0x'+'00'*32, []])
        self.assertEqual(len([c for c in checks if c['topic'] == 'H06']), 1)

    def test_frozen_requests_tolerate_malformed_response_shapes(self):
        # Exercise actual request/context combinations, without assuming clients honor their schemas.
        for path in (ROOT/'fixtures/corpora').glob('*.json'):
            context = json.loads(path.read_text()); context['_chain'] = path.stem
            for case in context['cases']:
                for result in [None, [], [None], 7, 'bad', {'trace': None},
                               {'trace': [{'error': 1, 'result': None}]},
                               {'vmTrace': {'ops': [None, {'ex': 4, 'sub': 7}]}}, {'stateDiff': []}]:
                    with self.subTest(corpus=path.stem, case=case['name'], result=result):
                        evaluate(dict(case, context=context), {'status': 'result', 'response': {'result': result}}, {})

class CoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from trace_interop.validation import request_errors
        cls.methods = {m['name']: m for m in json.loads((ROOT/'spec/trace-openrpc.json').read_text())['methods']}

    def test_validation_cases_use_the_pinned_request_schemas(self):
        from trace_interop.validation import request_errors
        cases = json.loads((ROOT/'fixtures/corpora/a.json').read_text())['cases']
        negative = {'filter-wrong-address-type', 'filter-negative-count', 'get-integer-path',
                    'filter-both-unknown-mode', 'call-null-mode', 'call-scalar-mode'}
        seen = set()
        for case in cases:
            errors = request_errors(case['request'], self.methods)
            if case['name'] in negative:
                seen.add(case['name']); self.assertTrue(errors, case['name'])
                for status, response, expected in [('result', {'result': []}, 'change_needed'),
                                                  ('rpc_error', {'error': {'code': -32602}}, 'matches')]:
                    checks = evaluate(case, {'status': status, 'response': response}, {}, errors)
                    self.assertEqual([c['status'] for c in checks if c['topic'] == 'H14'], [expected])
            if case['name'] in ['call-unknown-field', 'filter-from-null', 'filter-to-null', 'filter-both-null']:
                self.assertFalse(errors, (case['name'], errors))
        self.assertEqual(seen, negative)

    def test_missing_reference_and_unchecked_topic_are_partial(self):
        from trace_interop.inventory import cover_topics
        from trace_interop.presentation import verdict
        checks = assess('get-nested-positive', None, 'trace_get', ['0x'+'00'*32, ['0x6', '0x0']])
        self.assertEqual([c['status'] for c in checks], ['unassessed'])
        checks = cover_topics([{'topic': 'H02', 'status': 'matches'}], ['H02', 'H09'])
        self.assertEqual(verdict(checks), 'Partially assessed')
        self.assertEqual(verdict(cover_topics([], ['H09'])), 'Not assessed')

    def test_filter_addresses_compare_bytes(self):
        address = '0x'+'ab'*20
        frame = {'action': {'from': address, 'to': '0x'+'cd'*20}, 'type': 'call', 'traceAddress': [], 'transactionHash':'tx', 'subtraces':0}
        peers = {'block-tree': {'status':'result', 'response': {'result': [frame]}}}
        context = reference_context([frame])
        checks = assess('filter-from', [frame], 'trace_filter', [{'fromAddress': ['0x'+address[2:].upper()]}], peers, context)
        self.assertEqual([c['status'] for c in checks if c['topic'] == 'H03'], ['matches'])

    def test_filter_mode_composes_populated_lists(self):
        a, b, c = '0x'+'aa'*20, '0x'+'bb'*20, '0x'+'cc'*20
        frames = [{'action': {'from': f, 'to': t}, 'type': 'call', 'traceAddress': [], 'transactionHash':str(i), 'subtraces':0}
                  for i, (f, t) in enumerate([(a, b), (a, c), (c, b), (c, c)])]
        peers = {'block-tree': {'status':'result', 'response': {'result': frames}}}
        context = reference_context(frames)
        def status(name, filt, result):
            return [q['status'] for q in assess(name, result, 'trace_filter', [filt], peers, context) if q['topic'] == 'H03']
        both = {'fromAddress': [a], 'toAddress': [b]}
        self.assertEqual(status('filter-intersection', dict(both, mode='intersection'), frames[:1]), ['matches'])
        self.assertEqual(status('filter-union', dict(both, mode='union'), frames[:3]), ['matches'])
        self.assertEqual(status('filter-union', dict(both, mode='union'), frames[:1]), ['change_needed'])
        # A one-sided filter selects the same records under either mode.
        for mode in ['intersection', 'union']:
            self.assertEqual(status('filter-from-only-'+mode, {'fromAddress': [a], 'mode': mode}, frames[:2]), ['matches'])
            self.assertEqual(status('filter-from-only-'+mode, {'fromAddress': [a], 'mode': mode}, []), ['change_needed'])

    def test_special_action_misses_are_attributed_to_h23(self):
        a, b, c = '0x'+'aa'*20, '0x'+'bb'*20, '0x'+'cc'*20
        frames = [{'action': {'from': a, 'to': c}, 'type': 'call', 'traceAddress': [], 'transactionHash': '1', 'subtraces': 0},
                  {'action': {'from': a, 'to': b}, 'type': 'call', 'traceAddress': [], 'transactionHash': '2', 'subtraces': 1},
                  {'action': {'address': b, 'refundAddress': c}, 'type': 'suicide', 'traceAddress': [0], 'transactionHash': '2', 'subtraces': 0}]
        peers = {'block-tree': {'status': 'result', 'response': {'result': frames}}}
        context = reference_context(frames[:2])
        def statuses(result):
            checks = assess('filter-from-empty-to-set', result, 'trace_filter', [{'fromAddress': [], 'toAddress': [c]}], peers, context)
            return {topic: [q['status'] for q in checks if q['topic'] == topic] for topic in ['H04', 'H23']}
        self.assertEqual(statuses([frames[0], frames[2]]), {'H04': ['matches'], 'H23': ['matches']})
        # Besu: the empty list is unrestricted, but the SELFDESTRUCT beneficiary is not matched.
        self.assertEqual(statuses([frames[0]]), {'H04': ['matches'], 'H23': ['change_needed']})
        # Nethermind: the empty list matches nothing, so the beneficiary record cannot be judged.
        self.assertEqual(statuses([]), {'H04': ['change_needed'], 'H23': ['blocked']})

    def test_pending_needs_a_real_pending_environment(self):
        head, pending = 0x30, 0x31
        context = {'_environment': {'NUMBER': head},
                   '_blocks': {hex(head): {'transactions': [{'hash': '0xhead'}]}}}
        def status(method, params, observation, errors=None):
            case = {'name': 'pending', 'context': context, 'request': {'method': method, 'params': params}}
            checks = isolate(case, observation, evaluate(case, observation, {}, invalid_params=errors))
            return {t: [c['status'] for c in checks if c['topic'] == t] for t in ['H14', 'H32']}
        result = lambda value: {'status': 'result', 'response': {'result': value}}
        error = lambda code: {'status': 'rpc_error', 'response': {'error': {'code': code, 'message': 'pending'}}}
        record = lambda number: {'type': 'call', 'blockNumber': number, 'blockHash': '0x'+'31'*32, 'traceAddress': [], 'action': {}}
        schema = ['pending is not one of the block forms']
        # trace_block: the schema omits pending, so H32 alone decides it. Any error rejects it (-32602 recommended).
        self.assertEqual(status('trace_block', ['pending'], error(-32602), schema), {'H14': ['not_applicable'], 'H32': ['matches']})
        self.assertEqual(status('trace_block', ['pending'], error(-32000), schema), {'H14': ['not_applicable'], 'H32': ['matches']})
        self.assertEqual(status('trace_block', ['pending'], result([record(pending)]), schema)['H32'], ['matches'])
        self.assertEqual(status('trace_block', ['pending'], result([record(head)]), schema)['H32'], ['change_needed'])
        self.assertEqual(status('trace_block', ['pending'], result([]), schema)['H32'], ['blocked'])
        replay = lambda tx: result([{'transactionHash': tx, 'trace': [], 'output': '0x'}])
        self.assertEqual(status('trace_replayBlockTransactions', ['pending', ['trace']], replay('0xhead'), schema)['H32'], ['change_needed'])
        self.assertEqual(status('trace_replayBlockTransactions', ['pending', ['trace']], replay('0x'+'22'*32), schema)['H32'], ['matches'])
        # Simulations: the NUMBER program shows which block the call ran in.
        call = {'from': '0x'+'aa'*20, 'gas': '0x927c0', 'data': '0x4360005260206000f3'}
        number = lambda n: '0x'+f'{n:064x}'
        self.assertEqual(status('trace_call', [call, ['trace'], 'pending'], result({'output': number(pending), 'trace': []}))['H32'], ['matches'])
        self.assertEqual(status('trace_call', [call, ['trace'], 'pending'], result({'output': number(head), 'trace': []}))['H32'], ['change_needed'])
        many = [[[call, ['trace']]], 'pending']
        self.assertEqual(status('trace_callMany', many, result([{'output': number(head), 'trace': []}]))['H32'], ['change_needed'])
        self.assertEqual(status('trace_callMany', many, error(-32602))['H32'], ['matches'])
        # A program that ignores NUMBER cannot tell the two blocks apart.
        self.assertEqual(status('trace_call', [dict(call, data='0x602a60005260206000f3'), ['trace'], 'pending'],
                                result({'output': number(42), 'trace': []}))['H32'], ['unassessed'])

    def test_review_cases_carry_their_expectations(self):
        from trace_interop.probes import assess as assess_probes
        from trace_interop.report import run_context
        from trace_interop.validation import request_errors
        methods = {m['name']: m for m in json.loads((ROOT/'spec/trace-openrpc.json').read_text())['methods']}
        error = lambda code: {'status': 'rpc_error', 'response': {'error': {'code': code, 'message': 'rejected'}}}
        result = lambda value: {'status': 'result', 'response': {'result': value}}
        def statuses(corpus, name, observation, topic):
            context = run_context(ROOT, {'corpus': corpus})
            case = dict(next(c for c in context['cases'] if c['name'] == name), context=context)
            errors = request_errors(case['request'], methods)
            checks = evaluate(case, observation, {}, invalid_params=errors) + assess_probes(case, observation, {})
            return [c['status'] for c in checks if c['topic'] == topic]
        # H06: an unknown block for block replay, and a bound one block past the head, below any range cap.
        # An unknown block is an error with -32001, the one required code; null no longer stands for it.
        self.assertEqual(statuses('a', 'missing-block-replay', error(-32001), 'H06'), ['matches'])
        self.assertEqual(statuses('a', 'missing-block-replay', error(-32000), 'H06'), ['change_needed'])
        self.assertEqual(statuses('a', 'missing-block-replay', result(None), 'H06'), ['change_needed'])
        self.assertEqual(statuses('a', 'missing-block-replay', result([]), 'H06'), ['change_needed'])
        self.assertEqual(statuses('a', 'missing-block-filter-next', error(-32602), 'H06'), ['matches'])
        self.assertEqual(statuses('a', 'missing-block-filter-next', result([]), 'H06'), ['change_needed'])
        # H32: pending block methods need a pending block holding the pooled transaction; hash bounds are rejected.
        self.assertEqual(statuses('pending', 'trace/block', error(-32602), 'H32'), ['matches'])
        self.assertEqual(statuses('pending', 'trace/block', error(-32602), 'H14'), [])
        self.assertEqual(statuses('pending', 'trace/block', result([]), 'H32'), ['blocked'])
        pooled = run_context(ROOT, {'corpus': 'pending'})['pending_transaction']
        latest = run_context(ROOT, {'corpus': 'pending'})['_blocks']['0x30']['transactions'][0]['hash']
        record = lambda n, h=pooled: {'type': 'call', 'blockNumber': n, 'blockHash': '0x'+'31'*32, 'transactionHash': h, 'traceAddress': [], 'action': {}}
        self.assertEqual(statuses('pending', 'trace/block', result([record(48, latest)]), 'H32'), ['change_needed'])
        self.assertEqual(statuses('pending', 'trace/block', result([record(49)]), 'H32'), ['matches'])
        self.assertEqual(statuses('pending', 'trace/block', result([record(49, '0x'+'11'*32)]), 'H32'), ['change_needed'])
        envelope = lambda h: {'transactionHash': h, 'trace': [], 'output': '0x'}
        self.assertEqual(statuses('pending', 'trace/replay', result([envelope(latest)]), 'H32'), ['change_needed'])
        self.assertEqual(statuses('pending', 'trace/replay', result([envelope(pooled)]), 'H32'), ['matches'])
        self.assertEqual(statuses('pending', 'trace/replay', result([envelope('0x'+'11'*32)]), 'H32'), ['change_needed'])
        for name in ['filter-hash-bounds', 'filter-hash-object-bounds']:
            self.assertEqual(statuses('h30', name, error(-32602), 'H32'), ['matches'])
            self.assertEqual(statuses('h30', name, result([]), 'H32'), ['change_needed'])
            # Accepting the bound as a hash-to-height endpoint is a difference even with the right page.
            self.assertEqual(statuses('h30', name, result([record(2)]), 'H32'), ['change_needed'])

    def test_zero_fee_many_errors_and_cardinality(self):
        params = [[ [{'gasPrice': '0x0'}, ['trace']] ], 'latest']
        for result in [None, {}, [], {'jsonrpc': '2.0', 'error': {'code': -32603}}]:
            checks = assess('call-many', result, 'trace_callMany', params)
            self.assertEqual([c['status'] for c in checks if c['topic'] in ['H15','H16']], ['change_needed']*2)

    def test_inventory_rejects_stale_references_and_unevidenced_conclusions(self):
        import tempfile
        from trace_interop.inventory import verify_inventory
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'evidence/run').mkdir(parents=True); (root/'decisions').mkdir()
            (root/'reports.lock.json').write_text(json.dumps({'runs':['evidence/run']}))
            (root/'evidence/run/manifest.json').write_text(json.dumps({'corpus':'precompiles', 'selected_cases':[{'name':'root-success'}]}))
            (root/'decisions/status.json').write_text(json.dumps({'H29': {'policy': 'converged'}}))
            for references in [[], ['initial/old-case']]:
                (root/'decisions/ledger.json').write_text(json.dumps({'items':[{'id':'H29','cases':references}]}))
                with self.assertRaises(ValueError): verify_inventory(root)
            (root/'decisions/ledger.json').write_text(json.dumps({'items':[{'id':'H29','cases':['precompiles/root-success']},
                                                                            {'id':'H33','cases':[]}]}))
            self.assertEqual(verify_inventory(root), 2)

class PrecompileValueTests(unittest.TestCase):
    def test_child_value_not_outer_value_controls_inclusion(self):
        corpus = json.loads((ROOT/'fixtures/corpora/precompile-values.json').read_text())
        case = next(c for c in corpus['cases'] if c['name'] == 'nested-call-outer1-value0-success')
        root = {'traceAddress': [], 'subtraces': 0, 'type':'create', 'result': {'address':'0x'+'11'*20}}
        result = {'trace': [root], 'output': '0x'+f'{1:064x}'}
        obs = {'status':'result', 'response': {'result':result}}
        context = dict(corpus, _chain='precompile-values')
        checks = evaluate(dict(case, context=context), obs, {})
        self.assertTrue(all(c['status']=='matches' for c in checks if c['topic']=='H29'))
        root['subtraces']=1; result['trace'].append({'traceAddress':[0]})
        self.assertIn('change_needed', [c['status'] for c in evaluate(dict(case, context=context),obs,{}) if c['topic']=='H29'])

    def test_zero_outer_value_fixture_funds_before_creation(self):
        corpus = json.loads((ROOT/'fixtures/corpora/precompile-values.json').read_text())
        for case in corpus['cases']:
            if 'outer0' not in case['name']:continue
            funding, creation = case['request']['params'][0]
            self.assertEqual(funding[0]['value'],'0x1')
            self.assertEqual(funding[0]['to'], corpus['funded_creation_address'])
            self.assertEqual(creation[0]['value'],'0x0')
            self.assertEqual(int(creation[0]['nonce'],16),int(funding[0]['nonce'],16)+1)
            self.assertEqual(case['precompile_value'],1)

    def test_fixture_setup_uses_independent_state_controls(self):
        from trace_interop.scenarios import verify_state
        controls={'_control/create-nonce':'0x85','_control/target-balance':'0x0',
                  '_control/target-nonce':'0x0','_control/target-code':'0x'}
        observations={n:{'c':{'status':'result','response':{'result':v}}} for n,v in controls.items()}
        self.assertTrue(verify_state('precompile-values',{'sender_nonce':133},observations,'c')[0])
        observations['_control/create-nonce']['c']['response']['result']='0x86'
        self.assertFalse(verify_state('precompile-values',{'sender_nonce':133},observations,'c')[0])

class HistoricalAssessmentTests(unittest.TestCase):
    """Freeze known counterexamples; upstream fixes must not fail harness tests."""
    @classmethod
    def setUpClass(cls):
        import contextlib
        import io
        import tempfile
        from unittest.mock import patch
        from trace_interop.report import generate
        cls.output = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.output.cleanup)
        runs = [ROOT/'evidence/2026-09-24/coverage-matrix'/name for name in
                ['initial-clean','a','raw-validation','precompile-values','h30']]
        with patch('trace_interop.presentation.render'), contextlib.redirect_stdout(io.StringIO()):
            generate(ROOT, runs, Path(cls.output.name))
        cls.records = json.loads((Path(cls.output.name)/'checks.json').read_text())

    def test_nonce_policy_requires_rejection_in_frozen_evidence(self):
        records = [r for r in self.records
                   if r['eligible'] and r['case'].startswith('raw-nonce-high')]
        seen = set()
        for r in records:
            family = r['client'].split('_')[0]
            expected = 'change_needed' if family in ['besu', 'erigon', 'nethermind'] else 'matches'
            checks = [c for c in r['checks'] if c['topic'] == 'H13']
            self.assertTrue(checks)
            self.assertEqual(checks[0]['status'], expected, r['client'])
            seen.add(family)
        self.assertEqual(seen, {'besu', 'erigon', 'nethermind', 'reth', 'go-ethereum'})

    def test_frozen_counterexamples_are_present_in_reports(self):
        records=self.records
        for corpus, case, client, topic in [
            ('a','filter-wrong-address-type','besu_release','H14'),
            ('a','filter-negative-count','nethermind_release','H14'),
            ('a','get-integer-path','reth_release','H14'),
            ('initial','call-many','besu_release','H25'),
            ('initial','call-many','erigon_release','H15'),
            ('a','filter-both-unknown-mode','nethermind_release','H03'),
        ]:
            with self.subTest(case=case, client=client):
                matching=[r for r in records if r['corpus']==corpus and r['case']==case and r['client']==client and r['eligible']]
                self.assertTrue(matching)
                self.assertTrue(all(any(c['topic']==topic and c['status']=='change_needed' for c in r['checks']) for r in matching))

    def test_new_value_capture_has_independent_setup_and_success_proof(self):
        records=[r for r in self.records
                 if r['corpus']=='precompile-values' and not r['case'].startswith('_control')]
        self.assertEqual(len(records), 72)  # Eight discriminators on nine pinned builds.
        self.assertEqual(len({r['client'] for r in records}), 9)
        for r in records:
            self.assertTrue(r['eligible'])
            success=[c for c in r['checks'] if 'success bit' in c['requirement']]
            self.assertEqual([c['status'] for c in success],['matches'])
            if r['client'].startswith(('reth_','erigon_','nethermind_')) or r['client']=='go-ethereum_trace':
                self.assertTrue(all(c['status']=='matches' for c in r['checks'] if c['topic']=='H29'))
            if r['client'].startswith('besu_') and r['case'].endswith('failed'):
                self.assertIn('change_needed',[c['status'] for c in r['checks'] if c['topic']=='H24'])

    def test_block_selector_decisions_use_controlled_live_capture(self):
        records=[r for r in self.records
                 if r['corpus']=='h30' and not r['case'].startswith(('_control','_reference/'))]
        self.assertEqual(len(records), 13 * 9)
        self.assertTrue(all(r['eligible'] for r in records))
        by_key={(r['client'],r['case']):r for r in records}

        def verdict(client, case, topic):
            return [c['status'] for c in by_key[client,case]['checks'] if c['topic']==topic]

        for channel in ['release','development']:
            for client in ['besu','erigon','nethermind','reth']:
                build=f'{client}_{channel}'
                self.assertEqual(verdict(build,'filter-no-bounds','H30'),
                                 ['matches' if client in ['besu','nethermind'] else 'change_needed'])
                # Nethermind rejects the reversed range with -32000; -32602 is only recommended.
                self.assertEqual(verdict(build,'filter-to-2-implicit-from','H30'),
                                 ['matches' if client in ['besu','nethermind'] else 'change_needed'])
                self.assertEqual(verdict(build,'many-number-default','H31'),
                                 ['change_needed' if client in ['besu','reth'] else 'matches'])
                self.assertEqual(verdict(build,'many-number-latest','H31'),['matches'])
                self.assertEqual(verdict(build,'filter-safe','H32'),
                                 ['change_needed' if client in ['besu','reth'] else 'matches'])
                # Filter bounds exclude pending as eth_getLogs does: Reth rejects them with -32602 and
                # Erigon's development build with -32000 (-32602 recommended); Besu's -32603 is an
                # internal error, not a rejection.
                rejects = client == 'reth' or build == 'erigon_development'
                self.assertEqual(verdict(build,'filter-pending','H32'), ['matches' if rejects else 'change_needed'])
                # pending needs a real pending environment (NUMBER 49, Reth) or a rejection (Erigon development,
                # -32000): Besu, Nethermind and Erigon 3.7.0 evaluate latest (NUMBER 48).
                for case in ['call-number-pending','many-number-pending']:
                    self.assertEqual(verdict(build,case,'H32'),['matches' if rejects else 'change_needed'])

        for case,topic in [('many-number-default','H31'), ('many-number-latest','H31'),
                           ('filter-earliest','H32'), ('filter-safe','H32')]:
            self.assertEqual(verdict('go-ethereum_trace',case,topic),['matches'])
        for case in ['filter-no-bounds','filter-to-2-implicit-from']:
            self.assertEqual(verdict('go-ethereum_trace',case,'H30'),['change_needed'])
        self.assertEqual(verdict('go-ethereum_trace','filter-pending','H32'),['matches'])
        for case in ['call-number-pending','many-number-pending']:
            self.assertEqual(verdict('go-ethereum_trace',case,'H32'),['matches'])


class PublishedAssessmentTests(unittest.TestCase):
    def test_report_provenance_matches_current_assessment_sources(self):
        import hashlib
        assessment=json.loads((ROOT/'reports/assessment.json').read_text())
        for name,digest in assessment['sources'].items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((ROOT/name).read_bytes()).hexdigest(),digest)

    def test_every_decision_can_harmonize(self):
        """With every assertion passing and every result schema-valid, only an uncaptured or ineligible capture may still block a decision."""
        from trace_interop.status import harmonization_blockers
        records = json.loads((ROOT/'reports/checks.json').read_text())
        for record in records:
            record.pop('schema', None)
            for check in record['checks']:
                if check['status'] not in ('control', 'not_applicable', 'observation'):
                    check['status'] = 'matches'
        for decision in json.loads((ROOT/'decisions/ledger.json').read_text())['items']:
            for channel in ('development', 'release'):
                with self.subTest(decision=decision['id'], channel=channel):
                    self.assertLessEqual({reason for _, _, reason in harmonization_blockers(decision, records, channel)}, {'uncaptured', 'ineligible'})

    def test_current_reports_retain_full_controlled_coverage(self):
        records = json.loads((ROOT/'reports/checks.json').read_text())
        matrix = json.loads((ROOT/'reports.lock.json').read_text())['matrix']
        builds = len(json.loads((ROOT/matrix/'clients.lock.json').read_text())['clients'])
        for corpus, cases in [('precompile-values',8),('h30',37),('fee-policy',752),('fee-compat',256)]:
            rows = [r for r in records if r['corpus']==corpus and r['method'].startswith('trace_')
                    and not r['case'].startswith(('_control','_reference/'))]
            self.assertEqual(len(rows), cases*builds, corpus)
            self.assertEqual(len({r['client'] for r in rows}), builds)
            self.assertTrue(all(r['checks'] for r in rows))
            self.assertTrue(all(r['assessment']=='blocked' for r in rows if not r['eligible']))

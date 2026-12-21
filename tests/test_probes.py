"""Counterexamples for the probes on the existing chains: a correct response matches,
each plausible wrong response (named after the client behaviour it models) needs a change."""
import copy
import unittest

from trace_interop.cli import ROOT, load_observations, read
from trace_interop.coverage import supplement
from trace_interop.execution_models import created_address
from trace_interop.probes import assess, same
from trace_interop.scenarios import verify_setup
from trace_interop.vm_model import execute, intrinsic, local_invariants

PRAGUE = {c['name']: c for c in read(ROOT/'fixtures/corpora/probes-prague.json')['cases']}
FORKS = {c['name']: c for c in read(ROOT/'fixtures/corpora/probes-forks.json')['cases']}
SELECTOR = {c['name']: c for c in read(ROOT/'fixtures/corpora/raw-selector.json')['cases']}
INITIAL = {c['name']: c for c in read(ROOT/'fixtures/corpora/initial.json')['cases']}
H30 = {c['name']: c for c in read(ROOT/'fixtures/corpora/h30.json')['cases']}
REORG = {c['name']: c for c in read(ROOT/'fixtures/corpora/reorg-safe.json')['cases']}


def realize(spec, label='Reverted'):
    """A response frame satisfying an expected subset, with the extra fields clients add;
    `label` stands in for a wildcard error."""
    frame = {k: copy.deepcopy(v) for k, v in spec.items() if k != 'absent' and not (k in ['error', 'result'] and v is None)}
    if frame.get('error') == '*':
        frame['error'] = label
    frame.setdefault('transactionHash', None)
    return frame


def result(value):
    return {'status': 'result', 'response': {'jsonrpc': '2.0', 'id': 1, 'result': value}}


def error(code):
    return rejected(code, 'invalid')


def rejected(code, message):
    return {'status': 'rpc_error', 'response': {'jsonrpc': '2.0', 'id': 1, 'error': {'code': code, 'message': message}}}


def statuses(case, observation, peers=None):
    return [c['status'] for c in assess(case, observation, peers or {})]


class Probe(unittest.TestCase):
    def assertMatches(self, case, observation, peers=None):
        checks = assess(case, observation, peers or {})
        self.assertTrue(checks)
        self.assertEqual({c['status'] for c in checks}, {'matches'}, checks)

    def assertDiffers(self, case, observation, peers=None):
        self.assertIn('change_needed', statuses(case, observation, peers), case['name'])


class VMProbeTests(Probe):
    def vm(self, name):
        case = PRAGUE[name]
        call = case['request']['params'][0]
        steps, output, _ = execute(case['model']['code'], int(call['gas'], 16)-intrinsic(call['data'], True),
                                   environment={'FRESH_ACCOUNT': True})
        return case, {'output': output, 'trace': [], 'stateDiff': None, 'vmTrace': steps}

    def test_push_window_arity_and_order(self):
        case, envelope = self.vm('vm-push-order')
        self.assertMatches(case, result(envelope))
        pushes = [op['ex']['push'] for op in envelope['vmTrace']['ops']]
        self.assertEqual(pushes[3:7], [['0x1', '0x2', '0x3', '0x1'], ['0x1', '0x3', '0x2'], ['0x2', '0x3'], ['0x3', '0x3']])
        self.assertEqual(local_invariants(envelope['vmTrace']), [])
        for index in [3, 6, 13]:  # Nethermind: DUPn reports the n words before the copy.
            wrong = copy.deepcopy(envelope)
            wrong['vmTrace']['ops'][index]['ex']['push'].pop()
            self.assertDiffers(case, result(wrong))
            self.assertTrue(local_invariants(wrong['vmTrace']))
        for index in [3, 4]:  # Besu: multi-word push top first.
            wrong = copy.deepcopy(envelope)
            wrong['vmTrace']['ops'][index]['ex']['push'].reverse()
            self.assertDiffers(case, result(wrong))
            self.assertTrue(local_invariants(wrong['vmTrace']))

    def test_store_exactly_on_completed_sstore(self):
        for name in ['vm-store', 'vm-store-vm-only']:
            case, envelope = self.vm(name)
            self.assertMatches(case, result(envelope))
            ops = envelope['vmTrace']['ops']
            self.assertEqual([(op['pc'], op['ex']['store']) for op in ops if op['ex']['store']],
                             [(4, {'key': '0x1', 'val': '0x2a'}), (9, {'key': '0x1', 'val': '0x2a'})])
            self.assertEqual([op['cost'] for op in ops if op['op'] in ['SSTORE', 'SLOAD', 'TSTORE', 'TLOAD']], [22100, 100, 2100, 100, 100])
            padded = copy.deepcopy(envelope)
            padded['vmTrace']['ops'][2]['ex']['store'] = {'key': '0x'+'00'*31+'01', 'val': '0x2a'}
            self.assertMatches(case, result(padded))  # Quantity encoding belongs to H21.
            for mutate in [lambda o: o[5]['ex'].update(store=None),                            # revm main: warm unchanged write
                           lambda o: o[7]['ex'].update(store={'key': '0x2', 'val': '0x0'}),   # revm main: cold SLOAD
                           lambda o: o[10]['ex'].update(store={'key': '0x3', 'val': '0x7'}),  # TSTORE
                           lambda o: [op['ex'].update(store=None) for op in o]]:              # Reth 0.43 and Nethermind without stateDiff
                wrong = copy.deepcopy(envelope)
                mutate(wrong['vmTrace']['ops'])
                self.assertDiffers(case, result(wrong))

    def test_truncated_push_pads_on_the_right(self):
        for name, expected, wrong in [
            ('vm-push2-short', ['0x0', '0x1234', '0x1200'], '0x12'),
            ('vm-push32-short', ['0x'+'aa'*31+'00'], '0x'+'aa'*31),
            ('vm-push32-empty', ['0x0'], '0x1'),
        ]:
            with self.subTest(name=name):
                case, envelope = self.vm(name)
                vm = envelope['vmTrace']
                self.assertEqual([op['ex']['push'] for op in vm['ops']], [[word] for word in expected])
                self.assertMatches(case, result(envelope))
                self.assertFalse(local_invariants(vm))
                for push in [[wrong], [], [expected[-1], '0x0']]:
                    vm['ops'][-1]['ex']['push'] = push
                    self.assertDiffers(case, result(envelope))
                    self.assertTrue(local_invariants(vm))
                vm['ops'][-1]['ex'] = None
                self.assertDiffers(case, result(envelope))

    def test_push0_always_pushes_zero(self):
        case, envelope = self.vm('vm-push2-short')
        vm = envelope['vmTrace']
        vm['ops'][0]['ex']['push'] = ['0x1']
        self.assertTrue(local_invariants(vm))
        self.assertDiffers(case, result(envelope))

    def test_no_synthetic_stop_past_the_code_end(self):
        case, envelope = self.vm('vm-off-end')
        self.assertMatches(case, result(envelope))
        wrong = copy.deepcopy(envelope)
        last = wrong['vmTrace']['ops'][-1]
        wrong['vmTrace']['ops'].append({'pc': 6, 'cost': 0, 'op': 'STOP', 'sub': None,
                                        'ex': {'used': last['ex']['used'], 'push': [], 'mem': None, 'store': None}})
        self.assertDiffers(case, result(wrong))

    def test_model_supplement_executes_fresh_creation_storage(self):
        case, envelope = self.vm('vm-store')
        context = {'_environment': {'BASEFEE': 1}, 'cases': [], 'model_nonce': 10}
        checks = supplement(dict(case, context=context), result(envelope), {}, [], ['H20'])
        model = [c for c in checks if c['requirement'].startswith('Every modelled step')]
        self.assertEqual([c['status'] for c in model], ['matches'], checks)
        wrong = copy.deepcopy(envelope)
        wrong['vmTrace']['ops'][5]['ex']['store'] = None
        checks = supplement(dict(case, context=context), result(wrong), {}, [], ['H20'])
        self.assertIn('change_needed', [c['status'] for c in checks if c['topic'] == 'H20'])


class FrameProbeTests(Probe):
    def envelope(self, name, **extra):
        case = PRAGUE[name]
        frames = [realize(f) for f in next(p for p in case['probes'] if p['kind'] == 'frames')['expected']]
        for label in [p for p in case['probes'] if p['kind'] == 'frame']:
            next(f for f in frames if same(f, label['select'])).update(label['expected'])
        output = next(p for p in case['probes'] if p['kind'] == 'outputs')['expected'][0]
        return case, dict({'output': output, 'trace': frames, 'stateDiff': None, 'vmTrace': None}, **extra)

    def vm_with_subs(self, case, sub_at):
        subs = next(p for p in case['probes'] if p['kind'] == 'subs')
        ops = [{'pc': pc, 'cost': 0, 'ex': None, 'sub': {'code': '0x', 'ops': []} if pc in sub_at else None}
               for pc in sorted(subs['null']+subs['object'])]
        return {'code': case['request']['params'][0]['data'], 'ops': ops}

    def test_precheck_failures_keep_a_failed_frame_without_sub(self):
        by_topic = lambda case, wrong: {t: {c['status'] for c in assess(case, result(wrong), {}) if c['topic'] == t} for t in ['H09', 'H29']}
        for name in ['precheck-call-value', 'precheck-create-value']:
            case = PRAGUE[name]
            subs = next(p for p in case['probes'] if p['kind'] == 'subs')
            _, envelope = self.envelope(name, vmTrace=self.vm_with_subs(case, subs['object']))
            self.assertMatches(case, result(envelope))
            # Reth: the same frame and the listed label.
            self.assertEqual(envelope['trace'][1]['error'], 'Insufficient balance for transfer')
            # Erigon: the frame is right; only H09 names the lowercase label.
            wrong = copy.deepcopy(envelope)
            wrong['trace'][1]['error'] = 'insufficient balance for transfer'
            self.assertEqual(by_topic(case, wrong), {'H09': {'change_needed'}, 'H29': {'matches'}})
            # Parity, Nethermind, Besu CALL: no frame, so the sibling moves to [0]; H09 has no frame to judge.
            wrong = copy.deepcopy(envelope)
            del wrong['trace'][1]
            wrong['trace'][1]['traceAddress'] = [0]
            wrong['trace'][0]['subtraces'] = 1
            topics = by_topic(case, wrong)
            self.assertEqual(topics['H09'], {'blocked'})
            self.assertIn('change_needed', topics['H29'])
            # A sub on the failed call or create.
            wrong = dict(envelope, vmTrace=self.vm_with_subs(case, subs['null']+subs['object']))
            self.assertDiffers(case, result(wrong))
            # Besu (C3): the dangling create context swallows the later sibling.
            wrong = copy.deepcopy(envelope)
            wrong['trace'][0]['subtraces'] = 0
            del wrong['trace'][1:]
            self.assertDiffers(case, result(wrong))

    def test_collision_frame_label_and_continuation(self):
        case, envelope = self.envelope('create2-collision')
        self.assertMatches(case, result(envelope))
        by_topic = lambda wrong: {t: {c['status'] for c in assess(case, result(wrong), {}) if c['topic'] == t} for t in ['H09', 'H29']}
        # A frame with another label has the right H29 shape; only H09 names the label.
        for label in ['Out of gas', 'contract address collision', 'CreateCollision', 'Illegal state change']:  # Parity, Erigon, Reth, Besu
            wrong = copy.deepcopy(envelope)
            wrong['trace'][2]['error'] = label
            self.assertEqual(by_topic(wrong), {'H09': {'change_needed'}, 'H29': {'matches'}}, label)
        for mutate in [lambda t: t[2].update(error=''), lambda t: t[2].pop('error'),
                       lambda t: t[2].update(result={'gasUsed': '0x0', 'output': '0x'})]:
            wrong = copy.deepcopy(envelope)
            mutate(wrong['trace'])
            self.assertIn('change_needed', by_topic(wrong)['H29'])
        # Nethermind: no frame. H29 differs; the label cannot be judged.
        wrong = copy.deepcopy(envelope)
        wrong['trace'].pop(2)
        wrong['trace'][0]['subtraces'] = 2
        wrong['trace'][2]['traceAddress'] = [1]
        self.assertEqual(by_topic(wrong), {'H09': {'blocked'}, 'H29': {'change_needed', 'matches'}})
        wrong = dict(envelope, output=envelope['output'][:-64]+'0'*64)
        self.assertDiffers(case, result(wrong))

    def test_undeployable_code_labels(self):
        by_topic = lambda case, wrong: {c['requirement'][:40]: c['status'] for c in assess(case, result(wrong), {})}
        for name, label, drafts in [('create-code-size-limit', 'Out of gas', ['Code size limit exceeded', 'max code size exceeded', 'CreateContractSizeLimit']),
                                    ('create-code-deposit-oog', 'Out of gas', ['contract creation code storage out of gas', 'Error']),
                                    ('create-ef-prefix', 'Invalid code', ['Invalid code prefix 0xEF', 'invalid code: must not begin with 0xef',
                                                                          'CreateContractStartingWithEF'])]:
            case, envelope = self.envelope(name)
            self.assertMatches(case, result(envelope))
            self.assertEqual(envelope['trace'][1]['error'], label)
            # The draft's former strings and the clients' own: the frame shape holds, only the label differs.
            for other in drafts:
                wrong = copy.deepcopy(envelope)
                wrong['trace'][1]['error'] = other
                self.assertEqual(sorted(by_topic(case, wrong).values()), ['change_needed', 'matches', 'matches'], other)
            # Erigon and Reth give a halted frame a null result; a result with deployed code is wrong.
            halted = copy.deepcopy(envelope)
            halted['trace'][1]['result'] = None
            self.assertMatches(case, result(halted))
            wrong = copy.deepcopy(envelope)
            wrong['trace'][1]['result'] = {'address': '0x'+'11'*20, 'code': '0x', 'gasUsed': '0x0'}
            self.assertDiffers(case, result(wrong))
        call = PRAGUE['create-code-deposit-oog']['request']['params'][0]
        # The child's forwarded gas is below its 4.8M deposit; the caller keeps its own 32-byte deposit.
        self.assertLess(int(call['gas'], 16)-intrinsic(call['data'], True), 200*24000)

    def test_reverted_create_has_gas_and_output_only(self):
        case, envelope = self.envelope('create-reverted')
        self.assertMatches(case, result(envelope))
        self.assertEqual(envelope['trace'][1]['result'], {'gasUsed': '0x12', 'output': '0xdeadbeef'})
        for mutate in [lambda f: f['result'].update(address='0x'+'11'*20, code='0xdeadbeef'),  # Erigon, Reth
                       lambda f: f.pop('result'),                                              # Besu, Nethermind
                       lambda f: f['result'].update(gasUsed='0x0'),
                       lambda f: f.update(error='Out of gas')]:
            wrong = copy.deepcopy(envelope)
            mutate(wrong['trace'][1])
            self.assertDiffers(case, result(wrong))


class CallManyProbeTests(Probe):
    def outputs(self, name):
        case = PRAGUE[name]
        return case, next(p for p in case['probes'] if p['kind'] == 'outputs')['expected']

    def test_item_isolation(self):
        wrong_outputs = {'many-transient': {2: 42}, 'many-warm': {1: (107, 107, 107, 107)},
                         'many-selfdestruct': {2: (0, 5)}, 'many-original-value': {1: (2208,)}}
        for name, wrong in wrong_outputs.items():
            case, outputs = self.outputs(name)
            correct = [{'output': o, 'trace': [], 'stateDiff': None, 'vmTrace': None} for o in outputs]
            self.assertMatches(case, result(correct))
            for index, values in wrong.items():
                mutated = copy.deepcopy(correct)
                values = values if isinstance(values, tuple) else (values,)
                mutated[index]['output'] = '0x'+''.join(f'{v:064x}' for v in values)
                self.assertDiffers(case, result(mutated))
            self.assertDiffers(case, result(correct[:-1]))

    def test_expected_gas_is_hand_derived(self):
        self.assertEqual(self.outputs('many-warm')[1][1], '0x'+''.join(f'{v:064x}' for v in [3+2600+2+2, 3+100+2+2, 3+2100+2+2, 3+100+2+2]))
        self.assertEqual(self.outputs('many-original-value')[1][1], '0x'+f'{3+3+2100+2900+2:064x}')

    def test_selfdestruct_of_earlier_item_is_not_a_deletion(self):
        case = PRAGUE['many-selfdestruct-diff']
        address = case['probes'][0]['address']
        account = {'balance': {'*': {'from': '0x5', 'to': '0x0'}}, 'code': '=', 'nonce': '=', 'storage': {}}
        envelopes = [{'output': '0x', 'trace': [], 'stateDiff': None}, {'output': '0x', 'trace': [], 'stateDiff': {address: account}},
                     {'output': '0x', 'trace': [], 'stateDiff': None}]
        self.assertMatches(case, result(envelopes))
        deleted = copy.deepcopy(envelopes)
        deleted[1]['stateDiff'][address] = {'balance': {'-': '0x5'}, 'code': {'-': '0x61beefff'}, 'nonce': {'-': '0x1'}, 'storage': {}}
        self.assertDiffers(case, result(deleted))


class FieldProbeTests(Probe):
    def test_fields_take_effect_or_reject(self):
        for name, case in PRAGUE.items():
            if not name.startswith('field-') or 'probes' not in case:
                continue
            kinds = {p['kind'] for p in case['probes']}
            if any('observe' in p or 'control' in p for p in case['probes']):
                for observation in [result({'output': '0x', 'trace': []}), error(-32602), error(-32603)]:
                    self.assertEqual(set(statuses(case, observation)), {'observation' if 'observe' in case['probes'][0] else 'control'}, name)
            elif kinds == {'error'}:
                # Any rejection matches, whatever its code; an execution or an internal error does not.
                for code in [-32602, -32000]:
                    self.assertMatches(case, error(code))
                self.assertDiffers(case, result({'output': '0x'+f'{42:064x}', 'trace': []}))
                self.assertDiffers(case, error(-32603))
            elif kinds == {'outputs'}:
                want = case['probes'][0]['expected'][0]
                self.assertMatches(case, result({'output': want, 'trace': []}))
                # Erigon drops input and authorizationList; an ignored access list reads cold.
                self.assertDiffers(case, result({'output': '0x' if want != '0x' else '0x'+f'{42:064x}', 'trace': []}))
                # Besu: an unfunded zero-address sender under a base-fee default fails on H15, not the field.
                self.assertEqual(statuses(case, error(-32603)), ['blocked' if 'depends' in case['probes'][0] else 'change_needed'], name)

    def test_fallback_codes_are_recommended(self):
        # A chainId for another chain is invalid regardless of state, so -32602 is recommended; any rejection matches.
        self.assertEqual([p.get('recommended') for p in PRAGUE['field-chain-id-mismatch']['probes']], [-32602])
        self.assertMatches(PRAGUE['field-chain-id-mismatch'], error(-32602))
        self.assertMatches(PRAGUE['field-chain-id-mismatch'], error(-32003))
        [check] = assess(PRAGUE['field-chain-id-mismatch'], error(-32003), {})
        self.assertIn('(-32602 recommended)', check['detail'])
        self.assertEqual(PRAGUE['field-data-input-differ']['probes'][0]['recommended'], -32602)

    def test_supplied_nonce_is_ignored(self):
        for name in ['field-nonce-above', 'field-nonce-below']:
            case = PRAGUE[name]
            call = case['request']['params'][0]
            want = case['probes'][0]['expected'][0]
            self.assertEqual(int(want, 16), int(created_address(call['from'], read(ROOT/'fixtures/corpora/probes-prague.json')['model_nonce']), 16))
            self.assertNotEqual(int(want, 16), int(created_address(call['from'], int(call['nonce'], 16)), 16))
            self.assertMatches(case, result({'output': want, 'trace': []}))
            # Besu validates the supplied nonce; a client that uses it creates at another address.
            self.assertDiffers(case, error(-32000))
            self.assertDiffers(case, result({'output': '0x'+f'{int(created_address(call["from"], int(call["nonce"], 16)), 16):064x}', 'trace': []}))

    @staticmethod
    def blob_frames(factory, deployed):
        """The factory call and the CREATE2 child that deployed the BLOBBASEFEE word it read."""
        return [{'traceAddress': [], 'type': 'call', 'subtraces': 1, 'action': {'from': '0x'+'11'*20, 'to': factory}},
                {'traceAddress': [0], 'type': 'create', 'subtraces': 0, 'action': {'from': factory},
                 'result': {'address': '0x'+'22'*20, 'code': '0x'+f'{deployed:064x}', 'gasUsed': '0x1'}}]

    def test_unpriced_blob_calls_run_with_zero_blob_base_fee(self):
        # Erigon's rule (H15): a blob call whose maxFeePerBlobGas is omitted or 0 executes with BLOBBASEFEE 0.
        for name in ['blob-fee-defaulted', 'blob-fee-zero']:
            case = PRAGUE[name]
            call = case['request']['params'][0]
            self.assertTrue(call['blobVersionedHashes'])
            self.assertEqual(call.get('maxFeePerBlobGas', '0x0'), '0x0')
            factory = call['to']
            self.assertMatches(case, result({'output': '0x'+'22'*20, 'trace': self.blob_frames(factory, 0)}))
            # Reth, Besu, Anvil and Erigon 3.7.0 keep the selected blob base fee; rejecting the cap is a difference too.
            self.assertDiffers(case, result({'output': '0x'+'22'*20, 'trace': self.blob_frames(factory, 1)}))
            for code in [-32000, -32003, -32603]:
                self.assertDiffers(case, error(code))

    def test_blob_positive_and_nonblob_calls_preserve_selected_price(self):
        real = 1  # The raw-validation head has no excess blob gas: the minimum blob base fee.
        for name, value in [('blob-fee-priced', real), ('blob-fee-none', real)]:
            case = PRAGUE[name]
            factory = case['request']['params'][0]['to']
            self.assertMatches(case, result({'output': '0x'+'22'*20, 'trace': self.blob_frames(factory, value)}))
            self.assertDiffers(case, result({'output': '0x'+'22'*20, 'trace': self.blob_frames(factory, 0)}))
            self.assertDiffers(case, error(-32000))

    def test_blob_fee_is_charged_only_for_a_positive_cap(self):
        sender = PRAGUE['blob-fee-none-stateDiff']['request']['params'][0]['from']

        def charged(wei):
            balance = {'*': {'from': hex(10**18), 'to': hex(10**18 - wei)}} if wei else '='
            return result({'output': '0x', 'trace': [], 'stateDiff': {sender: {'balance': balance}}})
        execution = 21_000 * 2 * 10**9
        peers = {'blob-fee-none-stateDiff': charged(execution)}
        for name, fee in [('blob-fee-defaulted-stateDiff', 0), ('blob-fee-zero-stateDiff', 0), ('blob-fee-priced-stateDiff', 131072)]:
            case = PRAGUE[name]
            self.assertMatches(case, charged(execution + fee), peers)
            # Charging the head's blob price for an unpriced cap, or not charging a priced one, differs.
            self.assertDiffers(case, charged(execution + (131072 - fee)), peers)
            self.assertDiffers(case, result({'output': '0x', 'trace': [], 'stateDiff': None}), peers)
            self.assertDiffers(case, error(-32000), peers)
            self.assertEqual(statuses(case, charged(execution + fee), {}), ['blocked'])

    def test_omitted_gas_follows_eth_call_default(self):
        case = PRAGUE['field-gas-omitted']
        peers = {'field-gas-omitted-eth-call': result('0x'+f'{49_978_000:064x}')}
        self.assertMatches(case, result({'output': '0x'+f'{49_978_000:064x}', 'trace': []}), peers)
        self.assertDiffers(case, result({'output': '0x'+f'{99_978_000:064x}', 'trace': []}), peers)
        self.assertEqual(statuses(case, result({'output': '0x', 'trace': []}), {}), ['blocked'])

    def test_null_gas_is_omitted(self):
        case = PRAGUE['field-gas-null']
        self.assertIsNone(case['request']['params'][0]['gas'])
        default = '0x'+f'{49_978_000:064x}'
        peers = {'field-gas-omitted': result({'output': default, 'trace': []})}
        self.assertMatches(case, result({'output': default, 'trace': []}), peers)
        # A zero budget (Erigon's trace_call reading of 0) or a rejection differs from the omitted twin.
        self.assertDiffers(case, result({'output': '0x', 'trace': [{'error': 'out of gas'}]}), peers)
        self.assertDiffers(case, error(-38013), peers)
        self.assertEqual(statuses(case, result({'output': default, 'trace': []}), {}), ['blocked'])

    def test_explicit_zero_gas_is_rejected(self):
        frame = {'type': 'create', 'error': 'out of gas', 'result': None, 'subtraces': 0, 'traceAddress': []}
        default = '0x'+f'{49_978_000:064x}'
        for name, oog, defaulted in [('field-gas-zero', result({'output': '0x', 'trace': [frame]}), result({'output': default, 'trace': []})),
                                     ('field-gas-zero-many', result([{'output': '0x', 'trace': [frame]}]), result([{'output': default, 'trace': []}]))]:
            case = PRAGUE[name]
            call = case['request']['params'][0]
            self.assertEqual((call[0][0] if name.endswith('-many') else call)['gas'], '0x0')
            for code in [-38013, -32000, -32602]:
                self.assertMatches(case, error(code))
            # Neither an out-of-gas frame nor the eth_call default budget (0 read as omitted) is a rejection.
            self.assertDiffers(case, oog)
            self.assertDiffers(case, defaulted)
            self.assertDiffers(case, error(-32603))
        # A required rejection has no sequential envelopes, so H16 does not count them.
        from trace_interop.rules import evaluate
        many = dict(PRAGUE['field-gas-zero-many'], context={})
        for observation in [error(-38013), error(-32603)]:
            self.assertNotIn('H16', {c['topic'] for c in evaluate(many, observation, {})})
        # The eth_call twin is a parity control: recorded, never scored, and never holding the topic open.
        control = PRAGUE['field-gas-zero-eth-call']
        self.assertEqual(control['request']['params'][0], PRAGUE['field-gas-zero']['request']['params'][0])
        for observation in [error(-38013), result(default)]:
            self.assertEqual(statuses(control, observation), ['control'])

    def test_priced_gas_defaults_allow_smaller_budgets_but_never_raise_the_cap(self):
        for label in ['allowance', 'funded']:
            for suffix in ['', '-many', '-eth-call']:
                case = PRAGUE[f'field-gas-omitted-{label}{suffix}']
                call = case['request']['params'][0]
                if suffix == '-many':
                    call = call[0][0]
                cost = intrinsic(call['input'], True)+2  # First GAS, before any other opcode.
                word = lambda budget: '0x'+f'{budget-cost:064x}'
                observed = lambda budget: result(word(budget) if suffix == '-eth-call' else
                                                [dict(output=word(budget), trace=[])] if suffix == '-many' else
                                                dict(output=word(budget), trace=[]))
                for cap in [30_000_000, 50_000_000]:
                    for budget in [100_000, 10_000_000, cap]:
                        with self.subTest(case=case['name'], cap=cap, budget=budget):
                            peers = {'field-gas-cap-eth-call': result(word(cap)),
                                     f'field-gas-omitted-{label}-eth-call': result(word(budget))}
                            self.assertMatches(case, observed(budget), peers)
                            # Reth: both methods agree on an allowance/block limit above the RPC cap.
                            peers[f'field-gas-omitted-{label}-eth-call'] = result(word(100_000_000))
                            self.assertDiffers(case, observed(100_000_000), peers)
                    peers[f'field-gas-omitted-{label}-eth-call'] = result(word(100_000))
                    if suffix != '-eth-call':
                        # Requiring the full cap ignores a smaller eth_call allowance.
                        self.assertDiffers(case, observed(cap), peers)
                self.assertEqual(set(statuses(case, error(-38014), {})), {'blocked'})
                self.assertEqual(set(statuses(case, observed(100_000), {})), {'blocked'})
                if suffix != '-eth-call':
                    peers[f'field-gas-omitted-{label}-eth-call'] = result(word(100_000))
                    self.assertIn('change_needed', statuses(case, error(-38014), peers))

    def test_a_rejection_like_the_eth_call_twin_meets_parity(self):
        def rejected(message):
            return {'status': 'rpc_error', 'response': {'jsonrpc': '2.0', 'id': 1, 'error': {'code': -32000, 'message': message}}}
        funds = rejected('insufficient funds for gas * price + value')
        for suffix in ['', '-many']:
            case = PRAGUE[f'field-gas-omitted-allowance{suffix}']
            twin = {'field-gas-omitted-allowance-eth-call': funds}
            # Both reject the default budget for funds: the call follows eth_call, and nothing executed to bound.
            self.assertEqual(sorted(statuses(case, funds, twin)), ['matches', 'not_applicable'])
            # A rejection for another violation than the twin's leaves parity blocked.
            self.assertEqual(sorted(statuses(case, rejected('intrinsic gas too low'), twin)), ['blocked', 'not_applicable'])
        # The eth_call twin's own budget bound has nothing to bound once its default budget is rejected.
        self.assertEqual(statuses(PRAGUE['field-gas-omitted-allowance-eth-call'], funds), ['not_applicable'])

    def test_gas_cap_probe_requires_a_complete_word(self):
        case = PRAGUE['field-gas-omitted-funded-eth-call']
        peers = {'field-gas-cap-eth-call': result('0x'+f'{50_000_000:064x}')}
        for output in ['0x', '0x1', '0x'+'z'*64, None, '0'*66, '-0x'+'0'*62+'1',
                       '0x'+'0'*62+'_1', '0x'+'0'*63+' ', '0x'+'0'*63+'１']:
            with self.subTest(output=output):
                self.assertDiffers(case, result(output), peers)
                self.assertEqual(statuses(case, result('0x'+f'{100_000:064x}'),
                                          {'field-gas-cap-eth-call': result(output)}), ['blocked'])
        self.assertMatches(case, result('0x'+'0'*60+'aBcD'), peers)

    def test_authorization_tuple_recovers_key_one(self):
        import rlp

        from trace_interop.chain_model import decode_transaction
        auth = PRAGUE['field-authorization']['request']['params'][0]['authorizationList'][0]
        fields = [int(auth['chainId'], 16), bytes.fromhex(auth['address'][2:]), int(auth['nonce'], 16),
                  int(auth['yParity'], 16), int(auth['r'], 16), int(auth['s'], 16)]
        # Recover through the chain decoder's EIP-7702 path, wrapped in a minimal type-4 envelope.
        from eth_keys import keys
        key = keys.PrivateKey((1).to_bytes(32, 'big'))
        body = [fields[0], 0, 0, 1, 21000, b'\x11'*20, 0, b'', [], [fields]]
        signature = key.sign_msg_hash(__import__('eth_hash.auto', fromlist=['keccak']).keccak(b'\x04'+rlp.encode(body)))
        tx = decode_transaction(b'\x04'+rlp.encode(body+[signature.v, signature.r, signature.s]))
        self.assertEqual(tx['authorizations'][0]['authority'], PRAGUE['field-authorization']['request']['params'][0]['to'])


class ForksProbeTests(Probe):
    def records(self, name):
        return [realize(r) for r in FORKS[name]['probes'][0]['expected']]

    def test_deleted_storage_is_empty(self):
        case = FORKS['many-write-delete-storage']
        address = case['probes'][0]['address']
        account = copy.deepcopy(case['probes'][0]['expected'])
        slot = '0x' + '00'*32
        old = '0x' + f'{42:064x}'
        account['storage'] = {}
        self.assertMatches(case, result([{}, {}, {'stateDiff': {address: account}}]))
        for storage in [None, {slot: {'-': old}}, {slot: {'-': '0x1'}}, {slot: {'-': '0x'+f'{1:064x}'}},
                        {slot: {'*': {'from': old, 'to': '0x'+'00'*32}}},
                        {slot: {'+': old}}, {'0x01': {'-': old}},
                        {'0x'+f'{1:064x}': {'-': old}}]:
            with self.subTest(storage=storage):
                account['storage'] = storage
                self.assertDiffers(case, result([{}, {}, {'stateDiff': {address: account}}]))
        account['storage'] = {}
        account['code'] = '='
        self.assertDiffers(case, result([{}, {}, {'stateDiff': {address: account}}]))

    def test_reward_matching_and_modes(self):
        rewards = self.records('rewards-to')
        self.assertEqual([(r['blockNumber'], r['action']['rewardType'], int(r['action']['value'], 16)) for r in rewards],
                         [(2, 'block', 5*10**18), (3, 'block', 5*10**18+2*5*10**18//32), (3, 'uncle', 7*5*10**18//8), (3, 'uncle', 7*5*10**18//8),
                          (4, 'block', 5*10**18+5*10**18//32), (4, 'uncle', 7*5*10**18//8), (5, 'block', 5*10**18+5*10**18//32), (5, 'uncle', 7*5*10**18//8)])
        self.assertMatches(FORKS['rewards-to'], result(rewards))
        self.assertDiffers(FORKS['rewards-to'], result([]))  # Besu, Nethermind: rewards matched by from/to only.
        self.assertDiffers(FORKS['rewards-to'], result([rewards[i] for i in [0, 2, 1, 3, 4, 5, 6, 7]]))
        self.assertMatches(FORKS['rewards-intersection'], result([]))
        self.assertDiffers(FORKS['rewards-intersection'], result(rewards))  # Erigon: rewards ignore mode and fromAddress.
        union = self.records('rewards-union')
        self.assertEqual([r['type'] for r in union], ['call']*3+['reward']+['call']+['reward']*3)
        self.assertMatches(FORKS['rewards-union'], result(union))
        self.assertDiffers(FORKS['rewards-union'], result([r for r in union if r['type'] == 'call']))

    def test_pagination_filters_before_skipping(self):
        page = self.records('sender-skip')
        self.assertEqual([(r['blockNumber'], r['transactionPosition']) for r in page], [(2, 2), (3, 0), (4, 0)])
        self.assertMatches(FORKS['sender-skip'], result(page))
        window = self.records('rewards-window')
        self.assertEqual([(r['blockNumber'], r['type'], r['action'].get('rewardType')) for r in window],
                         [(2, 'reward', 'block'), (3, 'call', None), (3, 'reward', 'block'), (3, 'reward', 'uncle'), (3, 'reward', 'uncle')])
        self.assertMatches(FORKS['rewards-window'], result(window))
        self.assertDiffers(FORKS['rewards-window'], result(window[1:]+window[:1]))
        # Skipping unfiltered records first returns a different page.
        union = self.records('rewards-union')
        self.assertDiffers(FORKS['sender-skip'], result([r for r in union if r['type'] == 'call'][2:5]))

    def test_genesis_has_no_records(self):
        for name in ['genesis-block', 'genesis-replay', 'genesis-filter']:
            self.assertMatches(FORKS[name], result([]))
            self.assertDiffers(FORKS[name], error(-32000))  # Nethermind: no parent for block 0.
        reward = {'type': 'reward', 'blockNumber': 0, 'traceAddress': [], 'subtraces': 0,
                  'action': {'author': '0x'+'00'*20, 'rewardType': 'block', 'value': hex(5*10**18)}}
        self.assertDiffers(FORKS['genesis-block'], result([reward]))  # Reth: fabricated genesis reward.
        rewards = self.records('genesis-range-rewards')
        self.assertEqual([r['blockNumber'] for r in rewards], [1, 2])
        self.assertMatches(FORKS['genesis-range-rewards'], result(rewards))
        self.assertDiffers(FORKS['genesis-range-rewards'], result([reward]+rewards))
        self.assertDiffers(FORKS['genesis-range-rewards'], result([]))  # Nethermind: truncated at genesis.

    def test_reversed_range_is_rejected(self):
        self.assertMatches(FORKS['range-reversed'], error(-32602))
        self.assertMatches(FORKS['range-reversed'], error(-32000))  # Erigon, Nethermind: -32602 is recommended
        self.assertDiffers(FORKS['range-reversed'], result([]))     # Parity

    def test_rewards_intersection_mode_dependency(self):
        for name in ['rewards-intersection', 'rewards-intersection-default']:
            self.assertMatches(FORKS[name], result([]))
            self.assertDiffers(FORKS[name], result(self.records('rewards-to')))
        # Besu rejects the explicit mode field (H03), which says nothing about reward matching.
        self.assertEqual(statuses(FORKS['rewards-intersection'], error(-32602)), ['blocked'])
        self.assertNotIn('mode', FORKS['rewards-intersection-default']['request']['params'][0])
        self.assertDiffers(FORKS['rewards-intersection-default'], error(-32602))

    def test_block_55_reads_are_h28_probes_not_setup(self):
        folder = ROOT/'evidence/2026-09-25/fixture-wave/probes-forks'
        manifest, observations = read(folder/'manifest.json'), load_observations(folder)
        corpus = read(ROOT/'fixtures/corpora/probes-forks.json')
        zero = '0x'+'00'*32
        for name in ['_control/beacon-timestamp-55', '_control/beacon-root-55']:
            case = FORKS[name]
            self.assertNotIn('expected_control', case)
            checks = supplement(dict(case, context={}), result(zero), {}, [], ['H28'])
            self.assertEqual([(c['topic'], c['status']) for c in checks], [('H28', 'matches')])
            # Erigon 3.6.1 reads block 56's write at block 55: an H28 difference, not a setup failure.
            erigon = observations[name]['erigon_release']
            self.assertNotEqual(erigon['response']['result'], zero)
            self.assertEqual(statuses(case, erigon), ['change_needed'])
        self.assertTrue(verify_setup(manifest, corpus, observations, 'erigon_release')[0])
        # The captured definitions still made the block-55 reads setup controls.
        self.assertFalse(verify_setup(manifest, dict(corpus, cases=manifest['selected_cases']), observations, 'erigon_release')[0])

    def test_setup_controls_follow_the_assessed_definitions(self):
        folder = ROOT/'evidence/2026-09-25/fixture-wave/probes-forks'
        manifest, observations = read(folder/'manifest.json'), load_observations(folder)
        corpus = read(ROOT/'fixtures/corpora/probes-forks.json')
        self.assertTrue(verify_setup(manifest, corpus, observations, 'reth_release')[0])
        # A current control on an unchanged request applies to the old evidence.
        wrong = copy.deepcopy(corpus)
        next(c for c in wrong['cases'] if c['name'] == '_control/beacon-root-56')['expected_control'] = '0x'+'00'*32
        self.assertFalse(verify_setup(manifest, wrong, observations, 'reth_release')[0])
        # A control whose request has changed since, or that was never captured, keeps or needs nothing new.
        changed = copy.deepcopy(corpus)
        control = next(c for c in changed['cases'] if c['name'] == '_control/beacon-root-56')
        control['request'] = dict(control['request'], params=control['request']['params'][:2]+['latest'])
        control['expected_control'] = '0x'+'00'*32
        changed['cases'].append({'name': '_control/uncaptured', 'request': {'jsonrpc': '2.0', 'id': 1, 'method': 'eth_chainId', 'params': []},
                                 'expected_control': '0x1'})
        self.assertTrue(verify_setup(manifest, changed, observations, 'reth_release')[0])

    def test_beacon_call_many_twin(self):
        for number in [55, 56]:
            output = FORKS[f'beacon-trace-{number}']['probes'][0]['expected'][0]
            peers = {f'beacon-trace-{number}': result({'output': output, 'trace': []})}
            case = FORKS[f'beacon-many-{number}']
            self.assertMatches(case, result([{'output': output, 'trace': []}]), peers)
        root = FORKS['beacon-trace-56']['probes'][0]['expected'][0]
        # Erigon: callMany at historical 55 sees block 56's system write.
        self.assertDiffers(FORKS['beacon-many-55'], result([{'output': root, 'trace': []}]),
                           {'beacon-trace-55': result({'output': '0x', 'trace': []})})
        self.assertEqual(FORKS['beacon-trace-55']['probes'][0]['expected'], ['0x'])


if __name__ == '__main__':
    unittest.main()


class DepthProbeTests(Probe):
    """The depth-limit probe: a chain of 1025 executed frames, then the failed attempts beyond it."""

    def trace(self, attempts=(('call', 'Max call depth exceeded'), ('create', 'Max call depth exceeded')), phantom=False):
        frames = [{'type': 'create', 'traceAddress': [], 'subtraces': 2, 'action': {}, 'result': {}},
                  {'type': 'create', 'traceAddress': [0], 'subtraces': 0, 'action': {}, 'result': {}}]
        frames += [{'type': 'call', 'traceAddress': [1]+[0]*(d-1), 'subtraces': 1, 'action': {}, 'result': {}} for d in range(1, 1025)]
        deepest = frames[-1]
        deepest['subtraces'] = len(attempts) + phantom
        for i, (kind, label) in enumerate(attempts):
            frames.append({'type': kind, 'traceAddress': deepest['traceAddress']+[i], 'subtraces': 0, 'action': {}, 'error': label})
        if phantom:  # Besu: the failed CREATE as a successful frame
            frames.append({'type': 'create', 'traceAddress': deepest['traceAddress']+[0], 'subtraces': 0, 'action': {}, 'result': {'address': '0x1'}})
        return {'output': '0x', 'trace': frames, 'stateDiff': None, 'vmTrace': None}

    def statuses(self, envelope):
        case = FORKS['depth-limit']
        return {t: {c['status'] for c in assess(case, result(envelope), {}) if c['topic'] == t} for t in ['H09', 'H29']}

    def test_no_frame_spends_more_gas_than_it_was_given(self):
        bound = lambda envelope: [c['status'] for c in assess(FORKS['depth-limit'], result(envelope), {}) if 'gasUsed' in c['requirement']]
        envelope = self.trace()
        for frame in envelope['trace'][:3]:
            frame.update(action={'gas': '0x1e2ad6'}, result={'gasUsed': '0x1e2ad6'})
        self.assertEqual(bound(envelope), ['matches'])
        # Besu: negative gas wrapped to an unsigned 64-bit quantity.
        envelope['trace'][1]['result']['gasUsed'] = hex(2**64 - 25357)
        self.assertEqual(bound(envelope), ['change_needed'])

    def test_attempts_beyond_the_limit(self):
        self.assertEqual(self.statuses(self.trace()), {'H09': {'matches'}, 'H29': {'matches'}})
        # Erigon and Reth: the right frames, other labels.
        for label in ['max call depth exceeded', 'CallTooDeep']:
            wrong = self.trace(attempts=(('call', label), ('create', label)))
            self.assertEqual(self.statuses(wrong), {'H09': {'change_needed', 'matches'}, 'H29': {'matches'}}, label)
        # Nethermind and the previous rule: no attempts, so H09 has no label to judge; the gas bound still holds.
        self.assertEqual(self.statuses(self.trace(attempts=())), {'H09': {'blocked', 'matches'}, 'H29': {'change_needed'}})
        # Besu: the failed CREATE reported as a successful frame one level deeper.
        self.assertEqual(self.statuses(self.trace(attempts=(), phantom=True))['H29'], {'change_needed'})


class NullMemberTests(Probe):
    """An explicit null for an optional member is the same as omitting it (H14)."""

    def test_null_bound_matches_its_omitted_twin(self):
        case = FORKS['filter-null-toBlock']
        records = [{'type': 'reward', 'blockNumber': 2}]
        same = assess(case, result(records), {'filter-omitted-toBlock': result(records)})
        self.assertEqual({c['status'] for c in same}, {'matches'})
        # A client that rejects the null differs; one whose reference failed is blocked.
        rejected = assess(case, error(-32602), {'filter-omitted-toBlock': result(records)})
        self.assertEqual({c['status'] for c in rejected}, {'change_needed'})
        blocked = assess(case, result(records), {'filter-omitted-toBlock': error(-32602)})
        self.assertEqual({c['status'] for c in blocked}, {'blocked'})

    def test_null_input_does_not_conflict_with_data(self):
        from trace_interop.validation import request_errors
        methods = {m['name']: m for m in read(ROOT/'spec/trace-openrpc.json')['methods']}
        self.assertEqual(request_errors(PRAGUE['field-null-members']['request'], methods), [])
        for name in ['field-gas-null', 'field-gas-zero', 'field-gas-zero-many']:
            self.assertEqual(request_errors(PRAGUE[name]['request'], methods), [], name)
        self.assertEqual(request_errors(PRAGUE['field-data-input-differ']['request'], methods), ['data and input must agree'])


class MemberCaseTests(Probe):
    """A filter member name in another letter case takes effect or is rejected, never ignored (H14)."""

    def test_a_case_variant_is_honored_or_rejected(self):
        case = FORKS['filter-case-variant-member']
        records = case['probes'][0]['expected']
        self.assertMatches(case, result(records))
        self.assertMatches(case, error(-32602))
        noted = assess(case, error(-32000), {})
        self.assertEqual([c['status'] for c in noted], ['matches'])
        self.assertIn('-32602 recommended', noted[0]['detail'])
        # Ignoring TOBLOCK widens the range to the head; an internal error is no rejection.
        self.assertDiffers(case, result(records+[{'type': 'reward', 'blockNumber': 4}]))
        self.assertDiffers(case, error(-32603))

    def test_a_blob_fee_cap_without_hashes_or_an_empty_list_is_rejected_at_every_fork(self):
        for name in ['fork-blob-fee-only-before', 'fork-blob-fee-only-at', 'fork-blob-empty-before', 'fork-blob-empty-at']:
            case = FORKS[name]
            call = case['request']['params'][0]
            self.assertFalse(call.get('blobVersionedHashes'), name)
            self.assertEqual(call.get('maxFeePerBlobGas'), '0x1' if 'fee-only' in name else None, name)
            # Besu, Reth, Nethermind and Erigon at Cancun each name the missing hash; the code is only recommended.
            for code, message in [(-32602, 'Invalid blob count (blob transactions must have at least one blob)'),
                                  (-32003, 'blob transaction missing blob hashes'),
                                  (-32000, 'need at least 1 blob for a blob transaction'),
                                  (-32000, 'maxFeePerBlobGas specified without blobVersionedHashes'),
                                  (-32000, 'maxFeePerBlobGas requires blobVersionedHashes: blob txn must contain at least one blob versioned hash')]:
                self.assertMatches(case, rejected(code, message))
            # Erigon before Cancun reports the inactive fork, not the defect that takes precedence over it.
            self.assertDiffers(case, rejected(-32000, 'BlobTx transactions require Cancun'))
            # Running the call ignores the cap; an internal error is no rejection.
            self.assertDiffers(case, result({'output': '0x', 'trace': []}))
            self.assertDiffers(case, rejected(-32603, 'blob transaction missing blob hashes'))

    def test_validation_folds_case_only_in_closed_objects(self):
        from trace_interop.validation import request_errors
        methods = {m['name']: m for m in read(ROOT/'spec/trace-openrpc.json')['methods']}
        def errors(member):
            return request_errors({'method': 'trace_filter', 'params': [{'fromBlock': '0x2', **member}]}, methods)
        self.assertEqual(request_errors(case := FORKS['filter-case-variant-member']['request'], methods), [], case)
        # A folded member's value is still checked, and one that collides with another member stays unknown.
        self.assertTrue(errors({'TOBLOCK': 'pending'}))
        self.assertTrue(errors({'toBlock': '0x3', 'TOBLOCK': '0x3'}))
        self.assertTrue(errors({'toblock': '0x3', 'TOBLOCK': '0x3'}))
        self.assertTrue(errors({'unknownDiagnosticFlag': True}))


class OverrideTests(Probe):
    """Positional overrides take effect or are rejected, never ignored (H15)."""

    def test_overrides_are_honored_or_rejected(self):
        for name in ['override-state-code', 'override-state-balance', 'override-state-storage', 'override-block-number']:
            case = PRAGUE[name]
            self.assertMatches(case, result({'output': case['probes'][0]['expected'][0], 'trace': []}))
            # Anvil and Nethermind reject the extra parameter.
            self.assertMatches(case, rejected(-32602, 'invalid length 4, expected fewer elements in array'))
        # Erigon decodes the map into an empty configuration; Besu 26.11 drops the parameter.
        self.assertDiffers(PRAGUE['override-state-code'], result({'output': '0x', 'trace': []}))
        self.assertDiffers(PRAGUE['override-block-number'], result({'output': '0x'+f'{2:064x}', 'trace': []}))

    def test_call_many_overrides_apply_to_every_item(self):
        case = PRAGUE['override-state-many']
        word = case['probes'][0]['expected'][0]
        self.assertMatches(case, result([{'output': word, 'trace': []}]*2))
        # Reth's two-parameter trace_callMany ignores the trailing overrides.
        self.assertDiffers(case, result([{'output': '0x', 'trace': []}]*2))

    def test_a_rejected_call_many_override_has_no_envelopes_to_count(self):
        from trace_interop.rules import evaluate
        for name in ['override-state-many', 'override-block-number-many']:
            checks = evaluate(dict(PRAGUE[name], context={}), rejected(-32602, 'too many arguments, want at most 2'), {})
            self.assertNotIn('H16', [c['topic'] for c in checks], name)

    def test_exclusive_state_forms_are_rejected(self):
        from trace_interop.validation import request_errors
        methods = {m['name']: m for m in read(ROOT/'spec/trace-openrpc.json')['methods']}
        case = PRAGUE['override-state-exclusive']
        self.assertTrue(request_errors(case['request'], methods))
        unknown = [PRAGUE['override-unknown-member'], PRAGUE['override-unknown-member-many']]
        for name in [n for n in PRAGUE if n.startswith('override-') and PRAGUE[n] not in [case, *unknown]]:
            self.assertEqual(request_errors(PRAGUE[name]['request'], methods), [], name)
        self.assertMatches(case, rejected(-32602, "account has both 'state' and 'stateDiff'"))
        # Nethermind 2.2.2 runs the code override and ignores the conflict.
        self.assertDiffers(case, result({'output': '0x'+f'{42:064x}', 'trace': []}))

    def test_an_unknown_override_member_is_rejected(self):
        from trace_interop.validation import request_errors
        methods = {m['name']: m for m in read(ROOT/'spec/trace-openrpc.json')['methods']}
        for name, ignored in [('override-unknown-member', {'output': '0x', 'trace': []}), ('override-unknown-member-many', [{'output': '0x', 'trace': []}])]:
            case = PRAGUE[name]
            self.assertTrue(request_errors(case['request'], methods), name)
            self.assertMatches(case, rejected(-32602, 'unknown field "stateOverride"'))
            # Erigon 3.8.3 drops the misspelled wrapper member and traces the call without the override.
            self.assertDiffers(case, result(ignored))


class RawSelectorTests(Probe):
    """H12: which state and block environment a signed transaction ran against. The two-argument
    request must use latest; an explicit third selector is extension evidence, classified only."""
    def execute(self, name, state, environment):
        """The creation's output words (NUMBER, BALANCE, BASEFEE) under one state and environment candidate."""
        case = SELECTOR[name]
        probe = case['probes'][0]
        values = dict(dict(probe['states'])[state], **dict(probe['environments'])[environment])
        output = '0x'+''.join(f'{int(values[k], 16):064x}' for k in ['NUMBER', 'BALANCE', 'BASEFEE'])
        return assess(case, result({'output': output, 'trace': [], 'stateDiff': None, 'vmTrace': None}), {})

    def test_two_arguments_run_against_the_latest_state_and_head_environment(self):
        probe = SELECTOR['raw-state-default']['probes'][0]
        latest = probe['expected']
        self.assertEqual([c['status'] for c in self.execute('raw-state-default', latest['state'], latest['environment'])], ['matches'])
        states, environments = [s for s, _ in probe['states']], [e for e, _ in probe['environments']]
        # A pending default: latest state, the next block's environment.
        self.assertEqual([c['status'] for c in self.execute('raw-state-default', latest['state'], environments[3])], ['change_needed'])
        # A stale state in the head environment.
        self.assertEqual([c['status'] for c in self.execute('raw-state-default', states[0], latest['environment'])], ['change_needed'])
        self.assertEqual(statuses(SELECTOR['raw-state-default'], error(-32602)), ['change_needed'])
        # A validation rejection belongs to H13 (the transaction is valid everywhere); H12 cannot inspect a state.
        rejected = {'status': 'rpc_error', 'response': {'jsonrpc': '2.0', 'id': 1, 'error': {'code': -32000, 'message': 'nonce too low'}}}
        case = dict(SELECTOR['raw-state-default'], context={})
        self.assertEqual([c['status'] for c in supplement(case, rejected, {}, [], ['H12']) if c['topic'] == 'H12'], ['blocked'])

    def test_explicit_selectors_are_classified_extension_observations(self):
        probe = SELECTOR['raw-state-number']['probes'][0]
        states, environments = [s for s, _ in probe['states']], [e for e, _ in probe['environments']]
        for (state, environment), verdict in [((states[0], environments[0]), 'honored:'),
                                              ((states[2], environments[2]), 'ignored, running as the two-argument request'),
                                              ((states[0], environments[1]), 'state honored, environment not'),
                                              ((states[1], environments[0]), 'neither the selected')]:
            checks = self.execute('raw-state-number', state, environment)
            self.assertEqual([(c['status'], c.get('extension')) for c in checks], [('observation', True)])
            self.assertIn(verdict, checks[0]['detail'])
        rejected = assess(SELECTOR['raw-state-number'], error(-32602), {})
        self.assertEqual(rejected[0]['status'], 'observation')
        self.assertIn('Selector block 0x19 by number: rejected as invalid params (-32602', rejected[0]['detail'])
        # Pending with no pending transactions: the latest state in the next block's environment.
        pending = SELECTOR['raw-state-pending']['probes'][0]['expected']
        self.assertIn('honored:', self.execute('raw-state-pending', pending['state'], pending['environment'])[0]['detail'])

    def test_initial_signed_cases_read_the_state_from_the_sender_nonce(self):
        sender = '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f'

        def diff(nonce):
            return result({'output': '0x', 'trace': [], 'vmTrace': None,
                           'stateDiff': {sender: {'nonce': {'*': {'from': nonce, 'to': hex(int(nonce, 16)+1)}}}}})
        # Reth and Anvil at block 0: the sender nonce starts at 0; a client ignoring the selector starts at 133.
        self.assertIn('honored:', assess(INITIAL['raw-valid'], diff('0x0'), {})[0]['detail'])
        self.assertIn('ignored, running as the two-argument request', assess(INITIAL['raw-valid'], diff('0x85'), {})[0]['detail'])
        nonce_low = {'status': 'rpc_error', 'response': {'jsonrpc': '2.0', 'id': 1, 'error': {'code': 1, 'message': 'nonce too low'}}}
        self.assertIn('rejected as nonce_low (1: nonce too low)', assess(INITIAL['raw-valid'], nonce_low, {})[0]['detail'])
        self.assertEqual(statuses(INITIAL['raw-valid-current-nonce'], diff('0x85')), ['matches'])
        self.assertEqual(statuses(INITIAL['raw-valid-current-nonce'], diff('0x82')), ['change_needed'])

    def test_probed_selector_replaces_the_generic_observation(self):
        from trace_interop.rules import evaluate
        checks = evaluate(dict(INITIAL['raw-valid'], context={}), error(-32602), {})
        self.assertEqual([c['topic'] for c in checks], ['H25'])

    def test_extension_evidence_does_not_hold_a_settled_verdict_open(self):
        from trace_interop.presentation import verdict
        baseline, extension = {'status': 'matches'}, {'status': 'observation', 'extension': True}
        self.assertEqual(verdict([baseline, extension]), 'Checked cases agree')
        self.assertEqual(verdict([extension]), 'Policy open')
        self.assertEqual(verdict([baseline, {'status': 'observation'}]), 'Policy open')
        self.assertEqual(verdict([{'status': 'change_needed'}, extension]), 'Differs')


class SimulationSelectorTests(Probe):
    """H32 and H06: trace_call and trace_callMany run on the block a number, hash or EIP-1898 object selects,
    canonical or not. An unknown hash requires -32001. A known noncanonical hash can also return
    -32000 with requireCanonical."""
    @staticmethod
    def ran(case, state, environment):
        """The response of the witness creation under one state and environment candidate."""
        probe = case['probes'][0]
        values = dict(dict(probe['states'])[state], **dict(probe['environments'])[environment])
        envelope = {'output': '0x'+''.join(f'{int(values[k], 16):064x}' for k in ['NUMBER', 'BALANCE', 'BASEFEE']),
                    'trace': [], 'stateDiff': None, 'vmTrace': None}
        return result([envelope] if case['request']['method'] == 'trace_callMany' else envelope)

    def test_every_selector_form_runs_on_the_selected_block(self):
        for prefix in ['call', 'many']:
            for form in ['number', 'number-object', 'hash', 'hash-object', 'hash-canonical', 'hash-any']:
                case = SELECTOR[f'{prefix}-state-{form}']
                probe = case['probes'][0]
                with self.subTest(case=case['name']):
                    self.assertEqual(probe['topic'], 'H32')
                    self.assertMatches(case, self.ran(case, **probe['expected']))
                    # A build that ignores the selector runs on the head.
                    self.assertDiffers(case, self.ran(case, probe['states'][2][0], probe['environments'][2][0]))
                    self.assertDiffers(case, error(-32602))

    def test_an_unknown_hash_is_the_not_found_error(self):
        for name in ['call-state-unknown-hash', 'many-state-unknown-hash-object']:
            self.assertMatches(SELECTOR[name], error(-32001))
            self.assertDiffers(SELECTOR[name], error(-32000))
            self.assertDiffers(SELECTOR[name], result({'output': '0x'}))
        self.assertIn('the code must be -32001', assess(SELECTOR['call-state-unknown-hash'], error(-32000), {})[0]['detail'])

    def test_a_noncanonical_hash_runs_on_its_own_block_or_reports_missing_state(self):
        for name in ['after/call-hash-a', 'after/many-hash-a-object', 'restored/call-hash-b']:
            case = REORG[name]
            probe = case['probes'][0]
            canonical = next(s for s, _ in probe['states'] if s != probe['expected']['state'])
            head = next(e for e, _ in probe['environments'] if 'head' in e and canonical[9] in e)
            with self.subTest(case=name):
                self.assertMatches(case, self.ran(case, **probe['expected']))
                self.assertDiffers(case, self.ran(case, canonical, head))
                self.assertMatches(case, rejected(4444, 'pruned history unavailable'))
                self.assertDiffers(case, error(-32001))
                # A client that dropped the abandoned block reports it unknown; one that still serves it by hash may not.
                held = probe['or_dropped']
                self.assertEqual(REORG[held]['request']['method'], 'eth_getBlockByHash')
                self.assertMatches(case, error(-32001), {held: result(None)})
                self.assertDiffers(case, error(-32001), {held: result({'number': '0x2d'})})
                self.assertDiffers(case, error(-32603), {held: result(None)})
                self.assertDiffers(case, self.ran(case, canonical, head), {held: result(None)})

    def test_require_canonical_rejects_a_noncanonical_hash_and_accepts_a_canonical_one(self):
        case = REORG['after/call-hash-a-canonical']
        self.assertMatches(case, error(-32001))
        self.assertDiffers(case, error(-32602))
        self.assertDiffers(case, result({'output': '0x', 'trace': []}))
        accepted = REORG['after/call-hash-b-canonical']
        self.assertMatches(accepted, self.ran(accepted, **accepted['probes'][0]['expected']))
        self.assertDiffers(accepted, error(-32001))
        self.assertMatches(REORG['before/many-hash-b'], error(-32001))

    def test_canonicality_error_needs_evidence_of_the_same_block(self):
        for phase, branch in [('after', 'a'), ('restored', 'b')]:
            for method in ['call', 'many']:
                case = REORG[f'{phase}/{method}-hash-{branch}-canonical']
                lookup = f'{phase}/block-{branch}-held'
                block_hash = case['request']['params'][-1]['blockHash']
                self.assertEqual(REORG[lookup]['request']['params'], [block_hash, False])
                held = {lookup: result({'hash': block_hash})}
                with self.subTest(case=case['name']):
                    self.assertMatches(case, error(-32000), held)
                    self.assertMatches(case, error(-32001), held)
                    for code in [-32602, -32603, 4444]:
                        self.assertDiffers(case, error(code), held)
                    for peers in [{}, {lookup: result(None)}, {lookup: error(-32001)},
                                  {lookup: result({'hash': '0x' + 'ff' * 32})}]:
                        self.assertDiffers(case, error(-32000), peers)
                        self.assertMatches(case, error(-32001), peers)
                    unknown = REORG[f'before/{method}-hash-b']
                    self.assertDiffers(unknown, error(-32000), held)
                    self.assertMatches(unknown, error(-32001), held)

    def test_a_replaced_transaction_is_not_found_until_its_block_is_restored(self):
        traces = [{'type': 'call', 'blockNumber': 42, 'traceAddress': []}]
        for label, found in [('transaction', traces), ('get', traces[0]), ('replay', {'output': '0x', 'trace': traces})]:
            with self.subTest(method=label):
                self.assertMatches(REORG[f'before/{label}-tail'], result(found))
                self.assertDiffers(REORG[f'before/{label}-tail'], result(None))
                self.assertMatches(REORG[f'after/{label}-tail'], result(None))
                self.assertDiffers(REORG[f'after/{label}-tail'], result(found))
                self.assertDiffers(REORG[f'after/{label}-tail'], error(-32001))
                self.assertMatches(REORG[f'restored/{label}-tail'], result(found), {f'before/{label}-tail': result(found)})
                self.assertDiffers(REORG[f'restored/{label}-tail'], result(None), {f'before/{label}-tail': result(found)})


class BlockHashTests(Probe):
    """H33: a trace_filter blockHash selects exactly that block. Each case is compared with the numeric
    filter of the same block, so a silent answer for latest, a rejection and a partial answer differ."""
    H2 = H30['filter-blockhash']['request']['params'][0]['blockHash']

    @staticmethod
    def records(number, digest, count=3):
        return [{'type': 'call', 'blockNumber': number, 'blockHash': digest, 'transactionPosition': i, 'traceAddress': []}
                for i in range(count)]

    def check(self, name, observation, peers=None, cases=H30):
        case = dict(cases[name], context={'_head': {'number': '0x30'}})
        checks = [c for c in assess(case, observation, peers or {}) if c['topic'] == 'H33']
        self.assertEqual(len(checks), 1)
        return checks[0]['status'], checks[0]['detail']

    def test_selection_equals_the_numeric_equivalent(self):
        block = self.records(2, self.H2)
        twin = {'filter-block-2': result(block)}
        self.assertEqual(self.check('filter-blockhash', result(block), twin)[0], 'matches')
        self.assertIn('Honored', self.check('filter-blockhash-null-bounds', result(block), twin)[1])
        # Besu, Erigon and Nethermind today: the member is ignored and the omitted bounds select latest.
        status, detail = self.check('filter-blockhash', result(self.records(48, '0xf0b1')), twin)
        self.assertEqual(status, 'change_needed')
        self.assertIn('Answered another block: 3 records from block 0x30 (the head)', detail)
        # Erigon 3.7.0 scans from genesis to latest when both bounds are omitted.
        scan = [r for n in range(1, 49) for r in self.records(n, self.H2 if n == 2 else hex(n), 1)]
        self.assertIn('48 records from 48 blocks, block 0x1 to block 0x30 (the head)',
                      self.check('filter-blockhash', result(scan), twin)[1])
        # Localization, not the height alone, names the block.
        self.assertIn('with hash 0xf0b1', self.check('filter-blockhash', result(self.records(2, '0xf0b1')), twin)[1])
        # Reth, Anvil and the Geth draft reject the unknown member.
        status, detail = self.check('filter-blockhash', error(-32602), twin)
        self.assertEqual(status, 'change_needed')
        self.assertTrue(detail.startswith('Rejected (-32602'))
        self.assertTrue(self.check('filter-blockhash', result([]), twin)[1].startswith('Returned []'))
        status, detail = self.check('filter-blockhash', result(block[:2]), twin)
        self.assertEqual(status, 'change_needed')
        self.assertIn('Partial', detail)
        # The numeric equivalent must show the block's records before the comparison can: Besu rejects
        # mode union with or without the member, so its hash rejection says nothing about H33.
        for peer in [error(-32602), result([]), result(self.records(48, '0xf0b1'))]:
            for answer in [result(block), error(-32602)]:
                self.assertEqual(self.check('filter-blockhash', answer, {'filter-block-2': peer})[0], 'blocked')

    def test_empty_selections_match_but_do_not_discriminate(self):
        status, detail = self.check('filter-blockhash-empty', result([]), {'filter-block-2-empty': result([])})
        self.assertEqual(status, 'matches')
        self.assertIn('cannot show which block was selected', detail)
        self.assertEqual(self.check('filter-blockhash-genesis', result([]))[0], 'matches')
        self.assertIn('Answered another block', self.check('filter-blockhash-genesis', result(self.records(48, '0xf0b1')))[1])
        # A null blockHash is omitted, so the numeric range applies.
        block = self.records(2, self.H2)
        self.assertEqual(self.check('filter-blockhash-null', result(block), {'filter-block-2': result(block)})[0], 'matches')
        self.assertEqual(self.check('filter-blockhash-null', error(-32602), {'filter-block-2': result(block)})[0], 'change_needed')

    def test_conflicts_unknown_and_malformed_hashes_are_errors(self):
        for name, code in [('filter-blockhash-and-range', -32602), ('filter-blockhash-unknown', -32001),
                           ('filter-blockhash-malformed-short', -32602), ('filter-blockhash-malformed-object', -32602)]:
            self.assertEqual(self.check(name, error(code)), ('matches', f'Rejected ({code}: invalid).'))
            status, detail = self.check(name, error(-32000))
            if name == 'filter-blockhash-unknown':
                # An unknown block requires -32001.
                self.assertEqual((status, detail), ('change_needed', 'Rejected (-32000: invalid); the code must be -32001.'))
            else:
                self.assertEqual(status, 'matches')
                self.assertIn(f'({code} recommended)', detail)
            self.assertEqual(self.check(name, error(-32603))[0], 'change_needed')
        self.assertEqual(self.check('filter-blockhash-and-range', result(self.records(2, self.H2))),
                         ('change_needed', 'Accepted: answered block 0x2\u2019s 3 records.'))
        self.assertIn('Accepted: answered another block, 3 records from block 0x30 (the head)',
                      self.check('filter-blockhash-unknown', result(self.records(48, '0xf0b1')))[1])
        # count 0 must not hide an unvalidated selector.
        self.assertIn('count 0 shortcut', self.check('filter-blockhash-unknown-count-zero', result([]))[1])

    def test_reorg_phases_select_the_canonical_branch_only(self):
        a = REORG['before/filter-hash-a']['probes'][0]['block']
        b = REORG['after/filter-hash-b']['probes'][0]['block']
        tail = self.records(0x2c, '0xa2c', 1) + self.records(0x2d, a['hash'], 2) + self.records(0x2e, '0xa2e', 1)
        for phase in ['before', 'restored']:
            status, detail = self.check(f'{phase}/filter-hash-a', result(tail[1:3]), {f'{phase}/filter-tail': result(tail)}, REORG)
            self.assertEqual(status, 'matches', detail)
        # After the switch A's hash is noncanonical: B's empty block, B's records or A's served as an orphan all differ.
        peers = {'before/filter-tail': result(tail)}
        for answer, detail in [([], 'Accepted: returned [].'), (self.records(0x2d, b['hash'], 1), 'with hash'),
                               (tail[1:3], 'Accepted: answered block 0x2d\u2019s 2 records.')]:
            status, observed = self.check('after/filter-hash-a', result(answer), peers, REORG)
            self.assertEqual(status, 'change_needed')
            self.assertIn(detail, observed)
        self.assertEqual(self.check('after/filter-hash-a', error(-32001), {}, REORG)[0], 'matches')
        self.assertEqual(self.check('before/filter-hash-b', error(-32001), {}, REORG)[0], 'matches')
        self.assertEqual(self.check('before/filter-hash-b', result([]), {}, REORG)[0], 'change_needed')
        self.assertEqual(self.check('after/filter-hash-b', result([]), {'after/filter-tail': result([])}, REORG)[0], 'matches')
        # Once A is restored, B is noncanonical: A's records and B's own orphan [] both differ.
        for answer in [tail[1:3], []]:
            self.assertEqual(self.check('restored/filter-hash-b', result(answer), {}, REORG)[0], 'change_needed')
        self.assertEqual(self.check('restored/filter-hash-b', error(-32001), {}, REORG)[0], 'matches')

    def test_the_pinned_schema_checks_hash_shape_and_h33_checks_selection(self):
        from trace_interop.validation import request_errors
        methods = {m['name']: m for m in read(ROOT/'spec/trace-openrpc.json')['methods']}
        for name in ['filter-blockhash', 'filter-blockhash-null', 'filter-blockhash-null-bounds']:
            self.assertEqual(request_errors(H30[name]['request'], methods), [], name)
        for name in ['filter-blockhash-malformed-object', 'filter-blockhash-malformed-short', 'filter-blockhash-and-range']:
            self.assertTrue(request_errors(H30[name]['request'], methods), name)
        request = copy.deepcopy(H30['filter-blockhash']['request'])
        request['params'][0]['unknownDiagnosticFlag'] = True
        self.assertTrue(request_errors(request, methods))
        # The page comparison is H33's; H03's per-block page check needs numeric bounds.
        case = dict(H30['filter-blockhash-page'], context={'_head': {'number': '0x30'}, 'cases': []})
        block = self.records(2, self.H2)
        checks = supplement(case, result(block[1:2]), {'filter-block-2-page': result(block[1:2])}, [], ['H33'])
        self.assertEqual([(c['topic'], c['status']) for c in checks], [('H33', 'matches')])


class ReturnExTests(Probe):
    """A creation's operations keep ex when only its code deposit fails; a RETURN that halts has ex null (H20)."""

    def vm(self, paths, ex):
        """A vmTrace with an operation along each pc path, the path's last operation carrying ex(path)."""
        root = {'code': '0x', 'ops': []}
        for path in paths:
            trace = root
            for depth, pc in enumerate(path):
                op = next((o for o in trace['ops'] if o['pc'] == pc), None)
                if op is None:
                    op = {'pc': pc, 'cost': 0, 'ex': None, 'sub': None}
                    trace['ops'].append(op)
                if depth == len(path)-1:
                    op['ex'] = ex(path)
                else:
                    op['sub'] = op['sub'] or {'code': '0x', 'ops': []}
                    trace = op['sub']
        return {'output': '0x', 'trace': [], 'vmTrace': root}

    def test_only_a_halting_return_has_ex_null(self):
        completed = {'used': 0, 'push': [], 'mem': None, 'store': None}
        for name in [c for c in PRAGUE if c.startswith(('vm-return-', 'vm-mcopy-'))]:
            case = PRAGUE[name]
            probe = case['probes'][0]
            paths = probe['null'] + probe['object']
            right = lambda path: None if path in probe['null'] else completed
            self.assertMatches(case, result(self.vm(paths, right)))
            # Each listed operation is judged: a flipped ex differs, and so does a missing operation.
            for flipped in paths:
                self.assertDiffers(case, result(self.vm(paths, lambda path: (completed if right(path) is None else None)
                                                        if path == flipped else right(path))))
                self.assertDiffers(case, result(self.vm([p for p in paths if p != flipped], right)))

    def test_undeployable_root_code_is_not_the_modelled_output(self):
        # The model returns the creation's code; a root creation that cannot pay its deposit halts after RETURN.
        for name, judged in [('vm-return-deposit-oog', False), ('vm-push-order', True)]:
            case = dict(PRAGUE[name], context={})
            call = case['request']['params'][0]
            steps, output, _ = execute(call['data'], int(call['gas'], 16)-intrinsic(call['data'], True))
            vm = {'code': call['data'], 'ops': [dict(step, sub=None) for step in steps['ops']]}
            checks = supplement(case, result({'output': '0x', 'trace': [], 'vmTrace': vm}), {}, [], ['H08', 'H19', 'H20'])
            self.assertEqual(any(c['requirement'].startswith('Modelled execution returns') for c in checks), judged, name)


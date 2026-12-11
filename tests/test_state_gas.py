"""EIP-8037 two-dimensional gas: the model's arithmetic by hand, and the Amsterdam probes it feeds."""
import copy
import unittest

from trace_interop.cli import ROOT, read, load_observations
from trace_interop.coverage import supplement
from trace_interop.probes import assess
from trace_interop.rules import evaluate
from trace_interop.state_gas import TX_MAX_GAS_LIMIT, creation, intrinsic

CASES = {c['name']: c for c in read(ROOT/'fixtures/corpora/amsterdam.json')['cases']}
STORE, DEPOSIT = '600160005500', '6460206000f36000526005601b6000f000'


def operations(steps):
    return [{'pc': s['pc'], 'op': s['op'], 'cost': s['cost'], 'sub': {'code': '0x', 'ops': operations(s['sub'])} if 'sub' in s else None,
             **({'stateGasCost': s['stateGasCost']} if s['stateGasCost'] else {}),
             'ex': {'used': s['used'], 'push': [], 'mem': None, 'store': None, **({'stateUsed': s['stateUsed']} if s['stateUsed'] else {})}}
            for s in steps]


def response(case, frames, steps):
    """A trace response carrying `frames` and vmTrace `steps`, child frames included, as a client reports them."""
    ops = operations(steps)
    envelope = {'output': '0x', 'stateDiff': None, 'trace': copy.deepcopy(frames), 'vmTrace': {'code': '0x', 'ops': ops}}
    for frame in envelope['trace']:
        for part in frame.keys() & {'action', 'result'}:
            frame[part] = {k: v for k, v in frame[part].items() if k != 'missing'}
    many = case['request']['method'] == 'trace_callMany'
    return {'status': 'result', 'response': {'jsonrpc': '2.0', 'id': 1, 'result': [envelope] if many else envelope}}


def expected(case, kind, variant=0):
    probe = next(p for p in case['probes'] if p['kind'] == kind)
    return copy.deepcopy(probe['alternatives'][variant]['expected'] if 'alternatives' in probe else probe['expected'])


def verdicts(case, observation):
    return {c['topic']: c['status'] for c in assess(case, observation, {})}


class ModelTests(unittest.TestCase):
    def test_creation_code_and_memory_have_independent_anchors(self):
        # Mutating both methods in the same way would pass a cross-method comparison.
        captured = load_observations(ROOT/'evidence/2026-12-10/eval/amsterdam')
        for name in ('fork/call-sstore-new', 'fork/many-sstore-new'):
            case = dict(CASES[name], context={'_chain': 'amsterdam'})
            for fault, topic in [('control', None), ('program', 'H19'), ('memory', 'H20'), ('truncated', 'H21'), ('zero', 'H21')]:
                with self.subTest(name=name, fault=fault):
                    obs = copy.deepcopy(captured[name]['go-ethereum_trace'])
                    result = obs['response']['result']
                    vm = (result[0] if isinstance(result, list) else result)['vmTrace']
                    if fault == 'program':
                        vm['code'] = '0x600960005500'
                        vm['ops'][0]['ex']['push'] = ['0x9']
                        vm['ops'][2]['ex']['store']['val'] = '0x9'
                    elif fault == 'memory':
                        vm['ops'][2]['ex']['mem'] = {'off': 0, 'data': '0xaabb'}
                    elif fault == 'truncated':
                        vm['ops'] = vm['ops'][:2]
                    elif fault == 'zero':
                        vm['ops'][2]['stateGasCost'] = 0
                    checks = supplement(case, obs, {}, evaluate(case, obs, {}), ['H10', 'H20', 'H21'])
                    failures = {c['topic'] for c in checks if c['status'] != 'matches'}
                    if topic:
                        self.assertIn(topic, failures)
                    else:
                        self.assertFalse(failures)

    def test_intrinsic_gas_follows_eip_2780(self):
        # Sender 12000; a creation adds the deployment access 12000 and 2 per initcode word, a call the
        # recipient touch 3000 and 6000 for a value transfer; calldata is 16 per nonzero byte and 4 per zero byte.
        self.assertEqual(intrinsic('0x'+STORE, True), 12000 + 12000 + 2 + 4*16 + 2*4)
        self.assertEqual(intrinsic('0x01', False), 15016)
        self.assertEqual(intrinsic('0x01', False, value=2), 21016)

    def test_a_new_slot_spills_its_state_charge_into_execution_gas(self):
        frame = creation(1_000_000, STORE, False)
        # 120 bytes of new account at 1530 gas each leave the execution budget before the frame: the reservoir is empty.
        self.assertEqual((frame.entry, frame.baseline), (1_000_000 - 24074 - 183600, 0))
        store = frame.ops[2]
        # Cold slot 2100 and write 10000 in execution gas; 64 bytes of new slot in state gas, out of the same balance.
        self.assertEqual((store['cost'], store['state'], store['used'], store['reservoir']), (12100, 97920, frame.entry - 6 - 12100 - 97920, 0))
        self.assertEqual((frame.used, frame.state), (6 + 12100, 97920))

    def test_clearing_the_slot_refills_the_execution_gas_it_drew(self):
        frame = creation(1_000_000, '6001600055600060005500', False)
        clear = frame.ops[5]
        self.assertEqual((clear['cost'], clear['state']), (100, -97920))
        self.assertEqual(clear['used'], frame.entry - 12 - 12100 - 100)
        self.assertEqual((frame.used, frame.state), (12 + 12100 + 100, 0))

    def test_the_reservoir_pays_state_charges_before_execution_gas(self):
        frame = creation(30_000_000, STORE, True)
        base = intrinsic('0x'+STORE, True)
        self.assertEqual(frame.entry, TX_MAX_GAS_LIMIT - base)
        self.assertEqual(frame.baseline, 30_000_000 - TX_MAX_GAS_LIMIT - 183600)
        store = frame.ops[2]
        self.assertEqual((store['cost'], store['state'], store['used'], store['reservoir']),
                         (12100, 97920, frame.entry - 6 - 12100, frame.baseline - 97920))

    def test_a_reverted_child_returns_its_state_gas_and_a_depositing_child_keeps_it(self):
        reverted = creation(1_000_000, '69600160005560006000fd600052600a60166000f000', False)
        child = reverted.children[0]
        self.assertEqual((child.error, child.state, child.used), ('Reverted', 0, 6 + 12100 + 6))
        self.assertEqual(reverted.state, 0)
        # PUSH10, PUSH1, MSTORE with one memory word, three pushes, then the creation access and one initcode word.
        self.assertEqual(reverted.used, 3 + 3 + 6 + 9 + 12000 + 2 + child.used)
        deposited = creation(1_000_000, DEPOSIT, False)
        child = deposited.children[0]
        # 32 bytes of code: one hashed word in execution gas, 32 state bytes in state gas.
        self.assertEqual((child.used, child.state), (6 + 3 + 6, 32*1530))
        self.assertEqual(deposited.state, 183600 + 32*1530)
        create = next(o for o in deposited.ops if o['op'] == 'CREATE')
        self.assertEqual(create['state'], 183600)
        # The new account spills out of the execution balance before 63/64 of the rest is forwarded.
        before = deposited.entry - 3 - 3 - 6 - 9
        forwarded = (before - 12002 - 183600) - (before - 12002 - 183600)//64
        self.assertEqual((create['cost'], child.entry), (12002 + forwarded, forwarded))


class ProbeTests(unittest.TestCase):
    def test_the_expected_response_matches_and_each_member_is_judged(self):
        for name in ['fork/call-sstore-new', 'fork/many-sstore-clear', 'fork/call-create-revert', 'fork/many-create-deposit']:
            case = CASES[name]
            frames, steps = expected(case, 'frames'), expected(case, 'steps')
            with self.subTest(case=name):
                self.assertEqual(set(verdicts(case, response(case, frames, steps)).values()), {'matches'})
                missing = copy.deepcopy(frames)
                del missing[0]['action']['stateGasReservoir']
                self.assertEqual(verdicts(case, response(case, missing, steps))['H10'], 'change_needed')
                merged = copy.deepcopy(steps)
                charged = next(s for s in merged if s['stateGasCost'])
                charged.update(cost=charged['cost']+charged['stateGasCost'], stateGasCost=0)
                self.assertEqual(verdicts(case, response(case, frames, merged))['H20'], 'change_needed')
                zeros = response(case, frames, steps)
                envelope = zeros['response']['result']
                (envelope[0] if isinstance(envelope, list) else envelope)['vmTrace']['ops'][0]['stateGasCost'] = 0
                self.assertEqual(verdicts(case, zeros), {'H10': 'matches', 'H20': 'matches', 'H21': 'change_needed'})

    def test_a_reverted_frame_reports_no_state_gas(self):
        case = CASES['fork/call-create-revert']
        frames = expected(case, 'frames')
        self.assertEqual((frames[1]['error'], frames[1]['result']['stateGasUsed']), ('Reverted', '0x0'))
        frames[1]['result']['stateGasUsed'] = hex(97920)
        self.assertEqual(verdicts(case, response(case, frames, expected(case, 'steps')))['H10'], 'change_needed')

    def test_above_the_gas_limit_either_budget_split_is_accepted(self):
        case = CASES['fork/call-reservoir']
        for variant in [0, 1]:
            checks = assess(case, response(case, expected(case, 'frames', variant), expected(case, 'steps', variant)), {})
            self.assertEqual({c['status'] for c in checks}, {'matches'})
            self.assertTrue(all(c['detail'].startswith(('Lifted', 'Kept')[variant]) for c in checks))
        capped = expected(case, 'frames', 1)
        self.assertGreater(int(capped[0]['action']['stateGasReservoir'], 16), 0)
        # The child receives all that is left once its own account is paid for.
        self.assertEqual(int(capped[1]['action']['stateGasReservoir'], 16), int(capped[0]['action']['stateGasReservoir'], 16) - 183600)

    def test_frames_and_steps_follow_one_budget_split(self):
        case = CASES['fork/call-reservoir']
        for frames, steps in [(0, 1), (1, 0)]:
            mixed = response(case, expected(case, 'frames', frames), expected(case, 'steps', steps))
            self.assertEqual(verdicts(case, mixed), {'H10': 'change_needed', 'H20': 'matches', 'H21': 'matches'})
        # A child frame's steps belong to the same split as the root's.
        steps = expected(case, 'steps', 0)
        next(s for s in steps if 'sub' in s)['sub'] = next(s for s in expected(case, 'steps', 1) if 'sub' in s)['sub']
        self.assertEqual(verdicts(case, response(case, expected(case, 'frames', 0), steps))['H20'], 'change_needed')

    def test_a_child_frame_step_is_held_to_the_model(self):
        for name in ['fork/call-create-revert', 'fork/call-create-deposit', 'fork/call-reservoir']:
            with self.subTest(name):
                case = CASES[name]
                steps = expected(case, 'steps')
                push = next(s for s in next(s for s in steps if 'sub' in s)['sub'] if s['op'].startswith('PUSH'))
                push['stateGasCost'] = 999999
                self.assertEqual(verdicts(case, response(case, expected(case, 'frames'), steps)),
                                 {'H10': 'matches', 'H20': 'change_needed', 'H21': 'change_needed'})

    def test_before_the_fork_every_state_gas_member_must_be_absent(self):
        case, twin = CASES['before/call-sstore-new'], CASES['fork/call-sstore-new']
        frames = [{k: v for k, v in f.items()} for f in expected(case, 'frames')]
        plain = response(case, frames, expected(case, 'omits-zero'))
        self.assertEqual(set(verdicts(case, plain).values()), {'matches'})
        carried = response(case, expected(twin, 'frames'), expected(twin, 'steps'))
        self.assertEqual(verdicts(case, carried), {'H10': 'change_needed', 'H21': 'change_needed'})

    def test_the_member_check_admits_the_state_cost_only_from_the_fork(self):
        twin = CASES['fork/call-sstore-new']
        observation = response(twin, expected(twin, 'frames'), expected(twin, 'steps'))
        members = lambda case: [c['status'] for c in evaluate(case, observation, {}) if c['topic'] == 'H21']
        self.assertEqual(members(twin), ['matches'])
        self.assertEqual(members(CASES['before/call-sstore-new']), ['change_needed'])

    def test_a_mined_call_enters_with_an_empty_reservoir_from_the_fork(self):
        root = lambda **action: {'status': 'result', 'response': {'jsonrpc': '2.0', 'id': 1, 'result': [
            {'type': 'call', 'traceAddress': [], 'subtraces': 0, 'action': action, 'result': {'gasUsed': '0x1', 'output': '0x'}}]}}
        # 100000 gas less the sender, the recipient touch, the value transfer and twelve nonzero calldata bytes.
        gas = hex(100000 - 12000 - 3000 - 6000 - 12*16)
        fork, before = CASES['fork/transaction-call'], CASES['before/transaction-call']
        self.assertEqual(verdicts(fork, root(gas=gas, stateGasReservoir='0x0')), {'H10': 'matches'})
        self.assertEqual(verdicts(fork, root(gas=gas)), {'H10': 'change_needed'})
        self.assertEqual(verdicts(before, root(gas=gas)), {'H10': 'matches'})
        self.assertEqual(verdicts(before, root(gas=gas, stateGasReservoir='0x0')), {'H10': 'change_needed'})

    def test_the_failed_creation_precheck_has_a_frame_only_before_the_fork(self):
        root = {'type': 'create', 'traceAddress': [], 'action': {}, 'result': {}}
        attempt = {'type': 'create', 'traceAddress': [0], 'subtraces': 0, 'error': 'Out of gas', 'action': {}}
        alone = response(CASES['fork/call-create-precheck'], [dict(root, subtraces=0)], [])
        both = response(CASES['fork/call-create-precheck'], [dict(root, subtraces=1), attempt], [])
        self.assertEqual(verdicts(CASES['fork/call-create-precheck'], alone), {'H09': 'matches'})
        self.assertEqual(verdicts(CASES['fork/call-create-precheck'], both), {'H09': 'change_needed'})
        self.assertEqual(verdicts(CASES['before/call-create-precheck'], both), {'H09': 'matches'})
        self.assertEqual(verdicts(CASES['before/call-create-precheck'], alone), {'H09': 'change_needed'})


if __name__ == '__main__':
    unittest.main()

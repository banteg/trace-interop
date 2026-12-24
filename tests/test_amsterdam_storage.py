import gzip
import hashlib
import json
import unittest
from copy import deepcopy

from scripts.check_amsterdam_storage import (
    CASE,
    EVIDENCE,
    LIMIT,
    REFERENCE,
    REQUEST,
    execution_cap_mode,
    expected,
    fixture,
)
from trace_interop.fixtures import summarize


def read(path):
    return json.loads(path.read_text())


class AmsterdamStorageTests(unittest.TestCase):
    def read_result(self, case, details, request):
        span = case['summaryResult']['log']
        lines = details[span['begin']:span['end']].splitlines()
        self.assertEqual(json.loads(lines[0].removeprefix(b'>>')), request)
        return json.loads(lines[1].removeprefix(b'<<'))['result']

    def test_original_call(self):
        self.assertEqual(LIMIT, 30_000_000)
        self.assertEqual(execution_cap_mode(REFERENCE), 'lifted')
        ops = REFERENCE['vmTrace']['ops']
        self.assertEqual(len(ops), 23)
        self.assertTrue(all(op['sub'] is None for op in ops))
        self.assertEqual([(op['op'], op['pc'], op['cost'], op['stateGasCost'])
                          for op in ops if 'stateGasCost' in op], [('SSTORE', 14, 12_100, 97_920)])
        self.assertEqual(sum(op['cost'] for op in ops), 25_776)

    def test_below_cap_does_not_identify_a_client_preference(self):
        _, revised = fixture(EVIDENCE/'candidate.io')
        self.assertEqual(revised, expected(1_000_000, capped=True))
        self.assertEqual(revised, expected(1_000_000, capped=False))
        self.assertEqual(execution_cap_mode(revised, 1_000_000), 'below cap')

    def test_reject_mixed_budgets_and_wrong_charges(self):
        for capped in (True, False):
            other = expected(LIMIT, not capped)
            for change in ('frame', 'step', 'charge', 'missing step'):
                with self.subTest(capped=capped, change=change):
                    result = expected(LIMIT, capped)
                    ops = result['vmTrace']['ops']
                    if change == 'frame':
                        result['trace'] = other['trace']
                    elif change == 'step':
                        ops[-1] = other['vmTrace']['ops'][-1]
                    elif change == 'charge':
                        next(op for op in ops if 'stateGasCost' in op)['stateGasCost'] += 1
                    else:
                        ops.pop()
                    with self.assertRaises(ValueError):
                        execution_cap_mode(result)

    def test_hive_storage_replays(self):
        builds = {row['client'] + '_' + row['nametag'] for row in read(EVIDENCE/'clients.yaml')}
        fixtures = (EVIDENCE/'fixtures.txt').read_text().splitlines()
        self.assertEqual((len(builds), len(fixtures)), (5, 26))
        summary = read(EVIDENCE/'summary.json')
        for label, limit in [('original', LIMIT), ('candidate', 1_000_000)]:
            folder = EVIDENCE/label
            source = EVIDENCE/(label+'.io')
            request, reference = fixture(source)
            expected_request = deepcopy(REQUEST)
            expected_request['params'][0]['gas'] = hex(limit)
            self.assertEqual(request, expected_request)
            self.assertEqual(reference, expected(limit, capped=False))
            files = {path: sha for sha, path in (row.split() for row in (folder/'images.sha256').read_text().splitlines())}
            self.assertEqual(set(files), {'tests/'+f+'.io' for f in fixtures} | {'rpc-compat', 'refs-openrpc.json'})
            self.assertEqual(files.pop('tests/'+CASE+'.io'), hashlib.sha256(source.read_bytes()).hexdigest())
            if label == 'original':
                baseline = files
            else:
                self.assertEqual(files, baseline)
            suite = read(folder/'suite.json')
            self.assertEqual(set(suite['clientVersions']), builds)
            outcomes = summarize(suite, fixtures, builds)['builds']
            details = gzip.decompress((folder/'details.log.gz').read_bytes())
            for client in sorted(builds):
                with self.subTest(label=label, client=client):
                    suffix = ' ('+client+')'
                    cases = [c for c in suite['testCases'].values() if c['name'].endswith(suffix)]
                    self.assertEqual(len(cases), 36)
                    setup = [c for c in cases if c['name'].startswith('testing_')]
                    self.assertEqual(len(setup), 9)
                    self.assertTrue(all(c['summaryResult']['pass'] for c in setup))
                    launch, = [c for c in cases if c['name'] == 'client launch'+suffix]
                    self.assertTrue(launch['summaryResult']['pass'])
                    case, = [c for c in cases if c['name'] == CASE+suffix]
                    result = self.read_result(case, details, request)
                    choice = execution_cap_mode(result, limit)
                    self.assertEqual(outcomes[client]['failed'], [CASE] if choice == 'capped' else [])
                    reported = summary[label]['builds'][client]
                    self.assertEqual(choice, reported['policy'])
                    action = result['trace'][0]['action']
                    last = result['vmTrace']['ops'][-1]['ex']
                    self.assertEqual(int(action['gas'], 16), reported['entry_execution'])
                    self.assertEqual(int(action['stateGasReservoir'], 16), reported['entry_reservoir'])
                    self.assertEqual(last['used'], reported['last_execution'])
                    self.assertEqual(last.get('stateUsed', 0), reported['last_reservoir'])
                    self.assertEqual(outcomes[client], {key: reported[key] for key in outcomes[client]})

    def test_rejected_call_is_separate_from_the_26(self):
        folder = EVIDENCE/'rejected'
        name = 'trace-call-amsterdam-rejected-value'
        request, reference = fixture(EVIDENCE/(name+'.io'))
        builds = read(EVIDENCE/'summary.json')['rejected']['builds']
        suite = read(folder/'suite.json')
        self.assertEqual(set(builds), set(suite['clientVersions']))
        details = gzip.decompress((folder/'details.log.gz').read_bytes())
        for client, recorded in builds.items():
            with self.subTest(client=client):
                case, = [c for c in suite['testCases'].values() if c['name'] == f'trace_call/{name} ({client})']
                result = self.read_result(case, details, request)
                self.assertEqual(case['summaryResult']['pass'], recorded['matches_generator'])
                self.assertEqual(result == reference, recorded['matches_generator'])
                call, = [op for op in result['vmTrace']['ops'] if op['op'] == 'CALL']
                self.assertEqual(call['cost'], 114_300)
                self.assertEqual(call['ex']['used'], 779_329)
                self.assertEqual(result['trace'][0]['result']['stateGasUsed'], '0x0')
                self.assertEqual(call.get('stateGasCost'), recorded['stateGasCost'])
                call['stateGasCost'] = 183_600
                self.assertEqual(result, reference)

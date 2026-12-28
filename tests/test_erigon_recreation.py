"""Check the independent Shanghai control and the recorded release discrepancy."""
import unittest

from trace_interop.chain_model import load_chain
from trace_interop.cli import ROOT, load_observations, read, sha, verify_evidence
from trace_interop.scenarios import verify_setup

BASE = ROOT/'evidence/2026-12-26/erigon-recreation'
CHAIN = BASE/'chain'
BUILDS = BASE/'source-builds'
ANVIL = BASE/'anvil'
RUNS = (BASE/'replay', BASE/'other-clients', BUILDS/'replay', ANVIL)
ZERO = '0x'+'0'*64
SEVEN = ZERO[:-1]+'7'
STALE = {'erigon_previous', 'erigon_release', 'erigon_baseline'}
COMMITS = {
    'erigon_baseline': '8f5ef1759925d24fe6bbee31d08b962e67bde46a',
    'erigon_patched': '9973f077af1db8cf55dc3048182ff661403bc1b6',
    'erigon_merged': 'de420f329a3b98e811d01ee7247e825173ca3be6',
}


class RecreationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clients = {}
        cls.obs = {}
        for run in RUNS:
            verify_evidence(run)
            cls.clients.update(read(run/'manifest.json')['clients'])
            for case, replies in load_observations(run).items():
                cls.obs.setdefault(case, {}).update(replies)
        cls.setup = read(CHAIN/'setup.json')
        cls.block = load_chain(CHAIN/'chain.rlp')['0x2']

    def result(self, case, client):
        return self.obs[case][client]['response']['result']

    def test_frozen_inputs_and_import(self):
        original = read(RUNS[0]/'manifest.json')
        self.assertEqual(original['clients'], read(BASE/'clients.lock.json')['clients'])
        self.assertEqual(original['driver_sha256'], sha(BASE/'capture.py'))
        for name, digest in original['inputs'].items():
            self.assertEqual(sha(CHAIN/name), digest)
        pins = read(ROOT/'evidence/2026-12-23/eval/clients.lock.json')['clients']
        older = read(ROOT/'evidence/2026-12-10/eval/clients.lock.json')['clients']
        expected = pins | {'erigon_previous': older['erigon_release']}
        builds = read(BUILDS/'clients.lock.json')['clients']
        self.assertEqual({k: v['source']['commit'] for k, v in builds.items()}, COMMITS)
        self.assertEqual(read(BUILDS/'replay/manifest.json')['clients'], builds)
        self.assertEqual(self.clients, expected | builds)
        self.assertLess(self.block['timestamp'], read(CHAIN/'genesis.json')['config']['cancunTime'])
        seen = set()
        for run in RUNS:
            manifest = read(run/'manifest.json')
            self.assertTrue(seen.isdisjoint(manifest['clients']))
            seen.update(manifest['clients'])
            for key in ('inputs', 'runner_sha256', 'source_commit'):
                self.assertEqual(manifest[key], original[key])
            if run != ANVIL:
                for key in ('selected_cases', 'head', 'driver_sha256', 'hive_commit'):
                    self.assertEqual(manifest[key], original[key])
            self.assertFalse(manifest['source_dirty'])
            self.assertNotIn(str(run.relative_to(ROOT)), read(ROOT/'reports.lock.json')['runs'])
            summary = read(run/'summary.json')
            self.assertTrue(summary['complete'])
            self.assertEqual(summary['eligible'], dict.fromkeys(manifest['clients'], True))
            self.assertEqual(summary['exchange_count'], 26 * len(manifest['clients']))
            for client in manifest['clients']:
                ok, detail = verify_setup(manifest, {}, self.obs, client, summary['launches'])
                self.assertTrue(ok, detail)
        for client in self.clients:
            if client in COMMITS:
                self.assertIn(COMMITS[client][:8], self.result('_control/version', client))
            self.assertEqual(self.result('_control/block', client)['hash'], self.block['hash'])
            code = read(CHAIN/'genesis.json')['alloc'][self.setup['target'][2:]]['code']
            self.assertEqual(self.result('_control/code', client), code)
            self.assertEqual(self.result('control/read-before', client)[0]['output'], SEVEN)
            for n in (1, 2):
                self.assertEqual(self.result(f'_control/slot-{n}', client), SEVEN)
            for i, tx in enumerate(self.block['transactions']):
                receipt = self.result(f'_control/receipt/{i}', client)
                self.assertEqual(receipt['transactionHash'], tx['hash'])
                self.assertEqual(receipt['blockHash'], self.block['hash'])
                self.assertEqual(receipt['status'], '0x1')
                self.assertEqual(int(receipt['gasUsed'],16), (26017, 57688, 43156)[i % 3])

    def test_anvil_reproduces_the_shanghai_prefix(self):
        manifest = read(ANVIL/'manifest.json')
        self.assertEqual(manifest['driver_sha256'], sha(BASE/'capture_anvil.py'))
        self.assertEqual(set(manifest['clients']), {'anvil_release', 'anvil_development'})
        self.assertEqual(manifest['replica'].keys(), manifest['clients'].keys())
        genesis = read(CHAIN/'genesis.json')
        self.assertEqual(genesis['config'].pop('cancunTime'), 50)
        self.assertEqual(genesis['config'].pop('pragueTime'), 60)
        self.assertEqual(read(ANVIL/'chain/genesis.json'), genesis)
        prefix = ANVIL/'chain/chain.rlp'
        self.assertTrue((CHAIN/'chain.rlp').read_bytes().startswith(prefix.read_bytes()))
        blocks = load_chain(prefix)
        self.assertEqual(list(blocks), ['0x1', '0x2', '0x3', '0x4'])
        self.assertLess(blocks['0x4']['timestamp'], 50)
        self.assertEqual(manifest['head']['hash'], blocks['0x4']['hash'])
        cases = read(RUNS[0]/'manifest.json')['selected_cases']
        next(c for c in cases if c['name'] == '_control/head')['request']['params'][0] = '0x4'
        self.assertEqual(manifest['selected_cases'], cases)
        for record in manifest['replica'].values():
            self.assertEqual(record['blocks'], [
                dict(number=n, hash=block['hash'], same_hash=True, differs=[]) for n, block in blocks.items()
            ])
            self.assertTrue(all(a == b for a, b in record['hashes'].items()))

    def check_write(self, row, stale, mode, receipt=None):
        expected = SEVEN if stale else ZERO
        self.assertEqual(row['output'], expected)
        gas = 43156 - (19900 if stale else 0)
        if mode != 'diff':
            frame = row['trace'][0]['result']
            self.assertEqual(frame['output'], expected)
            self.assertEqual(int(frame['gasUsed'],16), gas - 21016)
        if mode == 'trace':
            return
        diff = row['stateDiff']
        slot = diff.get(self.setup['target'], {}).get('storage', {})
        self.assertEqual(slot, {} if stale else {ZERO: {'*': {'from': ZERO, 'to': SEVEN}}})
        if receipt:
            delta = diff[self.setup['sender']]['balance']['*']
            price = int(receipt['effectiveGasPrice'],16)
            self.assertEqual(price, self.block['base_fee'] + 10**9)
            self.assertEqual(int(delta['from'],16) - int(delta['to'],16), gas * price)
            tip = diff[self.block['miner']]['balance']['*']
            self.assertEqual(int(tip['to'],16) - int(tip['from'],16), gas * 10**9)

    def test_recreated_slot_in_individual_block_and_bundle_replay(self):
        for client in self.clients:
            for i in (2, 5):
                receipt = self.result(f'_control/receipt/{i}', client)
                self.check_write(self.result(f'single/{i}', client), False, 'both', receipt)
                for mode in ('trace', 'diff', 'both'):
                    with self.subTest(client=client, index=i, mode=mode):
                        stale = client in STALE and mode != 'trace'
                        block = self.result('block/'+mode, client)
                        bundle = self.result('many/'+mode, client)
                        for rows in (block, bundle):
                            self.assertEqual(len(rows), 6)
                            self.assertEqual(rows[i-1]['output'], '0x'+'00'*12+self.setup['target'][2:])
                        self.assertEqual(block[i]['transactionHash'], receipt['transactionHash'])
                        self.check_write(block[i], stale and i == 5, mode, receipt)
                        self.check_write(bundle[i], stale, mode)

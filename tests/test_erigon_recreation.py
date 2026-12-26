"""Check the independent Shanghai control and the recorded release discrepancy."""
import unittest

from trace_interop.chain_model import load_chain
from trace_interop.cli import ROOT, load_observations, read, sha, verify_evidence
from trace_interop.scenarios import verify_setup

BASE = ROOT/'evidence/2026-12-26/erigon-recreation'
CHAIN = BASE/'chain'
RUN = BASE/'replay'
ZERO = '0x'+'0'*64
SEVEN = ZERO[:-1]+'7'
RELEASES = {'erigon_previous', 'erigon_release'}


class RecreationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        verify_evidence(RUN)
        cls.obs = load_observations(RUN)
        cls.setup = read(CHAIN/'setup.json')
        cls.block = load_chain(CHAIN/'chain.rlp')['0x2']
        cls.clients = read(BASE/'clients.lock.json')['clients']

    def result(self, case, client):
        return self.obs[case][client]['response']['result']

    def test_frozen_inputs_and_import(self):
        manifest = read(RUN/'manifest.json')
        self.assertEqual(manifest['driver_sha256'], sha(BASE/'capture.py'))
        for name, digest in manifest['inputs'].items():
            self.assertEqual(sha(CHAIN/name), digest)
        self.assertFalse(manifest['source_dirty'])
        self.assertEqual(manifest['clients'], self.clients)
        pins = read(ROOT/'evidence/2026-12-23/eval/clients.lock.json')['clients']
        older = read(ROOT/'evidence/2026-12-10/eval/clients.lock.json')['clients']
        self.assertEqual(self.clients, {**{k: pins[k] for k in ('erigon_release','erigon_development','go-ethereum_release')},
                                        'erigon_previous': older['erigon_release']})
        self.assertNotIn(str(RUN.relative_to(ROOT)), read(ROOT/'reports.lock.json')['runs'])
        self.assertLess(self.block['timestamp'], read(CHAIN/'genesis.json')['config']['cancunTime'])
        summary = read(RUN/'summary.json')
        self.assertTrue(summary['complete'])
        self.assertEqual(summary['exchange_count'], 104)
        for client in self.clients:
            ok, detail = verify_setup(manifest, {}, self.obs, client, summary['launches'])
            self.assertTrue(ok, detail)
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
                        stale = client in RELEASES and mode != 'trace'
                        block = self.result('block/'+mode, client)
                        bundle = self.result('many/'+mode, client)
                        for rows in (block, bundle):
                            self.assertEqual(len(rows), 6)
                            self.assertEqual(rows[i-1]['output'], '0x'+'00'*12+self.setup['target'][2:])
                        self.assertEqual(block[i]['transactionHash'], receipt['transactionHash'])
                        self.check_write(block[i], stale and i == 5, mode, receipt)
                        self.check_write(bundle[i], stale, mode)

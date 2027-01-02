"""Mutations of the retained boundary responses must fail the decision that owns the defect."""
from copy import deepcopy
from collections import defaultdict
from functools import lru_cache
import json
import re
import subprocess
import sys
import unittest

from trace_interop.cli import ROOT, load_observations, log_bytes, read, sha, verify_evidence
from trace_interop.chain_model import decode_transaction
from trace_interop.coverage import supplement
from trace_interop.fixtures import summarize
from trace_interop.probes import assess
from trace_interop.presentation import fix_verified, verdict
from trace_interop.report import assess_runs, result_validator, run_context
from trace_interop.replica import exchanges
from trace_interop.rules import evaluate
from trace_interop.scenarios import verify_setup
from trace_interop import state_gas

BASE = ROOT/'evidence/2026-12-11/supplement'
GETH = 'go-ethereum_trace'


@lru_cache(None)
def capture(corpus):
    d = BASE/corpus
    verify_evidence(d)
    manifest = read(d/'manifest.json')
    return manifest, run_context(ROOT, manifest), load_observations(d), read(d/'summary.json')


def sample(corpus, name, client=GETH):
    manifest, context, obs, _ = capture(corpus)
    limits = manifest.get('rpc_limits', {}).get(manifest['clients'][client]['client'], {})
    case = next(c for c in context['cases'] if c['name'] == name)
    peers = {n: builds.get(client, {}) for n, builds in obs.items()}
    return dict(case, context=dict(context, _limits=limits)), deepcopy(peers[name]), peers


def result(o):
    return o['response']['result']


def failed(case, obs, peers, topics=None):
    checks = (supplement(case, obs, peers, evaluate(case, obs, peers, invalid_params=[]), topics)
              if topics else assess(case, obs, peers))
    return {c['topic'] for c in checks if c['status'] not in ('matches', 'not_applicable', 'control', 'observation')}


class BoundaryTests(unittest.TestCase):
    def test_reth_displaced_hash_repeats_keep_both_outcomes(self):
        root = ROOT/'evidence/2026-12-23'
        original = read(root/'eval/reorg-safe/manifest.json')
        builds = ('reth_release', 'reth_development')
        for number in range(1, 6):
            run = root/'reth-h33'/str(number)/'reorg-safe'
            verify_evidence(run)
            manifest = read(run/'manifest.json')
            self.assertEqual(manifest['clients'], {c: original['clients'][c] for c in builds})
            self.assertEqual(manifest['selected_cases'], original['selected_cases'])
            self.assertNotIn(str(run.relative_to(ROOT)), read(ROOT/'reports.lock.json')['runs'])
            context, raw = run_context(ROOT, manifest), load_observations(run)
            summary = read(run/'summary.json')
            self.assertTrue(summary['complete'])
            self.assertEqual(summary['exchange_count'], 130)
            for client in builds:
                with self.subTest(run=number, client=client):
                    self.assertTrue(verify_setup(manifest, context, raw, client, summary['launches'])[0])
                    call = raw['after/call-hash-a-canonical'][client]['response']
                    if client == 'reth_release':
                        self.assertIn('result', call)
                    else:
                        self.assertEqual(call['error']['code'], -32001)
                    self.assertEqual(raw['after/many-hash-a-canonical'][client]['response']['error']['code'], -32001)
                    response = raw['after/filter-hash-a'][client]['response']
                    if client == 'reth_release' and number in (1, 2, 4):
                        self.assertEqual(response['result'], [])
                    else:
                        self.assertEqual(response['error']['code'], -32001)

    def test_besu_range_benchmark(self):
        root = ROOT/'evidence/2026-12-22/besu-10953'
        # Recompute from individual requests, including the digest and range checks.
        summary = subprocess.check_output(
            [sys.executable, 'analyze.py', 'timings.jsonl'], cwd=root, text=True)
        self.assertEqual(summary, (root/'results.txt').read_text())

    def test_besu_rolling_replay(self):
        root = ROOT/'evidence/2026-12-22/besu-10953/rolling'
        subprocess.run([sys.executable, 'check.py'], cwd=root, check=True, capture_output=True)
        summary = subprocess.check_output(
            [sys.executable, 'analyze.py', 'timings.jsonl'], cwd=root, text=True)
        self.assertEqual(summary, (root/'results.txt').read_text())
        original = {r['window']: r['full_sha256'] for line in
                    (root.parent/'timings.jsonl').read_text().splitlines()
                    if 'window' in (r := json.loads(line))}
        for line in (root/'timings.jsonl').read_text().splitlines()[1:]:
            row = json.loads(line)
            self.assertEqual(row['full_sha256'], original[row['window']])

    def test_nimbus_hive_namespaces(self):
        root = ROOT/'evidence/2026-12-22/nimbus-hive/replays'
        verify_evidence(root)
        manifest = read(root/'manifest.json')
        runs = manifest['runs']
        self.assertEqual(runs['baseline']['image_id'], runs['patched']['image_id'])
        self.assertEqual(runs['patched']['image_id'], runs['traceonly']['image_id'])
        spec = read(ROOT/'evidence/2026-12-20/fixtures/summary.json')
        self.assertEqual(manifest['spec'], spec['spec']['commit'])
        mismatches = {
            'trace_call/trace-call-amsterdam-create-state-gas',
            'trace_call/trace-call-amsterdam-state-gas',
            'trace_call/trace-call-create-vm-trace',
            'trace_rawTransaction/trace-raw-transfer',
        }
        for name in ('baseline', 'patched', 'traceonly', 'latest', 'release'):
            with self.subTest(run=name):
                self.assertEqual(runs[name]['adapter_applied'], name != 'baseline')
                cases = read(root/f'{name}.json')
                log = log_bytes(root/f'{name}.log')
                trace = {k for k in cases if k.startswith('trace_')}
                self.assertEqual(trace, set(spec['fixtures']))
                unavailable = name in ('baseline', 'release')
                self.assertEqual({k for k in trace if not cases[k]['pass']}, trace if unavailable else mismatches)
                for case in trace:
                    span = cases[case]['log']
                    lines = log[span['begin']:span['end']].splitlines()
                    reply, = [json.loads(line[2:]) for line in lines if line.startswith(b'<<')]
                    self.assertEqual(reply.get('error', {}).get('code') == -32601, unavailable)
                testing = [v['pass'] for k, v in cases.items() if k.startswith('testing_')]
                self.assertEqual(len(testing), 0 if name == 'traceonly' else 9)
                self.assertEqual(sum(testing), 0 if name in ('baseline', 'traceonly') else 3)

    def test_nimbus_truncated_push_words(self):
        root = ROOT/'evidence/2026-12-21'
        client = 'nimbus-el_development'
        corpus = 'probes-prague'
        pinned = root/'recapture'/corpus
        updated = root/'nimbus'/corpus
        builds, checks = self.source_checks(root/'nimbus', [corpus])
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs']
                  if p['url'] == 'https://github.com/status-im/nimbus-eth1/pull/5364')
        self.assertEqual(builds[client]['labels']['org.opencontainers.image.revision'], pr['uptake']['merge_commit'])
        self.assertTrue(fix_verified(pr, checks[client]))

        def requests(folder):
            return {case['name']: case['request'] for case in read(folder/'manifest.json')['selected_cases']}

        verify_evidence(pinned)
        original = requests(ROOT/'evidence/2026-12-10/eval'/corpus)
        sent = requests(pinned)
        self.assertEqual({k: sent[k] for k in original}, original)
        focused = requests(updated)
        self.assertEqual({k: sent[k] for k in focused}, focused)
        cases = {
            'vm-push2-short': ('0x12', '0x1200'),
            'vm-push32-short': ('0x'+'aa'*31, '0x'+'aa'*31+'00'),
            'vm-push32-empty': ('0x0', '0x0'),
        }
        self.assertEqual(sent.keys()-original.keys(), cases.keys())
        self.assertEqual(set(pr['verified_cases']), {f'{corpus}/{name}' for name in cases})
        for run, column in [(pinned, 0), (updated, 1)]:
            observations = load_observations(run)
            for name, pair in cases.items():
                steps = result(observations[name][client])['vmTrace']['ops']
                self.assertEqual(steps[-1]['ex']['push'], [pair[column]])

    def test_nimbus_master_restores_transaction_lookups_after_both_reorgs(self):
        root = ROOT/'evidence/2026-12-25/nimbus'
        fields = {'reorg-safe': ('tail-receipt', 'get-tail', 'transaction-tail', 'replay-tail'),
                  'reinclude': ('receipt', 'get', 'transaction', 'replay')}
        builds, checks = self.source_checks(root, fields)
        client = 'nimbus-el_development'
        self.assertEqual(builds[client]['labels']['org.opencontainers.image.revision'],
                         '7816d42f9630e5636abb1cdff3ff489e437eb44f')
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/5404'))
        self.assertTrue(fix_verified(pr, checks[client]))
        for corpus, keys in fields.items():
            obs = load_observations(root/corpus)
            for key in keys:
                a, b, restored = (result(obs[f'{phase}/{key}'][client]) for phase in ('before', 'after', 'restored'))
                self.assertTrue(a)
                self.assertNotEqual(a, b)
                self.assertEqual(b is None, corpus == 'reorg-safe')
                self.assertEqual(restored, a)

    def test_nimbus_replay_applies_block_system_calls(self):
        root = ROOT/'evidence/2026-12-25/preamble'
        base, patch = 'nimbus-el_development', 'nimbus-el_patched'
        corpora = ('mined-probes', 'transition')
        builds, checks = self.source_checks(root, corpora)
        self.assertEqual(builds[base], read(root.parent/'nimbus/clients.lock.json')['clients'][base])
        self.assertEqual(builds[patch]['source']['commit'], '7e878390a7af0805a0d2fe2cb798e5af35aa944f')
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/5415'))
        self.assertFalse(fix_verified(pr, checks[base]))
        self.assertTrue(fix_verified(pr, checks[patch]))
        changed = set()
        for corpus in corpora:
            for case, pair in load_observations(root/corpus).items():
                if case != '_control/version' and pair[base]['response'] != pair[patch]['response']:
                    changed.add(f'{corpus}/{case}')
        self.assertEqual(changed, set(pr['verified_cases']))
        obs = load_observations(root/'mined-probes')
        for name, slot in (('beacon-root-read', 'beacon-buffer-root'), ('history-read', 'history-buffer-parent')):
            expected = result(obs['_control/'+slot][base])
            self.assertNotEqual(result(obs['replay-'+name][base])['output'], expected)
            self.assertEqual(result(obs['replay-'+name][patch])['output'], expected)

    def test_nimbus_master_includes_both_replay_fixes(self):
        root = ROOT/'evidence/2026-12-29/nimbus'
        client = 'nimbus-el_development'
        corpora = ('reorg-safe', 'reinclude', 'mined-probes', 'transition', 'probes-forks', 'h30')
        builds, checks = self.source_checks(root, corpora)
        self.assertEqual(builds[client]['labels']['org.opencontainers.image.revision'],
                         '848248e091876c2f9dd2e1534473bb69ecd3a7d8')
        fixes = read(ROOT/'decisions/fixes.json')['prs']
        for number, expected in [(5404, True), (5415, True), (5437, False)]:
            pr = next(p for p in fixes if p['url'].endswith(f'/{number}'))
            self.assertEqual(fix_verified(pr, checks[client]), expected)
        for corpus in corpora:
            verify_evidence(root/corpus)
        for corpus in ('mined-probes', 'transition'):
            old = load_observations(ROOT/'evidence/2026-12-25/preamble'/corpus)
            current = load_observations(root/corpus)
            self.assertEqual(current.keys(), old.keys())
            for case in current.keys() - {'_control/version'}:
                self.assertEqual(current[case][client]['response'], old[case]['nimbus-el_patched']['response'], case)

    def test_nimbus_genesis_reward(self):
        root = ROOT/'evidence/2026-12-29/genesis'
        base, patch = 'nimbus-el_baseline', 'nimbus-el_patched'
        corpora = ('probes-forks', 'h30')
        builds, checks = self.source_checks(root, corpora)
        self.assertEqual(builds[base]['source']['commit'], 'd74de292607200512f5adc7edc712615fc197aee')
        self.assertEqual(builds[patch]['source']['commit'], 'abd740203ca1f59ee299351d4634f1a797bc7b56')
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/5437'))
        self.assertFalse(fix_verified(pr, checks[base]))
        self.assertTrue(fix_verified(pr, checks[patch]))
        changed = set()
        for corpus in corpora:
            verify_evidence(root/corpus)
            for case, pair in load_observations(root/corpus).items():
                if case != '_control/version' and pair[base]['response'] != pair[patch]['response']:
                    changed.add(f'{corpus}/{case}')
        self.assertEqual(changed, set(pr['verified_cases']))
        obs = load_observations(root/'probes-forks')
        for case in ('genesis-block', 'genesis-filter', 'genesis-range-rewards'):
            first, *rest = result(obs[case][base])
            self.assertEqual(first['blockNumber'], 0)
            self.assertEqual(int(first['action']['value'], 16), 5 * 10**18)
            self.assertEqual([item['blockNumber'] for item in rest], [1, 2] if case == 'genesis-range-rewards' else [])
            self.assertEqual(result(obs[case][patch]), rest)

    def test_nimbus_master_genesis_and_pruned_state(self):
        root = ROOT/'evidence/2026-12-30'
        client = 'nimbus-el_development'
        corpora = ('reorg-safe', 'reinclude', 'mined-probes', 'transition', 'probes-forks', 'h30')
        builds, checks = self.source_checks(root/'nimbus', (*corpora, 'pruned-long'))
        old_builds, old_checks = self.source_checks(root/'previous', ['pruned-long'])
        self.assertEqual(builds[client]['labels']['org.opencontainers.image.revision'],
                         'b9afdb60a9de21777a30186ac3cde942f88afbc2')
        earlier = ROOT/'evidence/2026-12-29'
        self.assertEqual(old_builds, read(earlier/'nimbus/clients.lock.json')['clients'])
        fixes = {int(p['url'].split('/')[-1]): p for p in read(ROOT/'decisions/fixes.json')['prs']
                 if p['client'] == 'nimbus'}
        for number in (5404, 5415, 5437, 5439):
            self.assertTrue(fix_verified(fixes[number], checks[client]), number)
        self.assertFalse(fix_verified(fixes[5439], old_checks[client]))
        for corpus in (*corpora, 'pruned-long'):
            current = root/'nimbus'/corpus
            previous = root/'previous'/corpus if corpus == 'pruned-long' else earlier/'nimbus'/corpus
            verify_evidence(current)
            verify_evidence(previous)
            self.assertEqual(read(current/'manifest.json')['selected_cases'],
                             read(previous/'manifest.json')['selected_cases'])
            before, after = load_observations(previous), load_observations(current)
            self.assertEqual(before.keys(), after.keys())
            changed = {f'{corpus}/{case}' for case in before.keys() - {'_control/version'}
                       if before[case][client]['response'] != after[case][client]['response']}
            expected = {case for number in (5437, 5439) for case in fixes[number]['verified_cases']
                        if case.startswith(corpus+'/')}
            self.assertEqual(changed, expected)
            if corpus in ('probes-forks', 'h30'):
                pr = load_observations(earlier/'genesis'/corpus)
                for case in after.keys() - {'_control/version'}:
                    self.assertEqual(after[case][client]['response'], pr[case]['nimbus-el_patched']['response'], case)

    def test_nimbus_first_trace_release_and_master(self):
        root = ROOT/'evidence/2027-01-02/nimbus'
        stable, dev = 'nimbus-el_release', 'nimbus-el_development'
        builds = read(root/'clients.lock.json')['clients']
        self.assertEqual(builds[stable]['requested'], 'statusim/nimbus-eth1:v0.4.6')
        self.assertEqual(builds[dev]['labels']['org.opencontainers.image.revision'],
                         '13dfe14f5523b61dceb2f8f1cc537b8a2a5b24cd')
        matrix = ROOT/'evidence/2026-12-23/eval'
        runs = [root/r['corpus'] for r in read(matrix/'matrix.json') if r['corpus'] != 'pruned']
        self.assertEqual(len(runs), 30)
        for run in runs:
            verify_evidence(run)
            manifest = read(run/'manifest.json')
            self.assertFalse(manifest['source_dirty'])
            self.assertEqual(manifest['clients'], builds)
            self.assertEqual(manifest['selected_cases'], read(matrix/run.name/'manifest.json')['selected_cases'])
            summary = read(run/'summary.json')
            self.assertTrue(summary['complete'])
            self.assertEqual(summary['eligible'], {stable: True, dev: True})
            self.assertIn('v0.4.6-ad21a1ef/', summary['versions'][stable])
            self.assertIn('v0.4.6-13dfe14f/', summary['versions'][dev])

        methods = {m['name']: m for m in read(ROOT/'spec/trace-openrpc.json')['methods']}
        pinned = (read(ROOT/'spec.lock.json'), methods,
                  {n: result_validator(m['result']['schema']) for n, m in methods.items()}, {})
        decisions = {x['id']: x for x in read(ROOT/'decisions/ledger.json')['items']}
        records, checks = assess_runs(ROOT, runs, ROOT/'reports', decisions, pinned)[:2]
        self.assertTrue(all(r['eligible'] for r in records))
        fixes = {int(p['url'].split('/')[-1]): p for p in read(ROOT/'decisions/fixes.json')['prs']
                 if p['client'] == 'nimbus'}
        for client in (stable, dev):
            returned = {r['method'] for r in records if r['client'] == client and r['status'] == 'result'}
            self.assertTrue(methods.keys() <= returned)
            self.assertEqual(sum(r['client'] == client for r in records), 2168)
            differs = {t for t in decisions if verdict(checks[client][t]) == 'Differs'}
            self.assertEqual(differs, {'H06', 'H09', 'H10', 'H14', 'H15', 'H20', 'H21', 'H29', 'H30', 'H32', 'H33'})
            self.assertEqual(sum(verdict(checks[client][t]) == 'Checked cases agree' for t in decisions), 22)
            for number in (5304, 5364, 5404, 5415, 5437, 5439, 5449):
                self.assertTrue(fix_verified(fixes[number], checks[client]), (client, number))
            self.assertEqual(fix_verified(fixes[5460], checks[client]), client == dev)

        # Keep the funding boundary separate from other H15 fee checks.
        fees = load_observations(root/'fee-policy')
        short = {name for name in fees if name.startswith(('funding-free-short/', 'funding-typed-free-short/'))}
        self.assertEqual(len(short), 32)
        self.assertEqual(set(fixes[5460]['verified_cases']), {'fee-policy/'+name for name in short})
        for name in short:
            self.assertIn('result', fees[name][stable]['response'])
            self.assertEqual(fees[name][dev]['response']['error']['code'], -38014)
            exact = fees[name.replace('-short/', '-exact/')]
            self.assertIn('result', exact[stable]['response'])
            self.assertEqual(exact[stable]['response'], exact[dev]['response'])
        diff = result(fees['funding-free-short/call/stateDiff'][stable])['stateDiff']
        self.assertIn({'*': {'from': hex(10**18), 'to': hex(2**256-1)}}, [a['balance'] for a in diff.values()])
        # The compatibility corpus repeats trace_call alongside an eth_call control.
        paired = load_observations(root/'fee-compat')
        for family in ('funding-free', 'funding-typed-free'):
            for amount in ('short', 'exact'):
                prefix = f'{family}-{amount}'
                control = paired[prefix+'/eth']
                self.assertIn('result', control[stable]['response'])
                if amount == 'short':
                    self.assertEqual(control[dev]['response']['error']['code'], -32000)
                else:
                    self.assertEqual(control[stable]['response'], control[dev]['response'])
                for name in (k for k in paired if k.startswith(prefix+'/trace/')):
                    original = fees[name.replace('/trace/', '/call/', 1)]
                    for client in (stable, dev):
                        self.assertEqual(paired[name][client]['response'], original[client]['response'])

    def test_nimbus_unknown_block_errors(self):
        root = ROOT/'evidence/2026-12-31/nimbus'
        earlier = ROOT/'evidence/2026-12-30/nimbus'
        client = 'nimbus-el_development'
        corpora = ('a', 'raw-selector', 'reorg-safe', 'reinclude', 'probes-forks', 'h30')
        debug = {('a', case['name']) for case in read(root/'a/manifest.json')['selected_cases']
                 if case['request']['method'] == 'debug_traceCall'}
        self.assertEqual(len(debug), 8)
        builds, checks = self.source_checks(root, corpora, unsupported=debug)
        old, _ = self.source_checks(root/'before', ('a', 'raw-selector'), unsupported=debug)
        self.assertEqual(old, read(earlier/'clients.lock.json')['clients'])
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/5449'))
        self.assertEqual(builds[client]['labels']['org.opencontainers.image.revision'], pr['uptake']['merge_commit'])
        self.assertTrue(fix_verified(pr, checks[client]))
        changed = set()
        for corpus in corpora:
            previous = (root/'before' if corpus in ('a', 'raw-selector') else earlier)/corpus
            for path in (previous, root/corpus):
                verify_evidence(path)
            cases = read(root/corpus/'manifest.json')['selected_cases']
            self.assertEqual(cases, read(previous/'manifest.json')['selected_cases'])
            before, after = load_observations(previous), load_observations(root/corpus)
            for case in cases:
                name = case['name']
                if case['request']['method'] == 'web3_clientVersion':
                    continue
                a, b = before[name][client]['response'], after[name][client]['response']
                if corpus == 'reinclude' and name == 'moving/restore':
                    # The concurrent lookup can see either complete branch.
                    matches = [c['status'] for c in checks[client]['H32']
                               if c['corpus'] == corpus and c['case'] == name]
                    self.assertEqual(matches, ['matches'])
                elif a != b:
                    self.assertEqual(a['error']['code'], -32602, name)
                    self.assertEqual(b['error']['code'], -32001, name)
                    changed.add(f'{corpus}/{name}')
        self.assertEqual(changed, set(pr['verified_cases']))
        self.assertEqual({c['case'] for c in checks[client]['H06'] if c['status'] == 'change_needed'},
                         {'range-reversed', 'after/call-hash-a-canonical', 'after/many-hash-a-canonical',
                          'restored/call-hash-b-canonical', 'restored/many-hash-b-canonical'})

    def test_nimbus_filter_error_code_and_forkchoice(self):
        root = ROOT/'evidence/2026-12-14/nimbus'
        client = 'nimbus-el_development'
        lock = read(root/'clients.lock.json')
        revision = lock['clients'][client]['labels']['org.opencontainers.image.revision']
        self.assertEqual(revision, 'db55c4d6975bcfb6455a91f62950225e3a48c18a')
        runs = [root/name for name in ('a', 'reorg-safe', 'reinclude', 'pending-state')]
        for run, count in zip(runs, (94, 65, 21, 15)):
            verify_evidence(run)
            manifest = read(run/'manifest.json')
            self.assertFalse(manifest['source_dirty'])
            self.assertEqual(manifest['clients'], lock['clients'])
            summary = read(run/'summary.json')
            self.assertEqual(summary['exchange_count'], count)
            self.assertFalse(summary['missing'] or summary['transport_errors'])
            self.assertIn(revision[:8], summary['versions'][client])
            valid, detail = verify_setup(manifest, run_context(ROOT, manifest), load_observations(run),
                                         client, summary['launches'])
            self.assertEqual(valid, run.name != 'reinclude', detail)
            self.assertEqual(summary['eligible'][client], valid)
            if not valid:
                self.assertIn('restored/receipt', detail)

        methods = {m['name']: m for m in read(ROOT/'spec/trace-openrpc.json')['methods']}
        pinned = (read(ROOT/'spec.lock.json'), methods,
                  {n: result_validator(m['result']['schema']) for n, m in methods.items()}, {})
        decisions = {x['id']: x for x in read(ROOT/'decisions/ledger.json')['items']}
        _, checks = assess_runs(ROOT, [root/'a'], ROOT/'reports', decisions, pinned)[:2]
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs']
                  if p['url'] == 'https://github.com/status-im/nimbus-eth1/pull/5304')
        self.assertTrue(fix_verified(pr, checks[client]))
        self.assertFalse(fix_verified(dict(pr, verified_error_code=-32000), checks[client]))
        previous = BASE.parent/'recapture/a'
        def requests(folder):
            return {case['name']: case['request'] for case in read(folder/'manifest.json')['selected_cases']}

        self.assertEqual(requests(previous), requests(root/'a'))
        old, new = (load_observations(folder) for folder in (previous, root/'a'))
        self.assertEqual(old.keys(), new.keys())
        self.assertEqual({key for key in new if new[key][client].get('response') != old[key][client].get('response')},
                         {'_control/version', 'control-version', 'filter-negative-count'})

        for name in ('reorg-safe', 'reinclude'):
            replies = {key: result(values[client]) for key, values in load_observations(root/name).items()
                       if values[client]['status'] == 'result'}
            self.assertEqual(replies['before/head']['hash'], replies['restored/head']['hash'])
            self.assertNotEqual(replies['after/head']['hash'], replies['restored/head']['hash'])
            if name == 'reorg-safe':
                target = replies['before/tail-receipt']['transactionHash']
                self.assertIn(target, [frame['transactionHash'] for frame in replies['restored/filter-tail']])
                for lookup in ('tail-receipt', 'transaction-tail', 'get-tail', 'replay-tail'):
                    self.assertIsNotNone(replies['before/'+lookup])
                    self.assertIsNone(replies['after/'+lookup])
                    self.assertIsNone(replies['restored/'+lookup])
            else:
                self.assertEqual(replies['restored/receipt']['blockHash'], replies['after/head']['hash'])
                self.assertEqual(replies['restored/replay']['output'], replies['after/replay']['output'])
                self.assertNotEqual(replies['restored/replay']['output'], replies['before/replay']['output'])

        pending = load_observations(root/'pending-state')
        expected = f'0x{48:064x}{0:064x}'
        self.assertEqual(result(pending['simulate/call'][client])['output'], expected)
        self.assertEqual(result(pending['simulate/many'][client])[0]['output'], expected)

    def test_nethermind_reorg_replay(self):
        root = ROOT/'evidence/2026-12-12/nethermind-reorg'
        builds = read(root/'clients.lock.json')['clients']
        parent, patch = 'nethermind_baseline', 'nethermind_patched'
        self.assertEqual(builds[parent]['source']['commit'], '2b88ba0e3aa0e12426b509dc781313cd1ef2c108')
        self.assertEqual(builds[patch]['source']['commit'], '555e67a210b43be80da2271b300f1998a9f027ad')
        self.assertEqual(builds[parent]['source']['base_image'], builds[patch]['source']['base_image'])
        for corpus in ('reorg-safe', 'reinclude'):
            run = root/corpus
            verify_evidence(run)
            manifest = read(run/'manifest.json')
            self.assertFalse(manifest['source_dirty'])
            self.assertEqual(manifest['clients'], builds)
            self.assertNotIn(str(run.relative_to(ROOT)), read(ROOT/'reports.lock.json')['runs'])
            summary = read(run/'summary.json')
            self.assertTrue(summary['complete'])
            self.assertEqual(summary['eligible'], {parent: True, patch: True})
            obs = load_observations(run)
            context = run_context(ROOT, manifest)
            for client in builds:
                self.assertTrue(verify_setup(manifest, context, obs, client, summary['launches'])[0])
                peers = {name: pair[client] for name, pair in obs.items()}
                for case in context['cases']:
                    if case['name'].startswith('moving/'):
                        self.assertFalse(failed(dict(case, context=context), peers[case['name']], peers))
            changed = {case for case, pair in obs.items() if case != '_control/version' and not case.startswith('moving/')
                       and pair[parent].get('response') != pair[patch].get('response')}
            if corpus == 'reorg-safe':
                self.assertEqual(changed, {'after/replay-tail', 'after/transaction-tail'})
                self.assertEqual(obs['after/replay-tail'][parent]['status'], 'malformed_json')
                self.assertEqual(result(obs['after/transaction-tail'][parent]), [])
                for key in ('get-tail', 'transaction-tail', 'replay-tail'):
                    self.assertTrue(result(obs['before/'+key][patch]))
                    self.assertEqual(result(obs['before/'+key][patch]), result(obs['restored/'+key][patch]))
                    self.assertEqual(obs['after/'+key][patch]['response'], {'jsonrpc': '2.0', 'id': 1, 'result': None})
            else:
                self.assertFalse(changed)
                for phase, timestamp in [('before', 60), ('after', 72), ('restored', 60)]:
                    replay = result(obs[phase+'/replay'][patch])
                    self.assertEqual(replay['transactionHash'], result(obs[phase+'/receipt'][patch])['transactionHash'])
                    self.assertEqual(replay['output'], f'0x{6:064x}{timestamp:064x}')

    def test_nethermind_development_after_reorg_merge(self):
        root = ROOT/'evidence/2026-12-16/nethermind'
        client = 'nethermind_development'
        corpora = ('reorg-safe', 'reinclude', 'transition')
        builds, checks = self.source_checks(root, corpora)
        self.assertEqual(builds[client]['labels']['org.opencontainers.image.revision'],
                         '4b000b1eb32deb6d9f51c72717e8c0d5d9a3f44c')
        for corpus in corpora:
            run = root/corpus
            verify_evidence(run)
            if corpus == 'transition':
                prior, other = BASE/corpus, client
            else:
                prior, other = ROOT/'evidence/2026-12-12/nethermind-reorg'/corpus, 'nethermind_patched'
            self.assertEqual(read(run/'manifest.json')['selected_cases'], read(prior/'manifest.json')['selected_cases'])
            old, new = load_observations(prior), load_observations(run)
            self.assertEqual(old.keys(), new.keys())
            for case, replies in new.items():
                if case != '_control/version' and not case.startswith('moving/'):
                    self.assertEqual(replies[client]['response'], old[case][other]['response'], case)

        prs = {p['url'].split('/')[-1]: p for p in read(ROOT/'decisions/fixes.json')['prs']
               if p['client'] == 'nethermind'}
        self.assertTrue(fix_verified(prs['16870'], checks[client]))
        self.assertFalse(fix_verified(prs['16991'], checks[client]))
        self.assertEqual([c['case'] for c in checks[client]['H09'] if c['status'] == 'change_needed'],
                         ['builtin-halt'])

        summary = read(root/'fixtures/summary.json')
        result_file = root/'fixtures'/summary['result']
        spec = read(root/'transition/manifest.json')['spec']
        self.assertEqual(summary['spec']['commit'], spec['commit'])
        self.assertEqual(summary['lock_sha256'], sha(root/'clients.lock.json'))
        self.assertEqual(summary['result_sha256'], sha(result_file))
        self.assertEqual(summarize(read(result_file), spec['fixtures'], [client]),
                         {k: summary[k] for k in ('fixtures', 'builds')})
        self.assertEqual(summary['builds'][client]['passed'], 23)

    def test_nethermind_amsterdam_gas_on_pr(self):
        root = ROOT/'evidence/2027-01-01/nethermind'
        corpora = ('amsterdam', 'amsterdam-signed')
        builds, checks = self.source_checks(root, corpora)
        base, patch = 'nethermind_baseline', 'nethermind_patched'
        self.assertEqual(builds[base]['source']['commit'], 'c53abeaf17c18e16d3fcb19d8d1a3ebc3d5fa878')
        self.assertEqual(builds[patch]['source']['commit'], 'caafffa464b201faf7d65237db01e72f59594f83')
        for corpus in corpora:
            verify_evidence(root/corpus)
            self.assertEqual(read(root/corpus/'manifest.json')['selected_cases'],
                             read(ROOT/'evidence/2026-12-23/eval'/corpus/'manifest.json')['selected_cases'])
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/16757'))
        cases = set(pr['verified_cases'])
        self.assertEqual(len(cases), 27)
        self.assertEqual(sum(case.startswith('amsterdam-signed/') for case in cases), 7)
        before = {case for case in cases if case.startswith('amsterdam/before/')}
        self.assertEqual(len(before), 9)
        self.assertEqual({case for case in cases if fix_verified(dict(pr, verified_cases=[case]), checks[base])},
                         before)
        self.assertTrue(fix_verified(pr, checks[patch]))
        signed = load_observations(root/'amsterdam-signed')
        for case in ('delegate-refill', 'delegate-spill'):
            frames = result(signed[case][patch])['trace']
            child, = (frame for frame in frames if frame['traceAddress'] == [1])
            self.assertEqual(int(child['result']['stateGasUsed'], 16), -state_gas.STORAGE_SET)

    def test_nethermind_development_after_precompile_merge(self):
        root = ROOT/'evidence/2026-12-20/nethermind'
        previous = ROOT/'evidence/2026-12-16/nethermind'
        client = 'nethermind_development'
        corpora = ('reorg-safe', 'reinclude', 'transition')
        builds, checks = self.source_checks(root, corpora)
        self.assertEqual(builds[client]['labels']['org.opencontainers.image.revision'],
                         '47f39a2ca48646ba0f48de8ab87f15a76b6ee627')
        for corpus in corpora:
            verify_evidence(root/corpus)
            old, new = (load_observations(folder/corpus) for folder in (previous, root))
            self.assertEqual(old.keys(), new.keys())
            self.assertEqual(read(previous/corpus/'manifest.json')['selected_cases'],
                             read(root/corpus/'manifest.json')['selected_cases'])
            for name, replies in new.items():
                if name == '_control/version':
                    continue
                expected = deepcopy(old[name][client]['response'])
                if name == 'builtin-halt':
                    frame, = expected['result']['trace']
                    self.assertEqual(frame['error'], 'Out of gas')
                    self.assertIsNone(frame['result'])
                    frame['error'] = 'Built-in failed'
                self.assertEqual(replies[client]['response'], expected, name)

        for number in (16870, 16991):
            pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs']
                      if p['url'] == f'https://github.com/NethermindEth/nethermind/pull/{number}')
            self.assertTrue(fix_verified(pr, checks[client]))
        canonical = [c for c in checks[client]['H06'] if c['case'].endswith('-canonical')]
        self.assertEqual(len(canonical), 4)
        for check in canonical:
            self.assertEqual((check['status'], check['rpc_code']), ('matches', -32000))

        summary = read(root/'fixtures/summary.json')
        result_file = root/'fixtures'/summary['result']
        self.assertEqual(summary['spec']['commit'], 'fafca6049da399233f45ffbc2aa77358394a28ce')
        self.assertEqual(summary['fixtures'], read(root/'transition/manifest.json')['spec']['fixtures'])
        self.assertEqual(summary['lock_sha256'], sha(root/'clients.lock.json'))
        self.assertEqual(summary['result_sha256'], sha(result_file))
        self.assertEqual(summarize(read(result_file), summary['fixtures'], [client]),
                         {k: summary[k] for k in ('fixtures', 'builds')})

    def source_checks(self, folder, corpora, *, unsupported=frozenset()):
        root = BASE.parent/folder
        builds = read(root/'clients.lock.json')['clients']
        matrix = read(ROOT/'reports.lock.json')['runs']
        runs = [root/corpus for corpus in corpora]
        for run in runs:
            manifest = read(run/'manifest.json')
            self.assertFalse(manifest['source_dirty'])
            self.assertEqual(manifest['clients'], builds)
            self.assertNotIn(str(run.relative_to(ROOT)), matrix)
            self.assertTrue(read(run/'summary.json')['complete'])
        decisions = {x['id']: x for x in read(ROOT/'decisions/ledger.json')['items']}
        records, checks = assess_runs(ROOT, runs, ROOT/'reports', decisions, None)[:2]
        self.assertTrue(records and all(r['eligible'] for r in records))
        self.assertEqual({(r['corpus'], r['case']) for r in records if r['status'] == 'unsupported'}, unsupported)
        self.assertTrue(all(r['status'] in ('rpc_error', 'result', 'unsupported') for r in records))
        return builds,checks

    def check_source_pair(self, folder, corpora, number, commit):
        builds,checks = self.source_checks(folder, corpora)
        baseline, patched = (builds['reth_'+label]['source'] for label in ('baseline', 'patched'))
        self.assertEqual(baseline['commit'], '3d9dbaec229181bfdab760b527f6ca59f7e2e19a')
        self.assertEqual(patched['commit'], commit)
        for k in ('base_image', 'cargo_lock_sha256'):
            self.assertEqual(baseline[k], patched[k])
        self.assertNotEqual(baseline['binary_sha256'], patched['binary_sha256'])
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs']
                  if p['url'] == f'https://github.com/paradigmxyz/reth/pull/{number}')
        self.assertFalse(fix_verified(pr, checks['reth_baseline']))
        self.assertTrue(fix_verified(pr, checks['reth_patched']))
        return checks

    def test_reth_pending_patch_uses_the_included_transfer(self):
        self.check_source_pair('reth-pending', ['pending-state'], 27593, 'a49db921d18184babb5ace8b2ef7a87894759d80')
        self.check_pending_transfer(BASE.parent/'reth-pending/pending-state', {'reth_baseline': 0, 'reth_patched': 1})

    def test_reth_pending_after_trace_permit_merge(self):
        root = ROOT/'evidence/2026-12-17/reth'
        builds, checks = self.source_checks(root, ['pending-state'])
        self.assertEqual(builds['reth_patched']['source']['commit'], '61deda90c89f314ae82005796436c66097648a77')
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/27593'))
        self.assertTrue(fix_verified(pr, checks['reth_patched']))
        self.check_pending_transfer(root/'pending-state', {'reth_patched': 1})

    def test_reth_pending_access_list_retries(self):
        root = ROOT/'evidence/2026-12-29/reth-pending'
        client = 'reth_patched'
        builds, checks = self.source_checks(root, ['pending-state'])
        self.assertEqual(builds[client]['source']['commit'], '850126a16375e1f06541e68ed7150f463262e0e5')
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/27593'))
        self.assertTrue(fix_verified(pr, checks[client]))
        for name in ('pending-state', 'access', 'previous'):
            self.check_pending_transfer(root/name, {client: 1})
        manifest = read(root/'access/manifest.json')
        self.assertEqual(manifest['clients'], builds)
        self.assertTrue(read(root/'access/summary.json')['complete'])
        self.assertEqual(manifest['selected_cases'][:-4], read(root/'pending-state/manifest.json')['selected_cases'])
        previous = read(root/'previous/manifest.json')
        self.assertTrue(read(root/'previous/summary.json')['complete'])
        self.assertEqual(previous['clients'], read(ROOT/'evidence/2026-12-22/reth-pending/clients.lock.json')['clients'])
        for field in ('selected_cases', 'fixture_manifest_sha256', 'source_commit'):
            self.assertEqual(previous[field], manifest[field])
        old = load_observations(root/'previous')
        obs = load_observations(root/'access')
        recipient = {'address': f'0x{0x931:040x}', 'storageKeys': []}
        contract = {'address': '0x'+'aa'*20, 'storageKeys': [f'0x{1:064x}']}
        self.assertEqual(result(old['simulate/settle-pending'][client]),
                         {'accessList': [recipient], 'gasUsed': hex(25662)})
        self.assertEqual(result(obs['simulate/settle-latest'][client]),
                         {'accessList': [recipient], 'gasUsed': hex(23537), 'error': 'execution reverted'})
        self.assertEqual(result(obs['simulate/settle-pending'][client]),
                         {'accessList': [recipient, contract], 'gasUsed': hex(27858)})

    def test_reth_pending_access_list_keeps_success_after_failed_retry(self):
        root = ROOT/'evidence/2026-12-31/reth-pending'
        client = 'reth_patched'
        builds, checks = self.source_checks(root, ['pending-state'])
        self.assertEqual(builds[client]['source']['commit'], '77c32df3ff57c8b53c5aa71a085894f41da4f021')
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/27593'))
        self.assertTrue(fix_verified(pr, checks[client]))
        for name in ('pending-state', 'access', 'previous'):
            self.check_pending_transfer(root/name, {client: 1})
            self.assertTrue(read(root/name/'summary.json')['complete'])
        previous = read(root/'previous/manifest.json')
        current = read(root/'access/manifest.json')
        self.assertEqual(previous['clients'], read(ROOT/'evidence/2026-12-29/reth-pending/clients.lock.json')['clients'])
        self.assertEqual(current['clients'], builds)
        for field in ('selected_cases', 'fixture_manifest_sha256', 'source_commit'):
            self.assertEqual(previous[field], current[field])
        cases = current['selected_cases']
        self.assertEqual(cases[:-7], read(root/'pending-state/manifest.json')['selected_cases'])
        self.assertEqual(cases[:-3], read(ROOT/'evidence/2026-12-29/reth-pending/access/manifest.json')['selected_cases'])
        before, after = (load_observations(root/name) for name in ('previous', 'access'))
        recipient = [{'address': f'0x{0x931:040x}', 'storageKeys': []}]
        self.assertEqual(cases[-1]['request']['params'][0]['accessList'], recipient)
        for case in ('simulate/fallback-pending', 'simulate/resubmit-pending'):
            self.assertEqual(before[case][client]['response']['error'],
                             {'code': -32000, 'message': 'intrinsic gas too low'})
            self.assertEqual(result(after[case][client]), {'accessList': recipient, 'gasUsed': hex(29868)})
        self.assertEqual(result(after['simulate/fallback-latest'][client]),
                         {'accessList': recipient, 'gasUsed': hex(23537), 'error': 'execution reverted'})
        self.assertEqual({k for k in before if k.startswith('simulate/') and
                          before[k][client]['response'] != after[k][client]['response']},
                         {'simulate/fallback-pending', 'simulate/resubmit-pending'})

    def check_pending_transfer(self, run, balances):
        verify_evidence(run)
        raw, context = load_observations(run), run_context(ROOT, read(run/'manifest.json'))
        for client, balance in balances.items():
            for phase in ('before','after'):
                block = result(raw[phase+'/header'][client])
                self.assertEqual(block['parentHash'], context['_head']['hash'])
                self.assertEqual(block['transactions'], [context['pending_transaction']])
                self.assertEqual(block['number'], '0x31')
                self.assertEqual(result(raw[phase+'/balance'][client]), '0x1')
            output = f'0x{49:064x}{balance:064x}'
            self.assertEqual(result(raw['simulate/eth'][client]), output)
            self.assertEqual(result(raw['simulate/call'][client])['output'], output)
            self.assertEqual(result(raw['simulate/many'][client])[0]['output'], output)

    def test_reth_priced_calls_separate_policy_from_method_agreement(self):
        from trace_interop.fee_policy import assess_compatibility
        corpora = ['initial','fee-policy','fee-compat']
        checks = self.check_source_pair('reth-fees', corpora, 27977, '8ba3f50846359996228f14f5c474463dd16599aa')
        builds, combined = self.source_checks('reth-fees/combined', corpora+['probes-prague'])
        self.assertEqual(builds['reth_combined']['source']['parents'],
                         ['8ba3f50846359996228f14f5c474463dd16599aa',
                          'e1ef36c59cdb6e8061435c8e6c58a57326a96a33'])
        merged = combined['reth_combined']
        for corpus, topic, count in [('fee-policy','H15',752),('fee-compat','H15',256),
                                     ('probes-prague','H14',13),('probes-prague','H15',10)]:
            scored = [c for c in merged[topic] if c['corpus']==corpus and c['status']!='control']
            self.assertEqual(len({c['case'] for c in scored}),count)
            self.assertEqual({c['status'] for c in scored},{'matches'})
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs'] if p['url'].endswith('/reth/pull/27977'))
        self.assertTrue(fix_verified(pr,merged))
        run = BASE.parent/'reth-fees/fee-compat'
        raw, context = load_observations(run), run_context(ROOT, read(run/'manifest.json'))
        for client, expected in [('reth_baseline',248),('reth_patched',256)]:
            peers = {n: builds[client] for n,builds in raw.items()}
            direct = [c['status'] for case in context['cases']
                      for c in assess_compatibility(dict(case,context=context),peers[case['name']],peers)]
            self.assertEqual(len(direct),256)
            self.assertEqual(direct.count('matches'),expected)
            self.assertEqual(direct.count('blocked'),256-expected)
        for corpus, total, counts in [('fee-policy',752,[240,672]),('fee-compat',256,[88,224])]:
            agreements = []
            for client in ('reth_baseline','reth_patched'):
                by_case = defaultdict(set)
                for check in checks[client]['H15']:
                    if check['corpus']==corpus and check['status'] not in ('control','observation'):
                        by_case[check['case']].add(check['status'])
                self.assertEqual(len(by_case),total)
                agreements.append({n for n,v in by_case.items() if v=={'matches'}})
            self.assertEqual(list(map(len,agreements)),counts)
            self.assertLess(agreements[0],agreements[1])

    def test_besu_copy_and_call_memory_are_independent(self):
        corpora = ['a','coverage','vm-edges']
        builds,checks = self.source_checks('besu-vm', corpora)
        combined,merged_checks = self.source_checks('besu-vm/combined', corpora)
        self.assertEqual(combined['besu_both']['source']['parents'],
                         [builds[k]['source']['commit'] for k in ('besu_copy','besu_memory')])
        self.assertEqual({b['source']['commit'] for b in builds.values()},
                         {'49b3d0069bec2b70a41fdd8e4779a80ffc16224e',
                          'c5b2e992944590d66a56f710f40e9e9f93575bcf',
                          '5b9c9b265384a65960469f7bcf47cef2c39bd202'})
        for key in ('base_image','gradle_verification_sha256'):
            self.assertEqual(len({b['source'][key] for b in (builds | combined).values()}),1)
        for number,expected in [(11286,[2,9,2]),(11350,[4,4,14])]:
            pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs']
                      if p['url']==f'https://github.com/besu-eth/besu/pull/{number}')
            self.assertTrue(fix_verified(pr,merged_checks['besu_both']))
            for client,count in zip(('besu_base','besu_copy','besu_memory'),expected,strict=True):
                self.assertEqual(sum(fix_verified(dict(pr,verified_cases=[case]),checks[client])
                                     for case in pr['verified_cases']),count)
                self.assertEqual(fix_verified(pr,checks[client]),count==len(pr['verified_cases']))

    def test_besu_development_after_memory_merges(self):
        root = ROOT/'evidence/2026-12-17/besu'
        client = 'besu_development'
        corpora = ('a', 'coverage', 'vm-edges', 'transition')
        builds, checks = self.source_checks(root, corpora)
        self.assertEqual(builds[client]['labels']['org.opencontainers.image.revision'],
                         'eff175287558d52b46d22735242186e13d2f00d8')
        for corpus in corpora:
            verify_evidence(root/corpus)
        for number, count in [(11286, 9), (11350, 14)]:
            pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs']
                      if p['url']==f'https://github.com/besu-eth/besu/pull/{number}')
            self.assertEqual(len(pr['verified_cases']), count)
            self.assertTrue(fix_verified(pr, checks[client]))

        obs = load_observations(root/'a')
        filters = {c['name']: c['request']['params'][0] for c in read(root/'a/manifest.json')['selected_cases']
                   if c['request']['method']=='trace_filter'}
        suicide, = [t for t in result(obs['filter-all'][client]) if t['type']=='suicide']
        for case, field, key in [('filter-suicide-from', 'fromAddress', 'address'),
                                 ('filter-suicide-beneficiary', 'toAddress', 'refundAddress')]:
            self.assertEqual(filters[case], dict(filters['filter-all'], **{field: [suicide['action'][key]]}))
            self.assertFalse(any(t['type']=='suicide' for t in result(obs[case][client])))

        obs = load_observations(root/'transition')
        def first_call(name):
            call, = [t for t in result(obs[name][client]) if t['blockNumber']==3
                     and t['transactionPosition']==0 and not t['traceAddress']]
            return call['transactionHash'], int(call['result']['output'], 16)
        tx, balance = first_call('block-3')
        self.assertEqual(balance, 10**18)
        self.assertEqual(first_call('filter-credit'), (tx, 0))

    def test_besu_selfdestruct_filter_patch(self):
        root = ROOT/'evidence/2026-12-17/besu-filter'
        verify_evidence(root/'a')
        builds, checks = self.source_checks(root, ['a'])
        base, patch = 'besu_development', 'besu_patched'
        self.assertEqual(builds[base], read(root.parent/'besu/clients.lock.json')['clients'][base])
        self.assertEqual(builds[patch]['source']['tree'], '9b4586da70838fbb3f328a36668ca12a7c29cd76')
        pr = next(p for p in read(ROOT/'decisions/fixes.json')['prs']
                  if p['url']=='https://github.com/besu-eth/besu/pull/12308')
        self.assertFalse(fix_verified(pr, checks[base]))
        self.assertTrue(fix_verified(pr, checks[patch]))

        obs = load_observations(root/'a')
        suicide, = [t for t in result(obs['block-2'][base]) if t['type']=='suicide']
        self.assertEqual(suicide['traceAddress'], [6, 0])
        filters = {c['name'] for c in read(root/'a/manifest.json')['selected_cases']
                   if c['request']['method']=='trace_filter'}
        self.assertEqual(len(filters), 24)
        changed = set()
        for name in filters:
            before, after = (obs[name][client]['response'] for client in (base, patch))
            if before != after:
                self.assertEqual(after, dict(before, result=before['result']+[suicide]), name)
                changed.add('a/'+name)
        self.assertEqual(len(changed), 5)
        self.assertEqual(changed, set(pr['verified_cases']))

    def test_recapture_preserves_requests_answers_and_actual_order(self):
        original, replay = ROOT/'evidence/2026-12-10/eval/a', BASE.parent/'recapture/a'
        for folder in original, replay:
            verify_evidence(folder)
        old, new = (read(folder/'manifest.json') for folder in (original, replay))
        self.assertEqual(new['clients'], old['clients'])
        self.assertFalse(new['source_dirty'])
        requests = {c['name']: c['request'] for c in old['selected_cases']}
        self.assertEqual(requests, {c['name']: c['request'] for c in new['selected_cases']})
        last, = [c['name'] for c in new['selected_cases'] if c.get('run_last')]
        log = log_bytes(replay/'runner.log').decode()
        before, after = load_observations(original), load_observations(replay)
        recovered = 0
        for client in new['clients']:
            if client in new['replica']:
                order = [entry['case'] for entry in exchanges(replay, client)]
            else:
                order = re.findall(r'test started .*name="interop/(.*?) \('+re.escape(client)+r'\)"', log)
            self.assertCountEqual(order, requests.keys())
            self.assertEqual(order[-1], last)
            for case in requests:
                a, b = before[case][client], after[case][client]
                if a['status'] == 'transport_error':
                    recovered += b['status'] in ('result', 'rpc_error')
                else:
                    self.assertEqual(a['status'], b['status'], (client, case))
                    self.assertEqual(a.get('response'), b.get('response'), (client, case))
        self.assertEqual(recovered, 35)
        self.assertEqual(read(replay/'summary.json')['transport_errors'], [[last, 'nimbus-el_development']])

    def test_one_frozen_lock_and_independent_setup(self):
        pins = read(ROOT/'evidence/2026-12-10/eval/clients.lock.json')['clients']
        for corpus in ('vm-edges', 'rpc-limits', 'pruned-long', 'reinclude', 'amsterdam-signed',
                       'transition', 'activation', 'activation-osaka', 'pending-state', 'filter-tags'):
            manifest, context, observations, summary = capture(corpus)
            self.assertFalse(manifest['source_dirty'])
            for client, build in manifest['clients'].items():
                with self.subTest(corpus=corpus, client=client):
                    self.assertEqual(pins[client], build)
                    valid = verify_setup(manifest, context, observations, client, summary['launches'])[0]
                    self.assertEqual(valid, (corpus, client) != ('reinclude', 'nimbus-el_development'))

    def test_pruned_control_does_not_accept_an_archive_or_an_unrelated_error(self):
        manifest, context, raw, summary = capture('pruned-long')
        for name in ['old-header', 'old-receipt', 'latest-nonce', 'latest-call', 'old-nonce']:
            obs = deepcopy(raw)
            obs[name][GETH] = {'status':'rpc_error', 'response':{'error':{'code':-32603, 'message':'Internal error'}}}
            self.assertFalse(verify_setup(manifest, context, obs, GETH, summary['launches'])[0], name)
        for name in ['old-block', 'old-filter', 'old-transaction', 'old-replay']:
            case, obs, peers = sample('pruned-long', name)
            self.assertEqual(obs['response']['error']['code'], 4444)
            self.assertNotIn('H06', failed(case, obs, peers, ['H06']))
            self.assertIn('H06', failed(case, dict(status='result', response={'result':[]}), peers, ['H06']))

    def test_reth_cap_followup_keeps_its_own_image(self):
        root = BASE.parent/'reth-followup'
        run = root/'rpc-limits'
        client = 'reth_development'
        verify_evidence(run)
        manifest = read(run/'manifest.json')
        self.assertEqual(manifest['clients'], read(root/'clients.lock.json')['clients'])
        self.assertNotEqual(manifest['clients'][client]['digest'], capture('rpc-limits')[0]['clients'][client]['digest'])
        self.assertNotIn(str(run.relative_to(ROOT)), read(ROOT/'reports.lock.json')['runs'])
        raw = load_observations(run)
        context = run_context(ROOT, manifest)
        self.assertTrue(verify_setup(manifest, context, raw, client, read(run/'summary.json')['launches'])[0])
        peers = {n: builds[client] for n, builds in raw.items()}
        for case in context['cases']:
            if not case.get('probes'):
                continue
            case = dict(case, context=dict(context, _limits=manifest['rpc_limits']['reth']))
            self.assertFalse(failed(case, peers[case['name']], peers), case['name'])
        self.assertEqual(peers['signed-above']['response']['error']['code'], -32000)
        self.assertEqual(peers['response-large']['response']['error']['code'], -32008)

    def test_inclusion_needs_current_execution_and_location(self):
        for name in ['transaction', 'get', 'replay']:
            case, obs, peers = sample('reinclude', 'after/'+name)
            self.assertFalse(failed(case, obs, peers))
            self.assertIn('H06', failed(case, peers['before/'+name], peers))
            self.assertIn('H06', failed(case, peers['restored/'+name], peers))
        manifest, context, raw, summary = capture('reinclude')
        obs = deepcopy(raw)
        obs['after/receipt'][GETH] = raw['before/receipt'][GETH]
        self.assertFalse(verify_setup(manifest, context, obs, GETH, summary['launches'])[0])

    def test_pending_simulation_needs_the_header_and_the_state_together(self):
        for name in ('simulate/call', 'simulate/many'):
            case, good, peers = sample('pending-state', name)
            self.assertFalse(failed(case, good, peers, ['H32']))
            for client in ('reth_development','reth_release','nimbus-el_development'):
                case, bad, context = sample('pending-state', name, client)
                self.assertIn('H32', failed(case, bad, context, ['H32']))
            case, stale, peers = sample('pending-state', name, 'reth_development')
            self.assertEqual(result(peers['before/balance']), '0x1')
            self.assertEqual(result(peers['after/balance']), '0x1')
            def verdict(witnesses):
                return next(c for c in evaluate(case, stale, witnesses) if c['topic']=='H32')
            for phase in ('before','after'):
                weak = deepcopy(peers)
                result(weak[phase+'/header'])['transactions'] = []
                self.assertEqual(verdict(weak)['status'], 'blocked')
            self.assertEqual(verdict(peers)['status'], 'change_needed')
            case, rejection, peers = sample('pending-state', name, 'erigon_development')
            self.assertFalse(failed(case, rejection, peers, ['H32']))
            self.assertNotIn('rpc_result', next(c for c in evaluate(case, rejection, peers) if c['topic']=='H32'))

    def test_filter_tag_roots_are_anchored_to_the_independent_header(self):
        for tag in ('earliest','latest','safe','finalized'):
            case, obs, peers = sample('filter-tags', 'filter-'+tag)
            self.assertFalse(failed(case, obs, peers))
            for key in ('transactionHash','blockHash','transactionPosition'):
                bad = deepcopy(obs)
                result(bad)[0][key] = None
                self.assertIn('H32', failed(case, bad, peers))
            absent = dict(peers, **{'_control/'+tag+'-header': {}})
            self.assertEqual(assess(case, obs, absent)[0]['status'], 'blocked')
            self.assertIn('H32', failed(case, dict(status='result', response={'result':[]}), peers))
        case, obs, peers = sample('filter-tags', 'filter-finalized')
        self.assertIn('H32', failed(case, peers['filter-latest'], peers))
        case, obs, peers = sample('filter-tags', 'filter-finalized', 'anvil_release')
        self.assertIn('H32', failed(case, obs, peers))
        self.assertFalse(failed(case, dict(status='result', response={'result':[]}), peers))

    def test_chain_view_proves_overlap_and_rejects_mixed_replies(self):
        case, obs, peers = sample('reinclude', 'moving/switch')
        self.assertFalse(failed(case, obs, peers))
        for times in ([], [1,2,2,4], [3,2,4,5], [1,True,3,4], [1,2,4,2]):
            self.assertEqual(assess(case, dict(obs, overlap_ns=times), peers)[0]['status'], 'blocked')
        for field in ('blockHash', 'blockNumber', 'transactionHash', 'transactionPosition', 'result'):
            broken = deepcopy(obs)
            result(broken)[10][field] = result(broken)[11][field] if field.startswith('transaction') else None
            self.assertIn('H32', failed(case, broken, peers))
        result(obs).pop()
        self.assertIn('H32', failed(case, obs, peers))

    def test_withdrawal_amount_is_independent_of_matching_block_peers(self):
        case, obs, peers = sample('transition', 'filter-credit')
        self.assertFalse(failed(case, obs, peers))
        peers = deepcopy({n:peers[n] for n in ['block-2','block-3']})
        for frame in [result(obs)[1],result(peers['block-3'])[0]]:
            frame['result']['output'] = '0x'+'00'*32
        self.assertIn('H27', failed(case, obs, peers))

    def test_synthetic_reward_metadata_does_not_prove_its_presence_is_valid(self):
        case, obs, peers = sample('transition', 'block-3', 'besu_development')
        self.assertIn('H05', failed(case, obs, peers, ['H05','H27']))
        self.assertNotIn('H27', failed(case, obs, peers, ['H05','H27']))

    def test_delegation_code_and_preexecution_omission_are_distinct(self):
        case, obs, peers = sample('transition', 'delegate-one-hop')
        self.assertFalse(failed(case, obs, peers, ['H19','H20']))
        result(obs)['vmTrace']['ops'] = [{'pc':0, 'op':'NOP0XEF', 'cost':0}]
        self.assertEqual(failed(case, obs, peers), {'H20'})
        result(obs)['vmTrace']['code'] = '0x'
        self.assertIn('H19', failed(case, obs, peers))
        for name in ['nested-call', 'nested-delegatecall']:
            case, obs, peers = sample('transition', name)
            self.assertFalse(failed(case, obs, peers))
            result(obs)['trace'][1]['action']['to'] = '0x'+'1100'.zfill(40)
            self.assertEqual(failed(case, obs, peers), {'H10'})
            next(op['sub'] for op in result(obs)['vmTrace']['ops'] if op.get('sub'))['code'] = '0x'
            self.assertIn('H19', failed(case, obs, peers))

    def test_precompile_activation_changes_only_the_visible_siblings(self):
        for corpus, fork in [('activation','cancun'), ('activation-osaka','osaka')]:
            for phase, twin in [('before','active'), ('active','before')]:
                case, obs, peers = sample(corpus, phase+'-'+fork)
                self.assertFalse(failed(case, obs, peers))
                self.assertIn('H29', failed(case, peers[twin+'-'+fork], peers))

    def test_memory_windows_are_local_and_failed_children_do_not_collapse(self):
        for name in ['zero-mcopy','zero-codecopy','zero-extcodecopy','zero-calldatacopy','zero-returndatacopy',
                     'call-window-4-mstore8','delegatecall-window-4-mstore8','empty-account','funded-eoa']:
            case, obs, peers = sample('vm-edges', name)
            self.assertFalse(failed(case, obs, peers), name)
            pc = case['probes'][0]['pc']
            ops = result(obs)['vmTrace']['ops']
            i = next(i for i,op in enumerate(ops) if op['pc'] == pc)
            ops[i]['ex']['mem'] = {'off':1,'data':'0x55'}
            self.assertIn('H20', failed(case, obs, peers))
        for name in ['repeat-invalid','repeat-underflow']:
            case, obs, peers = sample('vm-edges', name)
            self.assertFalse(failed(case, obs, peers))
            calls = [op for op in result(obs)['vmTrace']['ops'] if op['pc'] == case['probes'][0]['pc']]
            calls[1]['sub'] = None
            self.assertIn('H20', failed(case, obs, peers))

    def test_cap_never_silently_clamps(self):
        case, obs, peers = sample('rpc-limits', 'signed-above', 'nethermind_development')
        self.assertFalse(failed(case, obs, peers))
        self.assertIn('H13', failed(case, peers['signed-at'], peers))
        self.assertIn('H13', failed(case, dict(status='rpc_error',response={'error':{'code':-32603,'message':'gas limit'}}), peers))
        case, obs, peers = sample('rpc-limits', 'signed-at')
        self.assertIn('H13', failed(case, peers['signed-below'], peers))
        manifest, context, raw, summary = capture('rpc-limits')
        self.assertFalse(verify_setup(dict(manifest, rpc_limits={}), context, raw, GETH, summary['launches'])[0])

    def test_response_integrity_separate_from_final_stop(self):
        case, obs, peers = sample('rpc-limits', 'response-large')
        self.assertFalse(failed(case, obs, peers))
        ops = result(obs)['vmTrace']['ops']
        ops.pop()
        self.assertEqual(failed(case, obs, peers), {'H20'})
        ops[-1]['ex']['mem']['data'] = '0x00'
        self.assertIn('H25', failed(case, obs, peers))
        case, obs, peers = sample('rpc-limits', 'response-large', 'reth_development')
        self.assertFalse(failed(case, obs, peers))
        self.assertIn('H25', failed(case, sample('rpc-limits','response-large')[1], peers))
        small = sample('rpc-limits', 'response-small')[0]
        self.assertIn('H25', failed(small, obs, peers))

    def test_signed_state_gas_per_frame_and_step(self):
        for name in ('signed-reservoir','nested-create','delegate-refill','delegate-spill','value-call','selfdestruct','authorization'):
            case, obs, peers = sample('amsterdam-signed',name)
            self.assertFalse(failed(case, obs, peers, ['H10','H19','H20','H21']), name)
            result(obs)['vmTrace']['code'] = '0x60ff00'
            self.assertIn('H19', failed(case, obs, peers, ['H10','H19','H20','H21']))
        case, obs, peers = sample('amsterdam-signed','delegate-refill')
        trace = result(obs)['trace']
        self.assertEqual(trace[-1]['result']['stateGasUsed'], '-0x17e80')
        trace[-1]['result']['stateGasUsed'] = '0x17e80'
        self.assertIn('H10', failed(case, obs, peers))
        child = [op['sub'] for op in result(obs)['vmTrace']['ops'] if op.get('sub')][-1]
        child['code'] = '0x'
        self.assertIn('H20', failed(case, obs, peers))

    def test_negative_refill_spill_and_authorization_arithmetic(self):
        for name in ('delegate-refill', 'delegate-spill'):
            case = sample('amsterdam-signed',name)[0]
            tx = decode_transaction(bytes.fromhex(case['request']['params'][0][2:]))
            frame = state_gas.creation(tx['gas'], tx['data'][2:], True)
            self.assertEqual(frame.state, 120*1530 + 6*1530)
            self.assertEqual(frame.children[-1].state, -64*1530)
            self.assertEqual(frame.children[-1].used, 106)
            self.assertEqual(frame.reservoir, max(0, tx['gas'] - 2**24 - (240+6)*1530))
            self.assertEqual(frame.used, 24379)
        f = state_gas.authorization(30_000_000)
        self.assertEqual(f.entry, 2**24-12000-3000-7816-9000)
        self.assertEqual(f.baseline, 30_000_000-2**24-143*1530)
        self.assertEqual((f.used,f.state), (0,0))

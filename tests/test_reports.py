"""Guard against misleading verdicts in maintainer reports."""
import json
import re
import unittest
from pathlib import Path

from trace_interop.presentation import outcome, verdict, examples, source_url, build_rows, build_label, version_label, coverage_summary


class ReportVerdictTests(unittest.TestCase):
    def test_expected_rpc_error_is_not_a_failed_check(self):
        entry = {'record': {'eligible': True, 'status': 'rpc_error'},
                 'observation': {'response': {'error': {'code': -32602}}}}
        self.assertEqual(outcome(entry), 'RPC error `-32602`')
        self.assertEqual(verdict([{'status': 'matches'}]), 'Checked cases agree')

    def test_extension_observation_is_neither_pass_nor_failure(self):
        self.assertEqual(verdict([{'status': 'matches'}, {'status': 'observation'}]), 'Policy open')
        self.assertEqual(verdict([{'status': 'change_needed'}, {'status': 'observation'}]), 'Differs')

    def test_setup_failure_cannot_be_reported_as_observed_behavior(self):
        entry = {'record': {'eligible': False, 'status': 'result'},
                 'observation': {'response': {'result': []}}}
        self.assertEqual(outcome(entry), 'Setup incomplete; not assessed')
        self.assertEqual(verdict([]), 'Not assessed')

    def test_one_difference_cannot_be_hidden_by_matching_cases(self):
        checks = [{'status': 'matches'}] * 20 + [{'status': 'change_needed'}]
        self.assertEqual(verdict(checks), 'Differs')
        self.assertEqual(verdict([{'status': 'unsupported'}]), 'Method unavailable')

    def test_missing_object_is_distinct_from_empty_collection(self):
        entry = {'record': {'eligible': True, 'status': 'result'},
                 'observation': {'response': {'result': None}}}
        self.assertEqual(outcome(entry), '`null`')
        entry['observation']['response']['result'] = []
        self.assertEqual(outcome(entry), '`[]`')

    def test_examples_prioritize_counterexample_over_success(self):
        checks = [{'status': 'matches', 'corpus': 'a', 'case': 'first'},
                  {'status': 'change_needed', 'corpus': 'z', 'case': 'counterexample'}]
        self.assertIn('counterexample.md', examples(Path('/reports'), Path('/reports/clients'), checks, 1))

    def test_examples_link_to_the_reason_for_an_open_or_partial_verdict(self):
        for status in ['observation', 'blocked', 'unassessed']:
            checks = [{'status':'matches', 'corpus':'a', 'case':'first'},
                      {'status':status, 'corpus':'z', 'case':'reason'}]
            self.assertIn('reason.md', examples(Path('/reports'), Path('/reports/clients'), checks, 1))

    def test_commit_dates_match_exact_version_not_image_or_channel(self):
        runs = [
            {'path': Path('/reports/run1.json'), 'versions': {'reth_development': 'old'},
             'manifest': {'started_at': '2026-09-21T01:00:00+04:00', 'clients': {
                 'reth_development': {'image_id': 'one', 'created': '2026-09-19T05:00:00Z',
                                      'labels': {'org.opencontainers.image.created': '2000-01-01T00:00:00Z'}}}}},
            {'path': Path('/reports/run2.json'), 'versions': {'reth_development': 'new'},
             'manifest': {'started_at': '2026-09-21T12:00:00Z', 'clients': {
                 'reth_development': {'image_id': 'two'}}}},
        ]
        revisions = {'reth_development': [{'version': 'old', 'committed_at': '2026-09-18T12:00:00Z',
                                             'repository': 'https://github.com/paradigmxyz/reth', 'commit': 'a' * 40}]}
        rows = build_rows(['reth_development'], runs, revisions, Path('/reports/clients'))
        self.assertEqual(rows[0][0], '`old`')
        self.assertEqual(rows[0][2], '2026-09-18')
        self.assertIn('/commit/' + 'a' * 40, rows[0][1])
        self.assertIn('2026-09-20', rows[0][3])
        self.assertEqual(rows[1][:3], ['`new`', 'Not recorded', 'Not recorded'])
        self.assertEqual(build_label('reth_development', 'old', revisions), 'old · aaaaaaaa')
        self.assertEqual(build_label('reth_development', 'new', revisions), 'new · commit not recorded')
        self.assertIn('2026-09-21', rows[1][3])

    def test_build_versions_omit_platform_and_duplicate_commit(self):
        for version,expected in [
            ('Reth Version: 2.6.0+73a3a008','2.6.0'),
            ('3.8.0-dev-e26d9bd4','3.8.0-dev'),
            ('2.1.0-unstable+2a3b2531','2.1.0-unstable'),
            ('besu/v26.9-develop-f9572aa/linux-x86_64/openjdk-java-25','26.9-develop'),
            ('Geth/v1.17.7-unstable-fa8ecb92-2026-09-24/linux-amd64/go1.26.1','1.17.7-unstable'),
            ('anvil Version: 1.8.3+cae51ad4','1.8.3'),
            ('anvil Version: 1.8.4-nightly+5a99f1a8','1.8.4-nightly'),
        ]:
            self.assertEqual(version_label(version), expected)

    def test_open_policy_is_distinct_from_blocked_or_uncovered_cases(self):
        matched = dict(status='matches',corpus='fee-policy',case='priced')
        opened = dict(status='observation',corpus='fee-policy',case='defaults')
        blocked = dict(status='blocked',corpus='fee-policy',case='invalid',detail='Cannot inspect this property: malformed_json.')
        self.assertEqual(verdict([matched, opened]), 'Policy open')
        self.assertEqual(verdict([matched, opened, blocked]), 'Partially assessed')
        self.assertEqual(coverage_summary([matched, opened, blocked, blocked]),
                         '1 blocked case: malformed JSON response. 1 policy-open case.')
        self.assertEqual(verdict([matched, dict(status='unassessed')]), 'Partially assessed')

    def test_source_catalog_uses_immutable_revisions_and_line_anchors(self):
        root = Path(__file__).resolve().parents[1]
        catalog = json.loads((root/'decisions/sources.json').read_text())
        for client, refs in catalog.items():
            for ref in refs.values():
                with self.subTest(client=client, path=ref['path']):
                    self.assertRegex(ref['commit'], r'^[a-f0-9]{40}$')
                    self.assertRegex(ref['sha256'], r'^[a-f0-9]{64}$')
                    self.assertGreater(ref['line'], 0)
                    self.assertTrue(ref['anchor'])
                    self.assertTrue(source_url(ref).endswith(f'#L{ref["line"]}'))

    def test_generated_reports_have_no_broken_local_file_links(self):
        root = Path(__file__).resolve().parents[1]
        paths = [root/'README.md', root/'decisions/README.md', *(root/'reports').rglob('*.md'), *(root/'docs').rglob('*.md')]
        for path in paths:
            for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if '://' in target or target.startswith('#'):
                    continue
                target = target.split('#')[0]
                with self.subTest(page=str(path.relative_to(root)), target=target):
                    self.assertTrue((path.parent/target).exists(), target)

    def test_each_decision_page_opens_with_its_question(self):
        root = Path(__file__).resolve().parents[1]
        for d in json.loads((root/'decisions/ledger.json').read_text())['items']:
            with self.subTest(decision=d['id']):
                self.assertTrue(d['question'].endswith('?'))
                page = (root/'reports/decisions'/f'{d["id"]}.md').read_text()
                self.assertTrue(page.startswith(f'# {d["title"]}\n\n**Question:** {d["question"]}\n\n'))


class ResultValidatorTests(unittest.TestCase):
    def test_precrawled_validator_matches_plain_validation_of_recursive_vm_traces(self):
        from jsonschema import Draft201909Validator
        from trace_interop.report import result_validator
        root = Path(__file__).resolve().parents[1]
        schema = next(m for m in json.loads((root/'spec/trace-openrpc.json').read_text())['methods'] if m['name'] == 'trace_call')['result']['schema']
        vm = {'code': '0x0', 'ops': []}
        for _ in range(4):
            vm = {'code': '0x00', 'ops': [{'pc': 0, 'cost': 0, 'ex': {'used': 1, 'push': ['0x00'], 'mem': None, 'store': None}, 'sub': vm}]}
        value = {'output': None, 'trace': [], 'stateDiff': None, 'vmTrace': vm}
        errors = lambda validator: sorted((list(e.absolute_path), e.message) for e in validator.iter_errors(value))
        self.assertTrue(errors(result_validator(schema)))
        self.assertEqual(errors(result_validator(schema)), errors(Draft201909Validator(schema)))

    def test_a_deep_vm_trace_validates_without_deep_recursion(self):
        import sys

        from jsonschema import Draft201909Validator

        from trace_interop.report import result_validator
        root = Path(__file__).resolve().parents[1]
        schema = next(m for m in json.loads((root/'spec/trace-openrpc.json').read_text())['methods'] if m['name'] == 'trace_call')['result']['schema']
        def errors(validator, value):
            return [(list(e.absolute_path), e.message, len(e.context)) for e in validator.iter_errors(value)]
        step = {'pc': 0, 'cost': 3, 'op': 'PUSH1', 'ex': {'used': 1, 'push': ['0x1'], 'mem': None, 'store': None}, 'sub': None}
        def vm(depth, leaf):
            # A Reth trace 101 frames deep, 1,908 ops in all, raised RecursionError in plain validation.
            frame = leaf
            for _ in range(depth):
                frame = {'code': '0x', 'ops': [dict(step, pc=pc) for pc in range(18)] + [dict(step, op='CALL', sub=frame)]}
            return {'output': '0x', 'trace': [], 'stateDiff': None, 'vmTrace': frame}
        self.assertEqual(list(result_validator(schema).iter_errors(vm(110, {'code': '0x', 'ops': []}))), [])
        # A defect in the innermost frame, and a frame entered by an operation that never executed, are reported as plain validation reports them.
        for leaf in [{'code': '0x0', 'ops': []}, {'code': '0x', 'ops': [dict(step, ex=None, sub={'code': '0x', 'ops': []})]}]:
            value = vm(110, leaf)
            limit = sys.getrecursionlimit()
            sys.setrecursionlimit(10_000)
            try:
                plain = errors(Draft201909Validator(schema), value)
            finally:
                sys.setrecursionlimit(limit)
            self.assertTrue(plain)
            self.assertEqual(errors(result_validator(schema), value), plain)


class ChangesPageTests(unittest.TestCase):
    def test_flips_and_build_changes_are_grouped_by_client(self):
        import tempfile
        from collections import defaultdict
        from trace_interop.presentation import changes_page
        editorial = {'clients': {f: {'name': f.capitalize()} for f in ['besu', 'reth', 'geth']}}
        decisions = {'H02': {'title': 'Lookup'}, 'H03': {'title': 'Filters'}}
        def matrix(builds, checks):
            by_client = defaultdict(lambda: defaultdict(list))
            for (client, topic), status in checks.items():
                by_client[client][topic].append({'status': status})
            return [{'client': c, 'version': v} for c, v in builds.items()], by_client
        before = matrix({'besu_development': 'a', 'reth_release': 'r', 'go-ethereum_trace': 'g'},
                        {('besu_development', 'H02'): 'change_needed', ('besu_development', 'H03'): 'matches', ('reth_release', 'H02'): 'matches'})
        after = matrix({'besu_development': 'b', 'reth_release': 'r', 'besu_release': 's'},
                       {('besu_development', 'H02'): 'matches', ('besu_development', 'H03'): 'matches', ('reth_release', 'H02'): 'matches'})
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ['old', 'new']:
                (root/name).mkdir()
                (root/name/'preflight.json').write_text(json.dumps({'checked_at': name}))
            text = changes_page({'matrix': root/'old', 'records': before[0], 'by_client': before[1]}, *after,
                                decisions, editorial, {}, root/'new', root/'reports')
        rows = [line for line in text.splitlines() if line.startswith('| [')]
        self.assertEqual(rows, ['| [H02 · Lookup](decisions/H02.md) | Besu dev | ⚠️ Differs | ✅ Checked cases agree | Client build |'])
        self.assertIn('### [Besu](clients/besu.md)', text)
        self.assertNotIn('### [Reth]', text)
        for row in ['| Besu stable | — | s · commit not recorded | New |', '| Besu dev | a · commit not recorded | b · commit not recorded | Updated |',
                    '| Geth master | g · commit not recorded | — | Removed |', '| Reth stable | r · commit not recorded | r · commit not recorded | Unchanged |']:
            self.assertIn(row, text)
        self.assertIn('1 verdict changed for 1 client: 1 by client build.', text)

    def test_previous_runs_are_the_published_selection(self):
        import tempfile
        from trace_interop.inventory import previous_runs
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for run, corpus in [('evidence/old/eval/initial', 'initial'), ('evidence/old/eval/pruned', 'pruned'), ('evidence/later/pruned', 'pruned')]:
                (root/run).mkdir(parents=True)
                (root/run/'manifest.json').write_text(json.dumps({'corpus': corpus}))
            (root/'evidence/old/eval/matrix.json').write_text(json.dumps([{'corpus': 'initial'}, {'corpus': 'pruned'}]))
            lock = lambda runs: (root/'reports.lock.json').write_text(json.dumps(
                {'matrix': 'evidence/new/eval', 'previous': 'evidence/old/eval', 'previous_runs': runs}))
            # A focused recapture published beside the previous matrix stands in for the matrix's own run.
            lock(['evidence/old/eval/initial', 'evidence/later/pruned'])
            self.assertEqual([p.relative_to(root.resolve()).as_posix() for p in previous_runs(root)], ['evidence/old/eval/initial', 'evidence/later/pruned'])
            for runs in (['evidence/old/eval/initial'], ['evidence/old/eval/initial', 'evidence/old/eval/pruned', 'evidence/later/pruned']):
                lock(runs)
                with self.assertRaisesRegex(ValueError, 'incomplete previous matrix'):
                    previous_runs(root)

    def test_a_case_declared_after_the_runs_is_no_gap_in_them(self):
        from collections import defaultdict
        from trace_interop.report import mark_uncaptured
        records = [dict(client='a', corpus='c', case='one'), dict(client='a', corpus='c', case='two'), dict(client='b', corpus='c', case='one')]
        by_client = defaultdict(lambda: defaultdict(list))
        mark_uncaptured(records, by_client, {'H01': {'cases': ['c/one', 'c/two', 'c/later']}})
        # Build b never ran a case the runs sent; no build ran the case declared later.
        self.assertEqual({client: [q['case'] for q in checks['H01']] for client, checks in by_client.items()}, {'b': ['two']})

    def test_published_changes_page_is_linked(self):
        root = Path(__file__).resolve().parents[1]
        selection = json.loads((root/'reports.lock.json').read_text())
        self.assertNotEqual(selection['previous'], selection['matrix'])
        self.assertNotIn(selection['matrix'], ' '.join(selection['previous_runs']))
        self.assertIn(selection['previous'], (root/'reports/changes.md').read_text())
        self.assertIn('(changes.md)', (root/'reports/README.md').read_text())
        self.assertIn('(reports/changes.md)', (root/'README.md').read_text())


class ProgressTests(unittest.TestCase):
    def test_buckets_separate_unfixed_differences_by_policy(self):
        from collections import Counter

        from trace_interop.progress import bucket
        self.assertEqual(bucket('⚠️', True), 'converged')
        self.assertEqual(bucket('⛔', False), 'review')  # an unavailable method still needs a change
        self.assertEqual(bucket('🟡', True), 'unmeasured')  # a partial assessment is not a measured difference
        self.assertEqual(bucket('🛠️', False), 'fix')
        counts = Counter(bucket(symbol, topic in {'H02'}) for topic, symbol in {'H01': '✅', 'H02': '⚠️', 'H03': '⚠️', 'H04': '❔'}.items())
        self.assertEqual(dict(counts), {'agree': 1, 'converged': 1, 'review': 1, 'policy': 1})

    def test_chart_is_deterministic_and_names_every_count(self):
        from trace_interop.progress import overview_counts, svg
        # Equal release and development scores can include different decisions.
        besu = dict(name='Besu', dev_only=2, builds={'development': {'agree': 20, 'differs': 10},
                                                   'release': {'agree': 20}})
        nimbus = dict(name='Nimbus', dev_only=None, builds={'development': {'agree': 18, 'differs': 15}})
        self.assertEqual(overview_counts(besu, 33), (18, 2, 10, 3))
        self.assertEqual(overview_counts(nimbus, 33), (0, 18, 15, 0))
        rows = [besu, nimbus]
        chart = svg(rows, 33)
        self.assertEqual(chart, svg(rows, 33))
        self.assertIn('Besu stable 20, dev 20, 18 stable &amp; dev, 2 dev only, 10 differs in dev, 3 unmeasured', chart)
        self.assertIn('Nimbus stable —, dev 18, 18 dev only, 15 differs in dev', chart)
        self.assertIn('>—</text>', chart)

    def test_geth_regressions_are_visible_even_when_net_change_is_zero(self):
        from trace_interop.progress import svg
        builds = {'development': {'agree': 33, 'differs': 0, 'gained': 1, 'lost': 0},
                  'release': {'agree': 31, 'gained': 2, 'lost': 2}}
        chart = svg([dict(name='Geth', dev_only=2, builds=builds)], 33)
        self.assertIn('Geth stable 31 (+2 −2), dev 33 (+1)', chart)
        self.assertIn('>31 (+2 −2)</text>', chart)

    def test_work_map_groups_decisions_and_styles_fix_prs_by_stage(self):
        from trace_interop.progress import work_svg
        entries = [('H01', 'Method coverage', 'agree', [], ''),
                   ('H03', 'Filter composition and mode', 'fix', [('#1', 'open', False)], ''),
                   ('H15', 'Unsigned simulation fees', 'converged', [('#2', 'built', True), ('#3', 'merged', False)], ''),
                   ('H07', 'Replay transactionHash field', 'unmeasured', [], '12 blocked cases: unsupported.'),
                   ('H05', 'Post-merge reward records', 'converged', [], '')]
        chart = work_svg('Besu', entries)
        self.assertEqual(chart, work_svg('Besu', entries))
        self.assertIn('Besu decisions and fix PRs: 1 agree, 1 fix submitted, 2 no fix · converged, 1 not fully measured', chart)
        self.assertIn('No fix · converged (2)', chart)
        self.assertIn('class="pr" ', chart)  # an open, complete fix
        self.assertIn('class="b-agree edge partial"', chart)  # a partial fix in the measured build
        self.assertIn('class="b-fix"', chart)  # merged, not yet in the measured build
        self.assertIn('12 blocked cases: unsupported.', chart)
        self.assertIn('no fix PR', chart)

    def test_published_progress_matches_the_checks(self):
        root = Path(__file__).resolve().parents[1]
        page = (root/'reports/README.md').read_text()
        decisions = len(json.loads((root/'decisions/ledger.json').read_text())['items'])
        headline, references = page.split('## Progress', 1)[1].split('\n## ', 1)[0].split('### Reference implementations')
        rows = [line for line in headline.splitlines() if line.startswith('| [')]
        self.assertTrue(rows)
        for row in rows:
            cells = [c.strip() for c in row.strip('|').split('|')]
            counts = [int(c.split()[0]) for c in cells[2:8]]
            with self.subTest(client=cells[0]):
                self.assertEqual(sum(counts), decisions)
        # Reported implementations such as Anvil are counted in the headline with the native clients.
        from trace_interop.status import NATIVE_CLIENTS, REPORTED_CLIENTS
        family = lambda row: row.split('](clients/', 1)[1].split('.md', 1)[0]
        self.assertEqual({family(r) for r in rows}, {*NATIVE_CLIENTS, *REPORTED_CLIENTS})
        agree = sum(int(r.strip('|').split('|')[2].split()[0]) for r in rows)
        self.assertIn(f'**{agree} of {len(rows) * decisions}**', page)
        self.assertTrue((root/'reports/progress.svg').is_file())
        for f in [*NATIVE_CLIENTS, *REPORTED_CLIENTS]:
            with self.subTest(work_map=f):
                self.assertIn(f']({f}-work.svg)', (root/f'reports/clients/{f}.md').read_text())
                self.assertTrue((root/f'reports/clients/{f}-work.svg').is_file())
        progress = json.loads((root/'reports/progress.json').read_text())
        self.assertFalse(progress['separate'])
        chart = (root/'reports/progress.svg').read_text()
        matrix = json.loads((root/'reports.lock.json').read_text())['matrix']
        clients = json.loads((root/matrix/'clients.lock.json').read_text())['clients']
        nimbus = {'development', 'release'} if 'nimbus-el_release' in clients else {'development'}
        for name, channels in [('Geth', {'development', 'release'}), ('Nimbus', nimbus)]:
            row, = [c for c in progress['clients'] if c['name'] == name]
            self.assertEqual(set(row['builds']), channels)
            self.assertEqual(chart.count(f'>{name}</text>'), 1)
            self.assertIn(f'[{name}]', references)
        self.assertEqual(progress['decisions'], decisions)
        self.assertEqual(sum(c['builds']['development']['agree'] for c in progress['clients']), agree)
        for c in progress['clients']:
            with self.subTest(client=c['client']):
                self.assertEqual(sum(c['counts'].values()), decisions)
                self.assertEqual(c['counts']['agree'], c['builds']['development']['agree'])

import json
from pathlib import Path
import unittest

from trace_interop.cli import ROOT, read, sha
from trace_interop.fixtures import hosted, standing, summarize
from trace_interop.presentation import finish_lines, fixtures_page

RESULT = {'clientVersions': {'besu_development': 'b\n', 'reth_release': 'r'}, 'testCases': {
    '1': {'name': 'trace_call/one (besu_development)', 'summaryResult': {'pass': True}},
    '2': {'name': 'trace_call/two (besu_development)', 'summaryResult': {'pass': False}},
    '3': {'name': 'testing_commitBlockV1/commit (besu_development)', 'summaryResult': {'pass': True}},
    '4': {'name': 'client launch (reth_release)', 'summaryResult': {'pass': False}}}}


PINNED, BUILDS = ['trace_call/one', 'trace_call/two'], ['besu_development', 'reth_release']
EVERY = lambda fixtures, builds: {'clientVersions': {b: 'v' for b in builds}, 'testCases': {
    f'{f} {b}': {'name': f'{f} ({b})', 'summaryResult': {'pass': True}} for f in fixtures for b in builds}}


class FixtureReplayTests(unittest.TestCase):
    def test_duplicate_results_cannot_overwrite_a_failure_in_either_order(self):
        for first in (True, False):
            suite = EVERY(PINNED, BUILDS)
            case = next(iter(suite['testCases'].values()))
            case['summaryResult']['pass'] = first
            suite['testCases']['retry'] = dict(case, summaryResult={'pass': not first})
            with self.assertRaisesRegex(ValueError, 'duplicate trace fixture result'):
                summarize(suite, PINNED, BUILDS)

    def test_replay_pins_are_unique_and_pass_is_boolean(self):
        for fixtures, builds in [(PINNED*2, BUILDS), (PINNED, BUILDS*2)]:
            with self.assertRaisesRegex(ValueError, 'duplicate'):
                summarize(RESULT, fixtures, builds)
        suite = EVERY(PINNED, BUILDS)
        next(iter(suite['testCases'].values()))['summaryResult']['pass'] = 'false'
        with self.assertRaisesRegex(ValueError, 'invalid trace fixture result'):
            summarize(suite, PINNED, BUILDS)

    def test_only_trace_fixtures_count_and_one_never_run_fails(self):
        self.assertEqual(summarize(RESULT, PINNED, BUILDS), {'fixtures': PINNED, 'builds': {
            'besu_development': {'version': 'b', 'passed': 1, 'failed': ['trace_call/two']},
            'reth_release': {'version': 'r', 'passed': 0, 'failed': PINNED}}})

    def test_the_pins_decide_what_a_replay_owes(self):
        # A fixture no build ran is still owed by every build.
        skipped = summarize(EVERY(PINNED, BUILDS), PINNED + ['trace_get/three'], BUILDS)
        self.assertEqual({b: (o['passed'], o['failed']) for b, o in skipped['builds'].items()}, {b: (2, ['trace_get/three']) for b in BUILDS})
        self.assertEqual(standing(skipped, 'release'), (0, 1))
        # A build the suite never launched owes every fixture.
        absent = summarize(EVERY(PINNED, BUILDS), PINNED, BUILDS + ['erigon_release'])
        self.assertEqual(absent['builds']['erigon_release'], {'version': '', 'passed': 0, 'failed': PINNED})
        self.assertEqual(standing(absent, 'release'), (1, 2))
        # A run of nothing passes nothing.
        empty = summarize({'clientVersions': {}, 'testCases': {}}, PINNED, BUILDS)
        self.assertEqual((standing(empty, 'release'), standing(empty, 'development')), ((0, 1), (0, 1)))
        # What the pins do not name is another draft's fixture or another matrix's build, and no pin is no suite.
        for fixtures, builds in [(PINNED[:1], BUILDS), (PINNED, BUILDS[:1]), ([], BUILDS), (PINNED, [])]:
            with self.assertRaises(ValueError):
                summarize(EVERY(PINNED, BUILDS), fixtures, builds)

    def test_a_channel_reaches_the_suite_only_with_fixtures_and_builds(self):
        done = summarize(EVERY(PINNED, BUILDS), PINNED, BUILDS)
        self.assertEqual((standing(done, 'release'), standing(done, 'development'), standing(done, 'trace')), ((1, 1), (1, 1), (0, 0)))
        self.assertEqual(standing({'fixtures': [], 'builds': {'reth_release': {'passed': 0, 'failed': []}}}, 'release'), (0, 1))
        statuses = {'H01': 'Harmonized in stable', 'H02': 'Harmonized in stable'}
        self.assertIn('2 of 2 decisions are harmonized on the stable releases. 1 of 1 replayed stable releases pass all 2',
                      finish_lines(statuses, list(statuses), {'prs': []}, done))
        self.assertIn(' 0 of 1 replayed stable releases pass all 2', finish_lines(statuses, list(statuses), {'prs': []}, summarize(RESULT, PINNED, BUILDS)))

    def test_hosted_builds_leave_out_replicas_and_clients_hive_does_not_serve(self):
        lock = {'clients': {'reth_release': {'client': 'reth'}, 'anvil_development': {'client': 'anvil'}, 'besu_development': {'client': 'besu'},
                            'nimbus-el_development': {'client': 'nimbus-el'}}}
        self.assertEqual(hosted(lock), BUILDS)

    def test_page_shows_totals_and_each_failure(self):
        summary = {'spec': {'repository': 'https://github.com/ethereum/execution-apis', 'commit': 'c'*40}, 'hive': 'h'*40, 'result': 'hive/1.json', **summarize(RESULT, PINNED, BUILDS)}
        editorial = {'clients': {'besu': {'name': 'Besu'}, 'reth': {'name': 'Reth'}}}
        text = fixtures_page(summary, Path('/e/fixtures'), editorial, {}, Path('/reports'))
        for row in ['| Besu dev | b · commit not recorded | 1/2 |', '| Reth stable | r · commit not recorded | 0/2 |', '| Fixture | Besu dev | Reth stable |',
                    f'| [trace_call/two](https://github.com/ethereum/execution-apis/blob/{"c"*40}/tests/trace_call/two.io) | ❌ | ❌ |']:
            self.assertIn(row, text)
        self.assertIn('[result](../e/fixtures/hive/1.json)', text)

    def test_published_summary_is_derived_from_its_retained_result(self):
        selection = read(ROOT/'reports.lock.json')
        if 'fixtures' not in selection:
            self.skipTest('no fixture replay is published')
        folder = ROOT/selection['fixtures']
        summary = read(folder/'summary.json')
        self.assertEqual(sha(folder/summary['result']), summary['result_sha256'])
        # The inventory and the builds come from the pins, not from what the run happened to contain.
        spec, lock = read(ROOT/'spec.lock.json'), ROOT/selection['matrix']/'clients.lock.json'
        self.assertEqual({k: summary[k] for k in ('fixtures', 'builds')},
                         summarize(json.loads((folder/summary['result']).read_text()), spec['fixtures'], hosted(read(lock))))
        self.assertEqual(summary['lock_sha256'], sha(lock))
        self.assertEqual(summary['spec']['commit'], spec['commit'])

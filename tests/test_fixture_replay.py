import json
from pathlib import Path
import unittest

from trace_interop.cli import ROOT, read, sha
from trace_interop.fixtures import summarize
from trace_interop.presentation import fixtures_page

RESULT = {'clientVersions': {'besu_development': 'b\n', 'reth_release': 'r'}, 'testCases': {
    '1': {'name': 'trace_call/one (besu_development)', 'summaryResult': {'pass': True}},
    '2': {'name': 'trace_call/two (besu_development)', 'summaryResult': {'pass': False}},
    '3': {'name': 'testing_commitBlockV1/commit (besu_development)', 'summaryResult': {'pass': True}},
    '4': {'name': 'client launch (reth_release)', 'summaryResult': {'pass': False}}}}


class FixtureReplayTests(unittest.TestCase):
    def test_only_trace_fixtures_count_and_one_never_run_fails(self):
        self.assertEqual(summarize(RESULT), {'fixtures': ['trace_call/one', 'trace_call/two'], 'builds': {
            'besu_development': {'version': 'b', 'passed': 1, 'failed': ['trace_call/two']},
            'reth_release': {'version': 'r', 'passed': 0, 'failed': ['trace_call/one', 'trace_call/two']}}})

    def test_page_shows_totals_and_each_failure(self):
        summary = {'spec': {'repository': 'https://github.com/ethereum/execution-apis', 'commit': 'c'*40}, 'hive': 'h'*40, 'result': 'hive/1.json', **summarize(RESULT)}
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
        self.assertEqual({k: summary[k] for k in ('fixtures', 'builds')}, summarize(json.loads((folder/summary['result']).read_text())))
        self.assertEqual(summary['lock_sha256'], sha(ROOT/selection['matrix']/'clients.lock.json'))
        self.assertEqual(summary['spec']['commit'], read(ROOT/'spec.lock.json')['commit'])

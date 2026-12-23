"""The tech tree page takes its states and numbers from the tracker; tree.toml only lays it out."""
import importlib.util
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_tech_tree', ROOT/'scripts/build_tech_tree.py')
tech_tree = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tech_tree)

GETH = 'https://github.com/ethereum/go-ethereum/pull/1'
SPEC = 'https://github.com/ethereum/execution-apis/pull/2'
SETTLED = {'fix': 0, 'converged': 0, 'review': 0, 'policy': 0, 'unmeasured': 0}


def node(id, cell, **binding):
    return {'id': id, 'title': id.title(), 'sub': 'v{version}', 'icon': 'gear', 'cell': cell, 'category': 'dev',
            'url': 'https://example.test', 'text': 'Text.'} | binding


def tree():
    return {'layout': {'gutters': [40] * 6}, 'era': [], 'advisor': {}, 'actor': [], 'contributor': [], 'repo': [], 'step': [],
            'node': [node('lib', [0, 0], repos=['org/lib']),
                     node('dev', [1, 0], requires=['lib'], client='x', build='development'),
                     node('rel', [2, 0], requires=['dev'], client='x', build='release'),
                     node('geth', [1, 1], critical=True, pr=GETH),
                     node('fixtures', [2, 1], critical=True, requires=['geth'], done_with='spec', locked_until=['geth'], label='generating'),
                     node('spec', [3, 1], critical=True, requires=['fixtures'], pr=SPEC, locked_until=['fixtures'], progress='converged'),
                     node('hive', [4, 1], critical=True, requires=['spec', 'rel'], status='active', locked_until=['spec'],
                          replay={'build': 'release', 'label': 'releases pass'})]}


def tracker(dev=30, release=30, counts=SETTLED, lib=('merged',), geth='open', spec='open'):
    pr = lambda url, state: {'url': url, 'state': state, 'draft': state == 'open', 'merged_at': None}
    client = {'client': 'x', 'name': 'X', 'counts': counts, 'prs': {'merged': 5, 'open': 1},
              'builds': {'development': {'agree': dev, 'build': ['2.0.0-dev · aaaa']},
                         'release': {'agree': release, 'build': ['1.9.0 · bbbb']}}}
    return {'progress': {'decisions': 33, 'clients': [client]},
            'fixes': {'checked_at': '2026-10-03',
                      'prs': [pr(f'https://github.com/org/lib/pull/{i}', state) for i, state in enumerate(lib)]
                             + [pr(GETH, geth), pr(SPEC, spec)]},
            'status': {'H01': {'policy': 'converged'}, 'H02': {'policy': 'under_review'}},
            'captured': '2026-10-02',
            'fixtures': {'fixtures': ['trace_get/root', 'trace_get/child'],
                         'builds': {'x_release': {'passed': 1, 'failed': ['trace_get/child']}, 'x_development': {'passed': 2, 'failed': []}}}}


def states(data):
    return {n['id']: (n['status'], n['label']) for n in data['nodes']}


class TechTreeTests(unittest.TestCase):
    def test_review_milestone_requires_evidence_for_the_current_revision(self):
        files = tech_tree.load()
        review = files['fixes']['spec_review']
        review['consensus'] = None
        pr = next(p for p in files['fixes']['prs'] if p['url'] == review['url'])
        pr['state'] = 'merged'
        self.assertEqual(states(tech_tree.build(**files))['consensus'][0], 'active')
        review['consensus'] = {'commit': 'old', 'url': review['url']+'#issuecomment-1'}
        self.assertEqual(states(tech_tree.build(**files))['consensus'][0], 'active')
        review['consensus']['commit'] = review['head']
        self.assertEqual(states(tech_tree.build(**files))['consensus'][0], 'done')

    def test_replay_inventory_and_rust_dependencies(self):
        files = tech_tree.load()
        data = tech_tree.build(**files)
        nodes = {n['id']: n for n in data['nodes']}
        for name in ('reth', 'anvil'):
            self.assertIn('evm2', nodes[name]['requires'])
            self.assertNotIn('inspectors', nodes[name]['requires'])
        self.assertIn('nimbus', nodes)
        ref = next(c for c in files['progress']['clients'] if c['client'] == 'geth')
        self.assertEqual(nodes['geth']['progress'][0], ref['builds']['development']['agree'])
        self.assertEqual(nodes['geth-st']['progress'][0], ref['builds']['release']['agree'])
        self.assertIn('geth-st', nodes['hive']['requires'])
        self.assertIn('Geth ', nodes['hive']['summary'])
        self.assertIn('Hive passed', nodes['geth-st']['summary'])
        self.assertEqual(data['totals']['clients'].count('Geth'), 1)
        self.assertEqual(data['totals']['of'], 7 * files['progress']['decisions'])
        self.assertEqual(data['totals']['clients'].count('Nimbus'), 1)
        self.assertEqual(data['milestones']['stable'][1], 5)
        self.assertNotIn('consensus', nodes['geth']['requires'])
        self.assertEqual(data['milestones']['development'], files['progress']['harmonized']['development'])
        self.assertEqual(nodes['fixtures']['status'], 'done')
        files['fixtures']['spec']['commit'] = 'stale'
        self.assertNotEqual(states(tech_tree.build(**files))['fixtures'][0], 'done')

    def test_hive_keeps_missing_releases_and_rejects_stale_pins(self):
        files = tech_tree.load()
        replay = files['fixtures']
        for build in replay['builds'].values():
            build.update(passed=len(replay['fixtures']), failed=[])
        del replay['builds']['besu_release']
        data = tech_tree.build(**files)
        self.assertEqual(data['milestones']['stable'][:2], [4, 5])
        self.assertIn('Besu has no replay', next(n for n in data['nodes'] if n['id']=='hive')['summary'])
        replay['lock_sha256'] = 'old'
        data = tech_tree.build(**files)
        self.assertIsNone(data['milestones']['stable'])
        self.assertNotEqual(states(data)['fixtures'][0], 'done')
        replay['lock_sha256'] = files['lock_sha256']
        replay['fixtures'].append(replay['fixtures'][0])
        self.assertIsNone(tech_tree.build(**files)['milestones']['stable'])

    def test_matching_versions_keep_their_commits_and_a_failed_fixture_never_passes(self):
        files = tracker()
        files['progress']['clients'][0]['builds']['release']['build'] = ['2.0.0-dev · bbbb']
        files['fixtures']['builds']['x_release']['passed'] = 2
        nodes = {n['id']: n for n in tech_tree.build(tree(), **files)['nodes']}
        for commit in ('aaaa', 'bbbb'):
            self.assertIn(commit, nodes['rel']['summary'])
        self.assertEqual(nodes['hive']['progress'][0], 0)

    def test_pr_totals_cover_every_tracked_pr_except_closed(self):
        totals = tech_tree.build(tree(), **tracker(lib=('merged', 'open', 'closed')))['totals']
        self.assertEqual((totals['merged'], totals['open']), (1, 3))

    def test_repository_tree_is_a_laid_out_dag(self):
        data = tech_tree.build(**tech_tree.load())
        nodes = {n['id']: n for n in data['nodes']}
        self.assertEqual(len(nodes), len(data['nodes']))
        cells = [(n['col'], n['row'] + i) for n in data['nodes'] for i in range(n['span'])]
        self.assertEqual(len(cells), len(set(cells)), 'two nodes share a cell')
        self.assertGreaterEqual(len(data['layout']['gutters']), max(n['col'] for n in data['nodes']))
        actors = {a['id'] for a in data['actors']}
        for n in data['nodes']:
            self.assertTrue(set(n['requires']) <= nodes.keys(), n['id'])
            self.assertTrue(n['actor'] is None or n['actor'] in actors, n['id'])
            self.assertTrue(all(nodes[r]['col'] <= n['col'] for r in n['requires']), f'{n["id"]} requires a later column')
        for step in data['steps']:
            self.assertTrue(set(step['nodes']) <= nodes.keys(), step['title'])

        def visit(id, path=()):
            self.assertNotIn(id, path, f'cycle through {id}')
            for r in nodes[id]['requires']:
                visit(r, path + (id,))
        for id in nodes:
            visit(id)

    def test_libraries_are_done_once_no_pr_is_open(self):
        self.assertEqual(states(tech_tree.build(tree(), **tracker(lib=('merged', 'open', 'closed'))))['lib'], ('active', None))
        lib = next(n for n in tech_tree.build(tree(), **tracker(lib=('merged', 'closed')))['nodes'] if n['id'] == 'lib')
        self.assertEqual((lib['status'], lib['prs']), ('done', {'merged': 1, 'open': 0}))

    def test_a_release_is_done_once_it_matches_a_settled_dev_build(self):
        unsettled = states(tech_tree.build(tree(), **tracker(counts=SETTLED | {'converged': 1})))
        self.assertEqual((unsettled['dev'][0], unsettled['rel'][0]), ('active', 'active'))
        self.assertEqual(states(tech_tree.build(tree(), **tracker(release=28)))['rel'][0], 'active')
        unmeasured = states(tech_tree.build(tree(), **tracker(counts=SETTLED | {'unmeasured': 1})))
        self.assertEqual((unmeasured['dev'][0], unmeasured['rel'][0]), ('active', 'active'))
        data = tech_tree.build(tree(), **tracker())
        self.assertEqual((states(data)['dev'][0], states(data)['rel'][0]), ('done', 'done'))
        dev = next(n for n in data['nodes'] if n['id'] == 'dev')
        self.assertEqual((dev['sub'], dev['progress']), ('v2.0.0-dev', [30, 33, 'decisions agree']))

    def test_gates_open_as_their_prs_merge(self):
        draft = tech_tree.build(tree(), **tracker())
        self.assertEqual(states(draft)['geth'], ('active', 'draft PR'))
        self.assertEqual(states(draft)['fixtures'], ('locked', 'waits on Geth'))
        self.assertEqual(states(draft)['spec'], ('locked', 'waits on Fixtures'))
        self.assertEqual(states(draft)['hive'], ('locked', 'waits on Spec'))
        self.assertEqual(draft['researching'], 'geth')

        geth = tech_tree.build(tree(), **tracker(geth='merged'))
        self.assertEqual(states(geth)['fixtures'], ('active', 'generating'))
        self.assertEqual(geth['researching'], 'fixtures')

        merged = tech_tree.build(tree(), **tracker(geth='merged', spec='merged'))
        self.assertEqual({id: states(merged)[id][0] for id in ('fixtures', 'spec', 'hive')},
                         {'fixtures': 'done', 'spec': 'done', 'hive': 'active'})
        self.assertEqual(states(merged)['spec'][1], '1/33 converged')
        self.assertEqual(merged['researching'], 'hive')

    def test_hive_counts_the_releases_that_pass_every_replayed_fixture(self):
        hive = lambda **files: next(n for n in tech_tree.build(tree(), **tracker() | files)['nodes'] if n['id'] == 'hive')
        self.assertEqual(hive()['progress'], [0, 1, 'releases pass'])
        self.assertEqual(hive()['summary'], 'Of the draft’s 2 fixtures, X 1.9.0 passes 1.')
        self.assertIsNone(hive(fixtures=None)['progress'])

    def test_hive_is_done_only_when_its_gate_is_and_every_release_passes_every_fixture(self):
        passing = {'fixtures': ['trace_get/root'], 'builds': {'x_release': {'passed': 1, 'failed': []}}}
        hive = lambda **files: states(tech_tree.build(tree(), **tracker(geth='merged', spec='merged') | files))['hive'][0]
        self.assertEqual(hive(fixtures=passing), 'done')
        self.assertEqual(states(tech_tree.build(tree(), **tracker() | {'fixtures': passing}))['hive'][0], 'locked')
        # No fixture, no replayed release and no replay at all are not a pass.
        for unproven in [{'fixtures': [], 'builds': {'x_release': {'passed': 0, 'failed': []}}},
                         {'fixtures': ['trace_get/root'], 'builds': {'x_development': {'passed': 1, 'failed': []}}}, None]:
            self.assertEqual(hive(fixtures=unproven), 'active')

    def test_a_completed_project_has_every_node_done(self):
        passing = {'fixtures': ['trace_get/root'], 'builds': {'x_release': {'passed': 1, 'failed': []}, 'x_development': {'passed': 1, 'failed': []}}}
        data = tech_tree.build(tree(), **tracker(geth='merged', spec='merged') | {'fixtures': passing})
        self.assertEqual({status for status, _ in states(data).values()}, {'done'})
        self.assertIsNone(data['researching'])

    def test_medals_follow_the_date_each_dev_build_was_done(self):
        t = tree()
        t['node'] += [node('late', [1, 2], client='x', build='development', agreed_on='2026-10-20'),
                      node('early', [1, 3], client='x', build='development', agreed_on='2026-10-17')]
        medals = {n['id']: n['medal'] for n in tech_tree.build(t, **tracker())['nodes']}
        self.assertEqual(medals['early'], {'place': 1, 'date': '2026-10-17'})
        self.assertEqual(medals['late'], {'place': 2, 'date': '2026-10-20'})
        self.assertIsNone(medals['dev'])

    def test_every_done_dev_build_has_its_date_recorded(self):
        files = tech_tree.load()
        nodes = {n['id']: n for n in tech_tree.build(**files)['nodes']}
        for spec in files['tree']['node']:
            if spec.get('build') == 'development' and nodes[spec['id']]['status'] == 'done':
                self.assertIsNotNone(nodes[spec['id']]['medal'], f'{spec["id"]} is done: add agreed_on with the capture date to tree.toml')

    def test_page_embeds_the_data_once(self):
        template = (tech_tree.SITE/'index.html').read_text()
        self.assertEqual(template.count(tech_tree.PLACEHOLDER), 1)
        data = tech_tree.build(tree(), **tracker()) | {'nodes': [{'text': 'closes </script> early'}]}
        page = tech_tree.render(data, template)
        payload = re.search(r'<script id="tree-data" type="application/json">(.*?)</script>', page, re.DOTALL).group(1)
        self.assertEqual(json.loads(payload), data)


if __name__ == '__main__':
    unittest.main()

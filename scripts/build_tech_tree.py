"""Build the trace_* tech tree page from site/tech-tree/tree.toml and the tracker.

tree.toml holds the layout and wording; every number and state comes from the tracker:
reports/progress.json (client builds), decisions/fixes.json (PR states), decisions/status.json (policy) and the
fixture replay that reports.lock.json selects (the draft's fixtures in upstream Hive).
The page is site/tech-tree/index.html with that data embedded, written to site/dist/index.html.
Standard library only, so Cloudflare's build image runs it without installing the project.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/'site/tech-tree'
PLACEHOLDER = '{{TREE_DATA}}'
UNSETTLED = ('fix', 'converged', 'review', 'policy', 'unmeasured')
# The site is built without the tracker package. Hive uses repository names.
HIVE_NAMES = {'geth': 'go-ethereum', 'nimbus': 'nimbus-el'}


def plural(count, word):
    return f'{count} {word}' + ('' if count == 1 else 's')


def repository(url):
    return '/'.join(url.split('/')[3:5])


def client_facts(spec, client, decisions):
    """A client build's agreement, version and PR counts; a dev build is done once nothing is unsettled or unmeasured."""
    builds = client['builds']
    build, dev = builds[spec['build']], builds['development']
    version = build['build'][0].split(' · ')[0]
    if 'release' in builds and builds['release']['build'][0].split(' · ')[0] == dev['build'][0].split(' · ')[0]:
        version = build['build'][0]
    settled = not any(client['counts'][key] for key in UNSETTLED)
    facts = {'sub': spec['sub'].format(version=version), 'progress': [build['agree'], decisions, 'decisions agree']}
    if spec['build'] == 'development':
        counts, prs = client['counts'], client['prs']
        notes = [f'{counts["fix"]} more covered by submitted fixes' if counts['fix'] else '',
                 f'{plural(counts["converged"], "converged difference")} without a complete fix' if counts['converged'] else '',
                 f'{len(client["partial"])} with partial fixes' if client.get('partial') else '',
                 f'{plural(counts["unmeasured"], "decision")} not fully measured' if counts['unmeasured'] else '']
        facts |= {'status': 'done' if settled else 'active', 'prs': {'merged': prs['merged'], 'open': prs['open']},
                  'summary': f'Agrees on {build["agree"]} of {decisions} decisions'
                             + ''.join(f'; {note}' for note in notes if note) + '. '
                             + f'{plural(prs["merged"], "PR")} merged, {prs["open"]} open.'}
    else:
        behind = dev['agree'] - build['agree']
        facts |= {'status': 'done' if settled and not behind else 'active',
                  'summary': f'{version} agrees on {build["agree"]} of {decisions} decisions'
                             + f'. The development build {dev["build"][0]} agrees on {dev["agree"]}.'}
    return facts


def library_facts(spec, prs):
    """PR counts over the node's repositories; closed PRs don't count."""
    states = [pr['state'] for pr in prs.values() if repository(pr['url']) in spec['repos']]
    merged, open_ = states.count('merged'), states.count('open')
    return {'status': 'active' if open_ else 'done', 'prs': {'merged': merged, 'open': open_},
            'summary': f'{plural(merged, "PR")} merged, {open_} open.'}


def pr_facts(spec, prs):
    pr = prs[spec['pr']]
    if pr['state'] == 'merged':
        return {'status': 'done', 'label': 'merged'}
    if pr['state'] == 'closed':
        return {'status': 'locked', 'label': 'closed without merge'}
    return {'status': 'active', 'label': 'draft PR' if pr['draft'] else 'open PR'}


def replay_facts(spec, fixtures, clients, required):
    """A missing release stays in the denominator even if its entire replay disappeared."""
    total, channel = len(fixtures['fixtures']), spec['replay']['build']
    ids = {HIVE_NAMES.get(client, client): client for client in clients}
    ran = {ids[name.rsplit('_', 1)[0]]: build for name, build in fixtures['builds'].items() if name.endswith('_' + channel)}
    passed = {name: build['passed'] for name, build in ran.items()}
    versions = {client: clients[client]['builds'][channel]['build'][0].split(' · ')[0] for client in passed}
    passing = sum(type(count) is int and count == total > 0 and not ran[name]['failed']
                  for name, count in passed.items())
    results = [f'{clients[client]["name"]} {versions[client]} passes {count}'
               for client, count in sorted(passed.items(), key=lambda item: -item[1])]
    results.extend(f'{clients[client]["name"]} has no replay' for client in sorted(required - passed.keys()))
    return {'progress': [passing, len(results), spec['replay']['label']], 'reached': 0 < len(results) == passing,
            'summary': f'Of the draft’s {total} fixtures, ' + ', '.join(results) + '.' if results else 'No replay is available.'}


def build(tree, progress, fixes, status, captured, fixtures, draft=None, supplemented=None, lock_sha256=None):
    """The page data: tree.toml's nodes with states, labels, progress and PR counts from the tracker."""
    decisions = progress['decisions']
    clients = {client['client']: client for client in progress['clients'] + progress.get('separate', [])}
    prs = {pr['url']: pr for pr in fixes['prs']}
    converged = sum(entry['policy'] == 'converged' for entry in status.values())
    names = draft['fixtures'] if draft else fixtures['fixtures'] if fixtures else []
    ready = bool(names and fixtures and len(names) == len(set(names)) and sorted(names) == sorted(fixtures['fixtures'])
                 and (not draft or fixtures.get('spec', {}).get('commit') == draft['commit'])
                 and (not lock_sha256 or fixtures.get('lock_sha256') == lock_sha256))

    nodes = {}
    for spec in tree['node']:
        col, row = spec['cell']
        node = {'id': spec['id'], 'title': spec['title'], 'sub': spec['sub'], 'icon': spec['icon'], 'col': col, 'row': row,
                'span': spec.get('span', 1), 'category': spec['category'], 'critical': spec.get('critical', False),
                'requires': spec.get('requires', []), 'actor': spec.get('actor'), 'also': spec.get('also'), 'url': spec['url'],
                'text': spec['text'], 'tag': spec.get('tag'), 'label': spec.get('label'), 'status': spec.get('status', 'active'),
                'summary': None, 'progress': None, 'prs': None, 'medal': None}
        if 'client' in spec:
            node |= client_facts(spec, clients[spec['client']], decisions)
            if ready and spec['build'] == 'release':
                name = HIVE_NAMES.get(spec['client'], spec['client'])
                result = fixtures['builds'].get(name + '_release')
                if result:
                    node['summary'] += f' Hive passed {result["passed"]} of {len(names)} draft fixtures.'
        elif 'repos' in spec:
            node |= library_facts(spec, prs)
        elif 'pr' in spec:
            node |= pr_facts(spec, prs)
            if 'reference' in spec:
                ref = clients[spec['reference']]['builds']['development']
                node['progress'] = [ref['agree'], decisions, 'reference checks agree']
                node['summary'] = f'{ref["build"][0]} agrees on {ref["agree"]} of {decisions} decisions. Counted separately.'
        elif spec.get('reviews'):
            review = fixes['spec_review']
            latest = {entry['author']: entry for entry in review['reviews']}
            evidence = review.get('consensus')
            accepted = bool(evidence and evidence['commit'] == review['head'] and evidence['url'].startswith(review['url']+'#'))
            node |= {'status': 'done' if accepted else 'active',
                     'label': 'recorded' if accepted else plural(len(latest), 'reviewer'),
                     'summary': ' '.join(f'@{author} {entry["state"].replace("_", " ").lower()} on {entry["commit"][:8]} ({entry["date"]}).'
                                         for author, entry in latest.items()) +
                                ('' if accepted else ' No consensus conclusion recorded for '+review['head'][:8]+'.'),
                     'url': evidence['url'] if accepted else review['url']}
        elif spec.get('generated'):
            node |= {'status': 'done' if ready and draft else 'active',
                     'label': plural(len(names), 'fixture') if ready and draft else 'check pins',
                     'summary': f'The replay uses all {len(names)} fixtures at {draft["commit"][:8]}.' if ready and draft else 'Matching fixture evidence is missing.'}
        if 'replay' in spec and ready:
            required = {n['client'] for n in tree['node'] if n['id'] in node['requires'] and n.get('build') == spec['replay']['build']}
            node |= replay_facts(spec, fixtures, clients, required)
        if spec.get('progress') == 'converged':
            node |= {'progress': [converged, decisions, 'decisions converged'], 'label': f'{converged}/{decisions} converged',
                     'summary': f'{converged} of {decisions} decisions have converged on a policy.'}
        nodes[spec['id']] = node

    # States that depend on other nodes, in file order.
    for spec in tree['node']:
        node = nodes[spec['id']]
        if 'done_with' in spec and nodes[spec['done_with']]['status'] == 'done':
            node['status'] = 'done'
        waiting = [nodes[other] for other in spec.get('locked_until', []) if nodes[other]['status'] != 'done']
        # A replayed suite is done once its gates are and every build of its channel passes every fixture.
        if node.pop('reached', False) and not waiting:
            node['status'] = 'done'
        if waiting and node['status'] != 'done':
            node |= {'status': 'locked', 'label': f'waits on {waiting[0]["title"]}'}
    # Medals in the order dev builds were first done; a stable sort breaks ties by file order.
    finished = sorted((spec for spec in tree['node'] if 'agreed_on' in spec), key=lambda spec: spec['agreed_on'])
    for place, spec in enumerate(finished, 1):
        nodes[spec['id']]['medal'] = {'place': place, 'date': spec['agreed_on']}
    for node in nodes.values():
        node['allows'] = [other['id'] for other in nodes.values() if node['id'] in other['requires']]
    researching = next((node for node in sorted(nodes.values(), key=lambda n: n['col'])
                        if node['critical'] and node['status'] == 'active'), None)
    if researching:
        researching['now'] = True

    if not researching:
        researching = next((n for n in nodes.values() if n['status'] == 'active'), None)
        if researching:
            researching['now'] = True
    clients = progress['clients']
    states = {pr['url']: pr['state'] for pr in fixes['prs']}  # a PR listed for several clients counts once
    return {
        'decisions': decisions,
        'captured': captured,
        'supplemented': supplemented,
        'milestones': {'policy': converged, **progress.get('harmonized', {}),
                       'fixtures': len(names) if ready else 0,
                       'stable': nodes.get('hive', {}).get('progress')},
        'fixes_checked': fixes['checked_at'],
        'researching': researching and researching['id'],
        'totals': {'agree': sum(client['builds']['development']['agree'] for client in clients),
                   'of': len(clients) * decisions,
                   'merged': sum(state == 'merged' for state in states.values()),
                   'open': sum(state == 'open' for state in states.values()),
                   'clients': [client['name'] for client in clients]},
        'layout': tree['layout'],
        'eras': tree['era'],
        'advisor': tree['advisor'],
        'nodes': list(nodes.values()),
        'actors': tree['actor'],
        'contributors': tree['contributor'],
        'repos': [repo | {'url': f'https://github.com/{repo["name"]}'} for repo in tree['repo']],
        'steps': tree['step'],
    }


def load(root=ROOT):
    """The tracker files the page reads, as build() arguments."""
    read = lambda path: json.loads((root/path).read_text())
    selection = read('reports.lock.json')
    matrix = selection['matrix']
    extra = [read(f'{run}/manifest.json')['started_at'][:10] for run in selection['runs'] if not run.startswith(matrix+'/')]
    return {'tree': tomllib.loads((root/'site/tech-tree/tree.toml').read_text()),
            'lock_sha256': hashlib.sha256((root/matrix/'clients.lock.json').read_bytes()).hexdigest(),
            'draft': read('spec.lock.json'), 'supplemented': max(extra, default=None),
            'progress': read('reports/progress.json'),
            'fixes': read('decisions/fixes.json'),
            'status': read('decisions/status.json'),
            'captured': read(f'{matrix}/preflight.json')['checked_at'][:10],
            'fixtures': read(f'{selection["fixtures"]}/summary.json') if 'fixtures' in selection else None}


def render(data, template):
    """Embed the data in the page; `</` is escaped so text can't close the script element."""
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return template.replace(PLACEHOLDER, payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--out', type=Path, default=ROOT/'site/dist', help='output directory (default: site/dist)')
    args = parser.parse_args()
    data = build(**load())
    data['commit'] = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, check=True,
                                    capture_output=True, text=True).stdout.strip()
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out/'index.html').write_text(render(data, (SITE/'index.html').read_text()))
    print(f'wrote {args.out/"index.html"} ({len(data["nodes"])} nodes, commit {data["commit"]})')


if __name__ == '__main__':
    main()

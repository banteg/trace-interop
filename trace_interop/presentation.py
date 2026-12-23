"""Maintainer-facing views of the independently evaluated observations."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from graphlib import CycleError, TopologicalSorter
import json
import os
import re

from .cli import write
from .fixtures import SPEC, standing
from .progress import BUCKETS, bucket, pr_counts, svg, work_svg
from .versions import lagging_development
from .status import decision_status, harmonization_blockers, BLOCKERS, LEGEND, NATIVE_CLIENTS, REPORTED_CLIENTS, REFERENCE_BUILDS, RELEASE_BUILDS, POSITIONS, NO_POSITION, POSITION_LEGEND, check_positions, client_positions, position_source


SOURCE_GROUPS = {
    'H01': ['replay'], 'H02': ['lookup'], 'H03': ['filter'],
    'H04': ['filter'], 'H05': ['filter', 'frames'], 'H06': ['lookup', 'replay'],
    'H07': ['replay'], 'H08': ['replay', 'call'], 'H09': ['frames'],
    'H10': ['frames'], 'H11': ['call'], 'H12': ['raw'], 'H13': ['raw'],
    'H14': ['raw', 'call'], 'H15': ['call'], 'H16': ['call', 'state'],
    'H17': ['state'], 'H18': ['state', 'replay'], 'H19': ['vm', 'replay'],
    'H20': ['vm'], 'H21': ['vm'], 'H22': ['frames'], 'H23': ['filter'],
    'H24': ['frames'], 'H25': ['raw', 'replay'], 'H26': ['state'],
    'H27': ['filter'], 'H28': ['call'], 'H29': ['frames'],
    'H30': ['bounds'], 'H31': ['many'], 'H32': ['tags', 'many'],
    'H33': ['filter'],
}
BAD = {'change_needed', 'unsupported'}
PR_FIELDS = {'url', 'title', 'client', 'decisions', 'partial', 'state', 'draft', 'merged_at', 'note',
             'depends_on', 'conflicts_with', 'verified_cases', 'verified_error_code', 'verified_result', 'backports', 'uptake'}
STAGES = ['open', 'merged', 'released', 'in client', 'in measured build', 'verified']
CHANNELS = {'release': 'stable', 'development': 'dev', 'trace': 'master'}
STAGE_STYLES = {
    'open': 'fill:#f6f8fa,stroke:#8c959f,color:#1f2328',
    'merged': 'fill:#ddf4ff,stroke:#0969da,color:#1f2328',
    'released': 'fill:#fbefff,stroke:#8250df,color:#1f2328',
    'in client': 'fill:#fff8c5,stroke:#9a6700,color:#1f2328',
    'in measured build': 'fill:#dafbe1,stroke:#1a7f37,color:#1f2328',
    'verified': 'fill:#1a7f37,stroke:#116329,color:#ffffff',
    'closed': 'fill:#ffebe9,stroke:#cf222e,color:#1f2328',
    'done': 'fill:#ffffff,stroke:#1a7f37,color:#1f2328',
    'pending': 'fill:#ffffff,stroke:#8c959f,stroke-dasharray:4 3,color:#57606a',
}


def relative(path, parent):
    return os.path.relpath(path, parent).replace(os.sep, '/')


def cell(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')


def table(headers, rows):
    lines = ['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join('---' for _ in headers) + ' |']
    lines.extend('| ' + ' | '.join(cell(c) for c in row) + ' |' for row in rows)
    return '\n'.join(lines) + '\n\n'


def save(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(line.rstrip() for line in text.splitlines()).rstrip() + '\n')


def family(client):
    return next((f for builds in (REFERENCE_BUILDS, RELEASE_BUILDS)
                 for f, build in builds.items() if build == client), client.split('_')[0])


def release_build(f):
    return RELEASE_BUILDS.get(f, f + '_release')


def source_revision(client, version, revisions):
    refs = [ref for ref in revisions.get(client, []) if ref['version'] == version]
    if len(refs) > 1:
        raise ValueError(f'ambiguous source revision for {client}: {version}')
    return refs[0] if refs else None


def version_label(version):
    compact = version.removeprefix('Reth Version: ').removeprefix('anvil Version: ').removeprefix('besu/v').removeprefix('Geth/v').removeprefix('Nimbus/v').split('/')[0]
    return re.sub(r'[+-][0-9a-f]{7,40}(?:-\d{4}-\d{2}-\d{2})?$', '', compact)


def build_label(client, version, revisions):
    """Show the captured version and exact source identity, not its update channel."""
    ref = source_revision(client, version, revisions)
    return version_label(version) + ' · ' + (ref['commit'][:8] if ref else 'commit not recorded')


def verdict(checks):
    statuses = {c['status'] for c in checks}
    if 'unsupported' in statuses:
        return 'Method unavailable'
    if 'change_needed' in statuses:
        return 'Differs'
    substantive = statuses - {'control','not_applicable'}
    if 'unassessed' in substantive or 'blocked' in substantive:
        if substantive & {'matches','observation'}:
            return 'Partially assessed'
        return 'Not assessed' if 'unassessed' in substantive else 'Blocked'
    # Extension evidence (an explicit H12 block selector) is recorded, but it does not hold open a
    # verdict that the topic's own baseline checks settle.
    if any(c['status'] == 'observation' and not (c.get('extension') and 'matches' in statuses) for c in checks):
        return 'Policy open'
    if 'matches' in statuses:
        return 'Checked cases agree'
    if statuses and not substantive:
        return 'Control / not applicable'
    return 'Not assessed'


def display_verdict(checks, fixes=()):
    """Link submitted (pr, partial) fixes to a difference, missing method or partial assessment; only a complete fix replaces it."""
    label = verdict(checks)
    icon = {
        'Checked cases agree': '✅',
        'Differs': '⚠️',
        'Method unavailable': '⛔',
        'Partially assessed': '🟡',
        'Not assessed': '⚪',
        'Policy open': '❔',
        'Blocked': '🚧',
        'Control / not applicable': '🔎',
    }[label]
    if not fixes or label not in ('Differs', 'Method unavailable', 'Partially assessed'):
        return f'{icon} {label}'
    links = ' · '.join(f'[{pr["label"]}]({pr["url"]})' + (' (partial fix)' if partial else '') for pr, partial in fixes)
    return f'{icon} {label} · {links}' if all(partial for _, partial in fixes) else f'🛠️ Fix submitted: {links}'


def blocker_summary(decision, records, names, limit=3):
    """What still blocks harmonization: the development builds first, then the stable releases."""
    for channel, label in (('development', 'development builds'), ('release', 'stable releases')):
        blockers = harmonization_blockers(decision, records, channel)
        if not blockers:
            continue
        grouped = defaultdict(lambda: defaultdict(list))
        for client, case, reason in blockers:
            grouped[client][reason].append(case)
        lines = []
        for client, reasons in grouped.items():
            parts = []
            for reason, cases in reasons.items():
                cases = [c for c in cases if c]
                shown = ', '.join(f'[{c.split("/", 1)[1]}](../cases/{c}.md)' for c in cases[:limit])
                more = f' and {len(cases) - limit} more' if len(cases) > limit else ''
                parts.append(BLOCKERS[reason] + (f' in {len(cases)} {"case" if len(cases) == 1 else "cases"} ({shown}{more})' if cases else ''))
            lines.append(f'- **{names.get(client, "All clients")}:** ' + '; '.join(parts))
        return f'Blocking harmonization on the {label}:\n\n' + '\n'.join(lines) + '\n\n'
    return ''


def placements(selected, by_client, topics):
    """{section: {topic: builds}} for a client page, each build placed by its own verdict: `differs`, `gaps`, `agree`
    or `unchecked`, and under `observations` as well when it has any (a policy-open build has no other section).
    Method availability (H01) is placed only where it differs."""
    placed = {section: defaultdict(list) for section in ('differs', 'observations', 'gaps', 'agree', 'unchecked')}
    for topic in topics:
        for c in selected:
            checks = by_client[c].get(topic, [])
            if any(q['status'] == 'observation' for q in checks):
                placed['observations'][topic].append(c)
            found = verdict(checks)
            section = ('differs' if found in ('Differs', 'Method unavailable')
                       else 'gaps' if any(q['status'] in ('blocked', 'unassessed') for q in checks)
                       else None if found == 'Policy open' else 'agree' if found == 'Checked cases agree' else 'unchecked')
            if section == 'differs' or section and topic != 'H01':
                placed[section][topic].append(c)
    return placed


def timestamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def check_fixes(fixes, decisions, families):
    """Validate related PRs, their edges and the library graph against the ledger and client families, and label them."""
    # A PR that reaches several clients is listed once for each, with that client's decisions, cases and uptake.
    urls = [pr['url'] for pr in fixes['prs']]
    if len(fixes['prs']) != len({(pr['url'], pr['client']) for pr in fixes['prs']}):
        raise ValueError('duplicate fix PR')
    for repo, library in fixes.get('libraries', {}).items():
        if (not library['crates'] or repo in library['consumers'] or not {repo, *library['consumers']} <= set(fixes['repositories'])
                or not set(library.get('retired_consumers', [])) <= set(library['consumers'])):
            raise ValueError(f'invalid library: {repo}')
    for pr in fixes['prs']:
        match = re.fullmatch(r'https://github\.com/([^/]+/[^/]+)/pull/(\d+)', pr['url'])
        lists = {key: pr.get(key, []) for key in ('depends_on', 'conflicts_with', 'verified_cases')}
        edges = lists['depends_on'] + lists['conflicts_with']
        if (not match or match[1] not in fixes['repositories'] or pr['client'] not in {*families, None}
                or not set(pr['decisions']) <= set(decisions) or not set(pr.get('partial', [])) <= set(pr['decisions'])
                or pr['state'] not in ('open', 'merged', 'closed') or (pr['state'] == 'merged') != bool(pr['merged_at'])
                or not set(pr) <= PR_FIELDS or ('uptake' in pr and pr['state'] != 'merged')
                or any(len(values) != len(set(values)) for values in lists.values())
                or pr.get('verified_cases') == []
                or ('verified_error_code' in pr and (type(pr['verified_error_code']) is not int or not lists['verified_cases']))
                or ('verified_result' in pr and (pr['verified_result'] is not True or not lists['verified_cases'] or 'verified_error_code' in pr))
                or not set(edges) <= set(urls) or pr['url'] in edges
                or not all(re.fullmatch(r'[\w.-]+(/[\w.-]+)+', case) for case in lists['verified_cases'])
                or any(not other.startswith(f'https://github.com/{match[1]}/pull/') for other in pr.get('backports', []))):
            raise ValueError(f'invalid fix PR: {pr["url"]}')
        pr['repository'] = match[1]
        pr['label'] = f'{fixes["repositories"][match[1]]} #{match[2]}'
        pr['order'] = (fixes['repositories'][match[1]].lower(), int(match[2]))
    prs = {pr['url']: pr for pr in fixes['prs']}
    for pr in fixes['prs']:
        for other in pr.get('conflicts_with', []):
            if pr['url'] not in prs[other].get('conflicts_with', []):
                raise ValueError(f'conflict not recorded on both PRs: {pr["url"]} and {other}')
    try:
        tuple(TopologicalSorter({pr['url']: pr.get('depends_on', []) for pr in fixes['prs']}).static_order())
    except CycleError as error:
        raise ValueError('dependency cycle: ' + ' -> '.join(error.args[1])) from None
    return fixes


def measured_builds(pairs, revisions):
    """{client: source ref} of the latest committed build captured for each client, from (client, version) pairs."""
    refs = defaultdict(list)
    for client, version in pairs:
        if (ref := source_revision(client, version, revisions)):
            refs[client].append(ref)
    return {client: max(found, key=lambda ref: timestamp(ref['committed_at'])) for client, found in refs.items()}


def library_chain(libraries, repo, target):
    """The repositories a change in library `repo` passes through to reach client repository `target`: the shortest
    path along the libraries' consumers, both ends included."""
    paths = [[repo]]
    for path in paths:
        for consumer in libraries[path[-1]]['consumers']:
            if consumer == target:
                return path + [target]
            if consumer in libraries and consumer not in path:
                paths.append(path + [consumer])
    raise ValueError(f'no library chain from {repo} to {target}')


def fix_verified(pr, checks):
    """Whether one build's checks confirm a fix: each of its `verified_cases` has checks on the PR's decisions
    (on any topic when it lists none) and all of them match; without that list, every decision it fully covers agrees."""
    if 'verified_cases' in pr:
        topics = pr['decisions'] or list(checks)
        found = [[c for t in topics for c in checks.get(t, []) if f'{c["corpus"]}/{c["case"]}' == case
                  and c['status'] not in ('control', 'observation')] for case in pr['verified_cases']]
        # An optional error code can be the entire scope of a particular PR.
        # It distinguishes versions here without changing any policy verdict.
        return all(cases and all(c['status'] == 'matches' for c in cases)
                   and ('verified_error_code' not in pr or any(c.get('rpc_code') == pr['verified_error_code'] for c in cases))
                   and (not pr.get('verified_result') or any(c.get('rpc_result') is True for c in cases))
                   for cases in found)
    complete = [t for t in pr['decisions'] if t not in pr.get('partial', [])]
    return bool(complete) and all(verdict(checks.get(t, [])) == 'Checked cases agree' for t in complete)


def fix_progress(fixes, builds, by_client):
    """Derive each PR's stage offline from its recorded uptake facts and the current assessment.

    `builds` is {client: source ref} of the measured builds and `by_client` their checks by topic. Sets
    `chain` (for a library PR, the repositories from the PR to its client), `builds` and `verified` (the
    measured clients that contain or confirm the fix) and `stage`: `closed`, or the furthest of STAGES reached.
    """
    libraries = fixes.get('libraries', {})
    for pr in fixes['prs']:
        own = {c: ref for c, ref in builds.items() if family(c) == pr['client']}
        targets = {ref['repository'].removeprefix('https://github.com/') for ref in own.values()}
        if len(targets) > 1:
            raise ValueError(f'measured {pr["client"]} builds come from several repositories: {sorted(targets)}')
        pr['chain'] = library_chain(libraries, pr['repository'], *targets) if pr['repository'] in libraries and targets else []
        # Keep historical releases and uptake in the catalog. Once a client switches
        # implementations, another release on that old path cannot fix its current build.
        pr['retired'] = any(b in libraries[a].get('retired_consumers', []) for a, b in zip(pr['chain'], pr['chain'][1:]))
        facts = pr.get('uptake', {})
        known = facts.get('builds', {})
        if pr['state'] == 'merged' and (missing := sorted(c for c, ref in own.items() if ref['commit'] not in known)):
            raise ValueError(f'{pr["url"]} has no uptake facts for {", ".join(missing)}; run scripts/refresh_fixes.py')
        seen = {f'{c["corpus"]}/{c["case"]}' for client in own for checks in by_client.get(client, {}).values() for c in checks}
        if seen and (unknown := set(pr.get('verified_cases', [])) - seen):
            raise ValueError(f'{pr["url"]} lists unmeasured verified cases: {", ".join(sorted(unknown))}')
        pr['builds'] = sorted(c for c, ref in own.items() if pr['state'] == 'merged' and known[ref['commit']])
        pr['verified'] = [c for c in pr['builds'] if fix_verified(pr, by_client.get(c, {}))]
        reached = [pr['state'] == 'merged', bool(facts.get('releases')), bool(facts.get('client')), bool(pr['builds']), bool(pr['verified'])]
        pr['stage'] = 'closed' if pr['state'] == 'closed' else STAGES[max((i + 1 for i, r in enumerate(reached) if r), default=0)]
    return fixes


def pending_fixes(fixes, client, topic):
    """(pr, partial) for this build and decision: open, or merged but not yet in the build (see fix_progress)."""
    return [(pr, topic in pr.get('partial', [])) for pr in sorted(fixes['prs'], key=lambda pr: pr['order'])
            if pr['client'] == family(client) and topic in pr['decisions'] and not pr.get('retired')
            and (pr['state'] == 'open' or pr['state'] == 'merged' and client not in pr['builds'])]


def merged_fixes(fixes, topic):
    """(client, source) for merged, complete native-client fixes of a decision: agreement by implementation."""
    return [(pr['client'], {'label': pr['label'], 'url': pr['url']}) for pr in sorted(fixes['prs'], key=lambda pr: pr['order'])
            if pr['state'] == 'merged' and pr['client'] in NATIVE_CLIENTS and topic in pr['decisions'] and topic not in pr.get('partial', [])]


def fix_change(pr, prs):
    """The PR title without its conventional-commit scope, plus any tracking note and its order relative to other PRs."""
    change = re.sub(r'^[\w./-]+(\([^)]*\))?!?: ', '', pr['title'])
    relations = ([f'after {prs[url]["label"]}' for url in pr.get('depends_on', [])]
                 + [f'conflicts with {prs[url]["label"]}' for url in pr.get('conflicts_with', [])])
    return change[:1].upper() + change[1:] + (f'; {pr["note"]}' if pr.get('note') else '') + ''.join(f' · {r}' for r in relations)


def verifiable(pr):
    """Whether a build can confirm this PR: it lists `verified_cases` or fully covers a decision."""
    return 'verified_cases' in pr or any(t not in pr.get('partial', []) for t in pr['decisions'])


def stage_cells(pr, names):
    """Merged, Released, In client, In measured build and Verified cells; — where a stage is not reached or does not apply."""
    facts = pr.get('uptake', {})
    released = ' → '.join(f'[{names[r["repo"]]} {r["tag"]}](https://github.com/{r["repo"]}/tree/{r["tag"]})' for r in facts.get('releases', []))
    client = facts.get('client')
    channels = lambda clients: ', '.join(CHANNELS[c.rsplit('_', 1)[1]] for c in clients) or '—'
    return [utc_date(pr['merged_at']) if pr['merged_at'] else '—', released or '—',
            f'[{utc_date(client["date"])}](https://github.com/{pr["chain"][-1]}/commit/{client["commit"]})' if client else '—',
            channels(pr['builds']), channels(pr['verified']) if verifiable(pr) or pr['state'] != 'merged' else 'no cases' if pr['decisions'] else 'n/a']


def fixes_graph(section, prs, names):
    """A Mermaid flowchart of the road ahead for a client: each PR not yet in any measured build, with the
    prerequisites, conflicts, and library release and client bump steps it still waits on. PR nodes are
    styled by stage (a landed prerequisite appears as a single node), steps as done or pending."""
    nodes, edges = {}, {}
    unfinished = lambda pr: not pr.get('retired') and (pr['state'] == 'open' or pr['state'] == 'merged' and not pr['builds'])

    def node(label, shape, style):
        key = re.sub(r'\W+', '_', label)
        nodes[key] = f'{key}{shape[0]}"{label}"{shape[1]}:::{style.replace(" ", "_")}'
        return key

    for pr in section:
        if not unfinished(pr) or not (pr['chain'] or pr.get('depends_on') or pr.get('conflicts_with')):
            continue
        this = node(pr['label'], '[]', pr['stage'])
        for url in pr.get('depends_on', []):
            edges[f'{node(prs[url]["label"], "[]", prs[url]["stage"])} --> {this}'] = None
        for url in pr.get('conflicts_with', []):
            if not unfinished(prs[url]):
                continue
            other = node(prs[url]['label'], '[]', prs[url]['stage'])
            if f'{other} -. conflicts .- {this}' not in edges:
                edges[f'{this} -. conflicts .- {other}'] = None
        releases = pr.get('uptake', {}).get('releases', [])
        previous, reached = this, pr['state'] == 'merged'
        for i, repo in enumerate(pr['chain'][:-1]):
            reached = reached and i < len(releases)
            label = f'{names[repo]} {releases[i]["tag"]}' if reached else f'next {names[repo]} release'
            step = node(label, ('([', '])'), 'done' if reached else 'pending')
            edges[f'{previous} {"-->" if reached else "-.->"} {step}'] = None
            previous = step
        if pr['chain']:
            reached = reached and bool(pr['uptake'].get('client'))
            bump = node(f'{names[pr["chain"][-1]]} takes {label}', ('[[', ']]'), 'done' if reached else 'pending')
            edges[f'{previous} {"-->" if reached else "-.->"} {bump}'] = None
    if not edges:
        return ''
    styles = sorted({line.rsplit(':::', 1)[1] for line in nodes.values()}, key=lambda s: list(STAGE_STYLES).index(s.replace('_', ' ')))
    return ('```mermaid\nflowchart LR\n' + ''.join(f'  {line}\n' for line in [*nodes.values(), *edges])
            + ''.join(f'  classDef {style} {STAGE_STYLES[style.replace("_", " ")]}\n' for style in styles) + '```\n\n')


def fixes_page(fixes, root, parent, clients):
    """Related PRs by client family, with the stage each has reached; `clients` is the editorial client catalog."""
    names = fixes['repositories']
    prs = {pr['url']: pr for pr in fixes['prs']}
    text = ('# Client fixes\n\n'
            f'Upstream PRs for the measured differences, and how far each has travelled toward a verified build. Status checked **{fixes["checked_at"]}**. '
            'Generated from [fixes.json](../decisions/fixes.json); `uv run python scripts/refresh_fixes.py` refreshes its PR states and uptake facts.\n\n'
            'A library PR that reaches several clients is listed under each, with that client’s own stages. A library PR is **released** in the first tag containing it at each library hop, and **in client** from the commit where the client’s default-branch `Cargo.lock` first pins that release. '
            'Any PR is **in measured build** once a build the current reports assess contains it (its commit, a listed backport of it, a copy of either in a release history that was rewritten, or its lockfile), and **verified** once that build agrees on every decision the PR fully covers, or on its listed `verified_cases`. '
            'An optional `verified_error_code` checks the exact code promised by the patch. A recommended code remains optional in the draft score. '
            'For selector fixes, `verified_result` requires an observed result even where rejecting an unavailable selector would meet the draft. '
            f'A PR that covers only part of its decisions needs `verified_cases` to be confirmed. **{sum(pr["state"] == "merged" and bool(pr["decisions"]) and not verifiable(pr) for pr in fixes["prs"])}** merged PRs still need cases. '
            'A PR with no decision (tests, tooling, refactors) shows **n/a**. '
            'A pending PR covering the whole decision earns 🛠️ Fix submitted. Partial fixes keep the measured verdict. A former dependency stays in the history and cannot count as a pending fix. '
            'Diagrams show the remaining steps: PRs not yet in any measured build, with the prerequisites and release and bump steps they still wait on; '
            'dashed steps are pending, and a client with nothing left has none.\n\n')
    for f in sorted({pr['client'] for pr in fixes['prs'] if pr['client']}, key=lambda f: clients[f]['name']) + [None]:
        section = sorted((pr for pr in fixes['prs'] if pr['client'] == f and pr['state'] != 'closed'), key=lambda pr: pr['order'])
        if not section:
            continue
        text += f'## {clients[f]["name"]}\n\n' if f else '## Specifications, tests and other repositories\n\nNo measured build consumes these repositories.\n\n'
        text += fixes_graph(section, prs | {pr['url']: pr for pr in section}, names)
        text += table(['PR', 'Change', 'Decisions', 'Merged', 'Released', 'In client', 'In measured build', 'Verified'], [
            [f'[{pr["label"]}]({pr["url"]})' + (' (draft)' if pr['draft'] else '') + (' (former dependency)' if pr.get('retired') else ''), fix_change(pr, prs),
             ', '.join(f'[{t}]({relative(root/"reports/decisions"/(t + ".md"), parent)})' + (' (partial)' if t in pr.get('partial', []) else '')
                       for t in pr['decisions']) or '—', *stage_cells(pr, names)] for pr in section])
    closed = sorted((pr for pr in fixes['prs'] if pr['state'] == 'closed'), key=lambda pr: pr['order'])
    if closed:
        text += '## Closed\n\n' + ''.join(f'- [{pr["label"]}]({pr["url"]}): {fix_change(pr, prs)}\n' for pr in closed)
    return text


def coverage_summary(checks):
    """Explain gaps and open policy by case, without counting every assertion twice."""
    groups = defaultdict(set)
    for c in checks:
        status = c['status']
        if status not in ['blocked', 'unassessed', 'observation']:
            continue
        detail = c.get('detail', '') if status != 'observation' else ''
        detail = detail.removeprefix('Cannot inspect this property: ').rstrip('.')
        if detail == 'malformed_json':
            detail = 'malformed JSON response'
        if status == 'observation':
            status = 'extension' if c.get('extension') else 'policy-open'
        groups[status, detail].add((c.get('corpus'), c.get('case')))
    return ' '.join(
        f'{len(cases)} {status} '
        f'{"case" if len(cases) == 1 else "cases"}' + (f': {detail}.' if detail else '.')
        for (status, detail), cases in sorted(groups.items()))


def utc_date(timestamp):
    if not timestamp:
        return 'Not recorded'
    return datetime.fromisoformat(timestamp.replace('Z', '+00:00')).astimezone(timezone.utc).date().isoformat()


def lagging_note(lagging, editorial):
    """Name development builds that predate their client's release build."""
    when = lambda value: timestamp(value).astimezone(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    return ''.join(f'The {editorial["clients"][family(name)]["name"]} development build (built {when(lag["created"])}) predates '
                   f'its {lag["release"]} release build ({when(lag["release_created"])}), so it tests an earlier revision than that release.\n\n'
                   for name, lag in lagging.items())


def build_rows(selected, runs, revisions, parent):
    """Pair exact tested versions with source commits, never infer from a channel label."""
    groups = {}
    for client in selected:
        for run in runs:
            if client not in run['manifest']['clients']:
                continue
            version = run['versions'].get(client, 'unknown')
            dates = groups.setdefault((client, version), {})
            tested = utc_date(run['manifest'].get('started_at'))
            dates.setdefault(tested, run['path'])
    rows = []
    for (client, version), dates in groups.items():
        ref = source_revision(client, version, revisions)
        commit = f'[`{ref["commit"][:8]}`]({ref["repository"]}/commit/{ref["commit"]})' if ref else 'Not recorded'
        committed = utc_date(ref['committed_at']) if ref else 'Not recorded'
        tested = '<br>'.join(f'[{date}]({relative(path, parent)})' for date,path in sorted(dates.items()))
        rows.append([f'`{version_label(version)}`', commit, committed, tested])
    return rows


def source_url(source):
    return f'{source["repository"]}/blob/{source["commit"]}/{source["path"]}#L{source["line"]}'


def source_links(sources, client, topic):
    links = []
    for group in SOURCE_GROUPS[topic]:
        ref = sources.get(family(client), {}).get(group)
        if ref:
            links.append(f'[{ref["label"]}]({source_url(ref)})')
    return ' · '.join(links)


def case_link(output, parent, check, label='Example'):
    path = output/'cases'/check['corpus']/(check['case'] + '.md')
    return f'[{label}]({relative(path, parent)})'


def examples(output, parent, checks, limit=2):
    selected = {}
    # Extension evidence ranks after the baseline checks it sits beside.
    priority = {'change_needed':0, 'unsupported':0, 'blocked':1, 'unassessed':1, 'observation':2, 'matches':3, 'extension':4}
    rank = lambda c: priority.get('extension' if c['status'] == 'observation' and c.get('extension') else c['status'], 5)
    for c in sorted(checks, key=lambda x: (rank(x), x['corpus'], x['case'])):
        selected.setdefault((c['corpus'], c['case']), c)
    return ' · '.join(case_link(output, parent, c, c['case'].replace('-', ' ').capitalize()) for c in list(selected.values())[:limit])


def outcome(entry):
    """Describe the RPC outcome without treating intentional errors as test failures."""
    r = entry['record']; obs = entry['observation']
    if not r['eligible']:
        return 'Setup incomplete; not assessed'
    response = obs.get('response') or {}
    status = r['status']
    if status in ('rpc_error', 'unsupported'):
        error = response.get('error') or {}
        label = 'Method unavailable' if status == 'unsupported' else 'RPC error'
        return f'{label} `{error.get("code", "?")}`'
    if status != 'result':
        return {'malformed_json': 'Incomplete or malformed JSON', 'invalid_envelope': 'Invalid JSON-RPC envelope', 'not_observed': 'No response captured'}.get(status, status.replace('_', ' '))
    value = response.get('result')
    if value is None:
        return '`null`'
    if isinstance(value, list):
        return f'{len(value)} records' if value else '`[]`'
    if isinstance(value, dict):
        if value.get('jsonrpc') == '2.0' and 'error' in value:
            return 'Error envelope nested inside result'
        if 'traceAddress' in value:
            return f'One frame, path `{json.dumps(value["traceAddress"])}`'
        if 'output' in value:
            output = value['output']
            suffix = f'{len(value["trace"])} call frames; ' if isinstance(value.get('trace'), list) else ''
            return suffix + ('output `null`' if output is None else 'output `0x`' if output == '0x' else 'nonempty output')
        return 'Object returned'
    return f'`{str(value)[:80]}`'


def note(editorial, client, topic, checks):
    topic_notes = editorial['topics'].get(topic, {})
    entry = topic_notes.get(family(client))
    if entry:
        requirements = list(dict.fromkeys(c['requirement'] for c in checks if c['status'] in BAD))
        suffix = ' Checked requirements: ' + ' '.join(requirements) if requirements and topic_notes.get('append_checked_requirements', True) else ''
        return entry['observed'], entry['change'] + suffix
    failed = list(dict.fromkeys(c['requirement'] for c in checks if c['status'] in BAD))
    return 'The linked case differs from the proposed behavior.', ' '.join(failed)


def prune_case_pages(output, cases):
    """Keep generated case pages aligned with the active report inventory."""
    expected = {output/'cases'/corpus/(name+'.md') for corpus,name in cases}
    for path in (output/'cases').rglob('*.md'):
        if path not in expected:
            path.unlink()


def laws_page(laws, notes, name):
    """Violations of each consistency law by build, with the editorial cause where one is known."""
    groups = defaultdict(list)
    for v in laws['violations']:
        groups[(v['law'], v['client'])].append(v)
    stale = sorted(f'{law}/{client}' for law, by_client in notes.items() for client in by_client if (law, client) not in groups)
    if stale:
        raise ValueError('law notes without a violation in the current matrix: ' + ', '.join(stale))
    text = '# Consistency laws\n\n[Back to the maintainer overview](README.md) · [Spec decision tables](spec-tables.md)\n\n'
    text += ('Every trace method projects one execution, so some pairs of responses must agree whatever the draft decides. '
             'A law pairs two captured requests that denote the same execution or the same records and compares what one build returned for both: '
             'a request selected with different trace types, a transaction through trace_transaction and trace_block, a stored trace and its replay, '
             'a bundle item and the same call, a filter and the blocks it covers. '
             'A law needs no expected value and no other client, and never asks which frames exist, how a record is encoded or which errors a request earns. '
             'Selector and transaction-identity checks in L05 and L08 additionally require the pinned trace profile. '
             'An error on either side leaves the pair unevaluated.\n\n'
             'Violations are reported here and are not decision verdicts: most repeat a difference a decision already measures, '
             'so they do not change the progress counts. A cause names the decision that already measures the difference; '
             '“Found by this law” marks one no decision assertion checks. Laws run on the eligible responses of every run in the current matrix; '
             '[laws.json](laws.json) keeps every violation.\n\n')
    clients = sorted({c for by_client in laws['counts'].values() for c in by_client})
    text += '## Laws\n\n'
    text += table(['Law', 'Statement', 'Pairs checked', 'Builds with violations'], [
        [f'**{law["id"]}** {law["title"]}', law['statement'],
         sum(t['held'] + t['violated'] for t in laws['counts'].get(law['id'], {}).values()),
         ', '.join(name(c) for c in clients if laws['counts'].get(law['id'], {}).get(c, {}).get('violated')) or '—']
        for law in laws['laws']])
    text += '## Violations\n\n'
    if not groups:
        text += 'Every evaluated pair agrees.\n'
    titles = {law['id']: law['title'] for law in laws['laws']}
    for law in sorted({law for law, _ in groups}):
        text += f'### {law} {titles[law]}\n\n'
        rows = []
        for (code, client), found in sorted(groups.items()):
            if code == law:
                shown = {}
                for v in found:
                    shown.setdefault(v['detail'].split(':')[0], v)
                sample = ' · '.join(
                    ' vs '.join(f'[{c}](cases/{v["corpus"]}/{c}.md)' for c in v['cases'][:2]) + (f' ({len(v["cases"]) - 2} more)' if len(v['cases']) > 2 else '')
                    + f': `{v["detail"][:160]}`' for v in list(shown.values())[:2])
                rows.append([name(client), len(found), notes.get(law, {}).get(client, 'Not yet triaged.'), sample])
        text += table(['Build', 'Violations', 'Cause', 'Examples'], rows)
    return text


def fixtures_page(summary, folder, editorial, revisions, output):
    """The draft's fixtures replayed by upstream Hive: per build totals, then every fixture a build fails."""
    name = lambda c: f'{editorial["clients"][family(c)]["name"]} {CHANNELS[c.rsplit("_", 1)[1]]}'
    builds = sorted(summary['builds'], key=lambda c: (family(c), not c.endswith('_release')))
    spec, total = summary['spec'], len(summary['fixtures'])
    text = '# Upstream fixtures\n\n[All reports](README.md) · [Decision matrix](../decisions/README.md)\n\n'
    text += (f'The draft\'s own `trace_*` fixtures ([execution-apis {spec["commit"][:8]}]({spec["repository"]}/tree/{spec["commit"]}/tests)) replayed by unmodified '
             f'[Hive {summary["hive"][:8]}](https://github.com/ethereum/hive/tree/{summary["hive"]}) against the Hive-hosted builds of the current matrix '
             f'([result]({relative(folder/summary["result"], output)}), [summary]({relative(folder/"summary.json", output)})). '
             'Hive compares each response with the fixture exactly, error messages aside, so a build passes only when it returns the pinned form, '
             'and a fixture a build never ran counts as failed. This is the suite upstream CI runs once the draft merges. '
             'Nimbus is absent because Hive\'s Nimbus adapter does not enable the `trace` namespace at this revision. '
             'The [decision matrix](../decisions/README.md) measures the same builds against this repository\'s cases and models, which cover more behaviour than the fixtures do.\n\n')
    text += table(['Build', 'Version', 'Passed'], [[name(c), build_label(c, summary['builds'][c]['version'], revisions),
                                                    f'{summary["builds"][c]["passed"]}/{total}'] for c in builds])
    text += '## Fixtures\n\n' + table(['Fixture'] + [name(c) for c in builds], [
        [f'[{fixture}]({spec["repository"]}/blob/{spec["commit"]}/tests/{fixture}.io)']
        + ['❌' if fixture in summary['builds'][c]['failed'] else '✅' for c in builds] for fixture in summary['fixtures']])
    return text


def finish_lines(statuses, converged, fixes, replay):
    """The project's three finish lines and where each stands; `replay` is the selected fixture replay summary, if any."""
    total = len(statuses)
    harmonized = [status for status in statuses.values() if 'Harmonized' in status]
    drafts = ' and '.join(f'[{pr["label"]}]({pr["url"]}) is {pr["state"]}' for pr in fixes['prs'] if pr['url'].startswith(SPEC + '/'))
    shipped = ''
    if replay:
        passing, releases = standing(replay, 'release')
        shipped = f' {passing} of {releases} replayed stable releases pass all {len(replay["fixtures"])} [upstream fixtures](fixtures.md).'
    return ('## Finish lines\n\nThe project has three finish lines, measured separately. The progress count above is none of them: it counts '
            'each client’s decisions one by one, on the cases that were captured.\n\n' + table(['Finish line', 'Reached when', 'Now'], [
                ['**Standardized**', 'The specification is accepted, with a reviewed contract and upstream fixtures anyone can regenerate.',
                 f'{len(converged)} of {total} decisions have a converged policy' + (f'; {drafts}.' if drafts else '.')],
                ['**Implemented**', 'Every mandatory rule has an executable check, and the development builds of Besu, Erigon, Nethermind and Reth pass it.',
                 f'{len(harmonized)} of {total} decisions are [harmonized](../decisions/README.md#status-key) on the development builds. '
                 'The [coverage backlog](../docs/coverage-backlog.md) identifies remaining gaps and excluded runs.'],
                ['**Shipped**', 'Stable releases pass the contract and the upstream Hive suite, with their remaining limits documented.',
                 f'{sum(status.endswith("stable") for status in harmonized)} of {total} decisions are harmonized on the stable releases.' + shipped]]))


def tables_page(tables, lock):
    """Gaps, conflicts and overlaps of the draft's clauses, enumerated over each table's cells."""
    text = '# Spec decision tables\n\n[Back to the maintainer overview](README.md) · [Consistency laws](laws.md)\n\n'
    text += (f'Each table encodes the clauses of the [pinned draft]({lock["repository"]}/tree/{lock["commit"]}) that decide one question, '
             'quoted verbatim, and enumerates every combination of the inputs they govern. '
             'A **conflict** is a cell whose clauses require different outcomes; a **gap** is a cell no clause decides. '
             'An **overlap** is a cell decided by several clauses that agree, where a sentence is implied by others. '
             'The encoding is a reading of the text, reviewed like any other assertion; its notes state the readings that shape the dimensions. '
             'Report generation fails when a quote no longer occurs in the pinned draft. [spec-tables.json](spec-tables.json) lists every clause and finding.\n\n')
    text += table(['Table', 'Topics', 'Cells', 'Conflicts', 'Gaps', 'Overlaps'], [
        [f'[{t["title"]}](#{t["title"].lower().replace(" ", "-")})', ', '.join(f'[{x}](decisions/{x}.md)' for x in t['topics']), t['cells'],
         *[sum(f['cells'] for f in t['findings'] if f['kind'] == kind) for kind in ('conflict', 'gap', 'overlap')]] for t in tables])
    for t in tables:
        text += f'## {t["title"]}\n\n{t["question"]}\n\n'
        text += '**Dimensions:** ' + '; '.join(f'{k}: {", ".join(v)}' for k, v in t['dimensions'].items()) + '.\n\n'
        if t['notes']:
            text += '**Readings:**\n\n' + ''.join(f'- “{n["quote"]}” {n["reading"]}\n' for n in t['notes']) + '\n'
        quotes = {c['id']: c['quote'] for c in t['clauses']}
        rows = []
        for f in t['findings']:
            where = ('<br>'.join(' · '.join(map(str, m.values())) for m in f['members']) if f['members']
                     else '; '.join(f'{k}: {v}' for k, v in f['span'].items() if v != '*')) or 'every cell'
            if f['kind'] == 'conflict':
                detail = ' vs '.join(f'{value} by {", ".join(ids)}' for value, ids in f['detail'])
            elif f['kind'] == 'overlap':
                detail = 'agreeing: ' + ', '.join(f['detail'])
            else:
                detail = 'no clause decides it'
            rows.append([f['kind'].capitalize(), f['attribute'], where, f['cells'], detail])
        text += table(['Finding', 'Outcome', 'Cells where', 'Cells', 'Clauses'], rows) if rows else 'Every cell is decided by exactly one clause.\n\n'
        text += '<details><summary>Clauses</summary>\n\n' + table(['Clause', 'Quote'], [[k, f'“{q}”'] for k, q in quotes.items()]) + '</details>\n\n'
    return text


def changes_page(previous, records, by_client, decisions, editorial, revisions, matrix, output):
    """Captured verdict flips per decision and build between the previous and current matrices."""
    builds = {'previous': defaultdict(set), 'current': defaultdict(set)}
    for side, rows in [('previous', previous['records']), ('current', records)]:
        for r in rows:
            builds[side][r['client']].add(r['version'])
    clients = sorted(set(builds['previous']) | set(builds['current']), key=lambda c: (family(c), not c.endswith('_release')))
    name = lambda c: f'{editorial["clients"][family(c)]["name"]} {CHANNELS[c.rsplit("_", 1)[1]]}'
    labels = {side: {c: '<br>'.join(build_label(c, v, revisions) for v in sorted(versions)) for c, versions in b.items()} for side, b in builds.items()}
    checked = {side: json.loads((m/'preflight.json').read_text())['checked_at'] for side, m in [('previous', previous['matrix']), ('current', matrix)]}
    text = '# Changes since the previous matrix\n\n[All reports](README.md) · [Test status key](technical.md#test-status-key)\n\n'
    text += (f'Captured check verdicts per decision and build: the current matrix (builds checked at **{checked["current"]}**, [preflight]({relative(matrix/"preflight.json", output)})) '
             f'against the previous one as last published, with the focused captures reported beside it (checked at **{checked["previous"]}**, [preflight]({relative(previous["matrix"]/"preflight.json", output)})). '
             'The same code, ledger, corpus expectations and pinned draft assess both, so a change comes from the captured builds and evidence, not from a reassessment. '
             'Each change names its cause: **client build** when the verdict differs on the cases both matrices captured, **test coverage** when it differs only through cases one of them '
             'did not capture, and **same build** when an unchanged build answered a shared case differently. '
             'Builds are paired by client and update channel. Submitted-fix markers (🛠️) are not compared; see [client fixes](../docs/client-fixes.md).\n\n')
    status = lambda c: ('New' if c not in labels['previous'] else 'Removed' if c not in labels['current']
                        else 'Updated' if labels['previous'][c] != labels['current'][c] else 'Unchanged')
    text += '## Builds\n\n' + table(['Client', 'Previous', 'Current', 'Change'], [
        [name(c), labels['previous'].get(c, '—'), labels['current'].get(c, '—'), status(c)] for c in clients])
    flips, causes = defaultdict(list), Counter()
    captured = {side: defaultdict(set) for side in builds}
    for side, rows in [('previous', previous['records']), ('current', records)]:
        for r in rows:
            captured[side][r['client']].add((r.get('corpus'), r.get('case')))
    for c in clients:
        if c in labels['previous'] and c in labels['current']:
            shared = captured['previous'][c] & captured['current'][c]
            for topic, d in decisions.items():
                sides = [checks.get(c, {}).get(topic, []) for checks in (previous['by_client'], by_client)]
                before, after = map(display_verdict, sides)
                if before != after:
                    common = [display_verdict([q for q in checks if (q.get('corpus'), q.get('case')) in shared]) for checks in sides]
                    cause = 'Test coverage' if common[0] == common[1] else 'Same build' if status(c) == 'Unchanged' else 'Client build'
                    causes[cause] += 1
                    flips[family(c)].append([f'[{topic} · {d["title"]}](decisions/{topic}.md)', name(c), before, after, cause])
    text += '## Verdict changes\n\n'
    if not flips:
        return text + 'No captured verdict changed.\n'
    count = sum(map(len, flips.values()))
    text += (f'{count} {"verdict" if count == 1 else "verdicts"} changed for {len(flips)} {"client" if len(flips) == 1 else "clients"}: '
             + ', '.join(f'{n} by {cause.lower()}' for cause, n in sorted(causes.items())) + '.\n\n')
    for f in sorted(flips):
        text += f'### [{editorial["clients"][f]["name"]}](clients/{f}.md)\n\n' + table(['Decision', 'Build', 'Previous', 'Current', 'Cause'], flips[f])
    return text


def render(root, output, records, by_client, case_pages, run_rows, decisions, lock, previous=None, laws=None, tables=None):
    prune_case_pages(output, case_pages)
    editorial = json.loads((root/'decisions/impact.json').read_text())
    positions = check_positions(json.loads((root/'decisions/status.json').read_text()), decisions)
    statuses = {topic: decision_status(d, records, positions.get(topic, {})) for topic, d in decisions.items()}
    sources = json.loads((root/'decisions/sources.json').read_text())
    revisions = json.loads((root/'locks/source-revisions.json').read_text())
    clients = sorted({r['client'] for r in records})
    fixes = check_fixes(json.loads((root/'decisions/fixes.json').read_text()), decisions, editorial['clients'])
    stances = {topic: client_positions(positions.get(topic, {}).get('positions', {}), merged_fixes(fixes, topic)) for topic in decisions}
    fix_progress(fixes, measured_builds({(r['client'], r['version']) for r in records}, revisions), by_client)

    def build_verdict(client, topic):
        return display_verdict(by_client.get(client, {}).get(topic, []), pending_fixes(fixes, client, topic))
    run_manifests = {row['name']: output/row['manifest'] for row in run_rows}
    build_runs = [{'manifest': json.loads(run_manifests[row['name']].read_text()),
                   'versions': row['versions'], 'path': run_manifests[row['name']]} for row in run_rows]
    captured = defaultdict(set)
    for r in records:
        captured[r['client']].add(r['version'])

    def label(client, version=None):
        versions = [version] if version is not None else sorted(captured[client])
        return '<br>'.join(build_label(client, v, revisions) for v in versions)

    freshness = ''
    selection = json.loads((root/'reports.lock.json').read_text())
    if selection.get('matrix') and {p.parent.resolve() for p in run_manifests.values()} == {(root/name).resolve() for name in selection['runs']}:
        matrix = root/selection['matrix']
        preflight = json.loads((matrix/'preflight.json').read_text())
        freshness = f'Published builds checked at **{preflight["checked_at"]}**. [Freshness preflight]({relative(matrix/"preflight.json", output)}) · [Build lock]({relative(matrix/"clients.lock.json", output)}). All corpora use this snapshot; later upstream changes require a new capture.\n\n'
        freshness += lagging_note(lagging_development(json.loads((matrix/'clients.lock.json').read_text())['clients']), editorial)
    availability = defaultdict(lambda: defaultdict(set))
    for entries in case_pages.values():
        for e in entries:
            r = e['record']
            if r['eligible']:
                availability[e['request']['method']][r['client']].add(r['status'])

    def method_status(method, client):
        statuses = availability[method][client]
        if 'unsupported' in statuses:
            return '⛔ Unavailable' if statuses == {'unsupported'} else '🟡 Mixed responses'
        if 'result' in statuses:
            return '📬 Returns results'
        return '↩️ Errors only' if statuses else '⚪ Not observed'

    families = sorted({family(c) for c in clients})
    names = {c: editorial['clients'][family(c)]['name'] for c in clients}

    # Progress uses each client's development build. Stable scores are independent.
    converged = {t for t in decisions if positions.get(t, {}).get('policy') == 'converged'}
    progress_build = lambda f: REFERENCE_BUILDS.get(f, f + '_development')
    agreed = lambda checks: {t for t in decisions if verdict(checks.get(t, [])) == 'Checked cases agree'}
    progress = {}
    for f in families:
        c = progress_build(f)
        if c not in by_client:
            continue
        stable = release_build(f)
        buckets = {t: bucket(build_verdict(c, t).split(' ', 1)[0], t in converged) for t in decisions}
        progress[f] = dict(
            build=c, buckets=buckets, counts=Counter(buckets.values()),
            partial=[t for t in decisions if buckets[t] in ('converged', 'review') and pending_fixes(fixes, c, t)],
            gained=len(agreed(by_client[c])) - len(agreed(previous['by_client'][c])) if previous and c in previous['by_client'] else None,
            dev_only=len(agreed(by_client[c]) - agreed(by_client[stable])) if stable in by_client else None,
            prs=pr_counts(fixes, f))
    native = [f for f in NATIVE_CLIENTS if f in progress]
    shown = native + [f for f in REPORTED_CLIENTS if f in progress]
    sums = sum((progress[f]['counts'] for f in shown), Counter())
    partial = sum(len(progress[f]['partial']) for f in shown)
    remaining = sums['converged'] + sums['review']
    signed = lambda n: f' ({n:+d} since the previous capture)' if n else ''
    gained = sum(progress[f]['gained'] or 0 for f in shown)
    headline = (f'Across the {", ".join(editorial["clients"][f]["name"] for f in shown[:-1])} and {editorial["clients"][shown[-1]]["name"]} '
                f'development builds, **{sums["agree"]} of {len(shown) * len(decisions)}** client decisions agree with the draft'
                f'{signed(gained) if previous else ""}. Submitted fixes cover {sums["fix"]} more. '
                f'Of the **{remaining} differences without a complete fix**, {partial} have partial fixes and '
                f'{remaining - partial} have no pending fix tracked. '
                f'{sum(progress[f]["dev_only"] or 0 for f in shown)} agreements are in development builds but not yet in a stable release.') if native else ''

    def scores(client):
        """A build's agreements, and the decisions it gained and lost since the previous capture."""
        now = agreed(by_client[client])
        differs = sum(verdict(by_client[client].get(t, [])) in ('Differs', 'Method unavailable') for t in decisions)
        score = dict(build=[build_label(client, v, revisions) for v in sorted(captured[client])], agree=len(now), differs=differs)
        if previous and client in previous['by_client']:
            before = agreed(previous['by_client'][client])
            score.update(gained=len(now - before), lost=len(before - now))
        return score

    def progress_line(f):
        p = progress[f]; counts = p['counts']
        pending = counts['converged'] + counts['review']
        parts = [f'✅ {counts["agree"]} agree{signed(p["gained"]) if p["gained"] is not None else ""}']
        parts += [f'🛠️ {counts["fix"]} fix submitted'] * bool(counts['fix'])
        parts += [f'⚠️ {pending} without a complete fix ({len(p["partial"])} with partial fixes)'] * bool(pending)
        parts += [f'❔ {counts["policy"]} policy open'] * bool(counts['policy'])
        parts += [f'⚪ {counts["unmeasured"]} not fully measured'] * bool(counts['unmeasured'])
        text = f'**Progress on {label(p["build"])}** (of {len(decisions)} decisions): ' + ' · '.join(parts) + '.'
        if p['dev_only']:
            text += f' {p["dev_only"]} of these agreements are not yet in {label(release_build(f))}.'
        merged, opened = p['prs']
        if merged or opened:
            text += f' Upstream fix PRs: {merged} merged, {opened} open ([client fixes](../../docs/client-fixes.md)).'
        return text + '\n\n'
    by_family = {f: sorted((c for c in clients if family(c) == f), key=lambda c: not c.endswith('_release')) for f in families}

    # Case pages are the drill-down, keeping the overview free of wire dumps.
    for (corpus, name), entries in sorted(case_pages.items()):
        path = output/'cases'/corpus/(name + '.md')
        method = entries[0]['request']['method']
        text = f'# {name.replace("-", " ").capitalize()}\n\n`{method}` · {corpus} · [All reports]({relative(output/"README.md", path.parent)})\n\n'
        requirements = list(dict.fromkeys(c['requirement'] for e in entries for c in e['record']['checks']))
        if requirements:
            text += '**What this checks:** ' + ' '.join(requirements) + '\n\n'
        rows = []
        for e in sorted(entries, key=lambda e: (family(e['record']['client']), not e['record']['client'].endswith('_release'), e['record']['run'])):
            r = e['record']; client = r['client']
            assessment = display_verdict(r['checks'] if r['eligible'] else [])
            if r.get('schema', {}).get('status') == 'invalid':
                assessment += '; ⚠️ result shape differs'
            rows.append([f'[{names[client]} · {label(client, r["version"])}]({relative(output/"clients"/(client+".md"), path.parent)})', outcome(e), assessment, f'[Response]({relative(e["raw"], path.parent)}) · [Build/run]({relative(run_manifests[r["run"]], path.parent)})'])
        text += table(['Build', 'Returned', 'Compared with draft', 'Evidence'], rows)
        text += '<details><summary>Request and assertion details</summary>\n\n```json\n' + json.dumps(entries[0]['request'], indent=2) + '\n```\n\n'
        for e in entries:
            r = e['record']; failures = [c for c in r['checks'] if c['status'] in BAD or c['status'] in {'observation','unassessed','blocked','control','not_applicable'}]
            errors = r.get('schema', {}).get('errors', [])
            if not failures and not errors:
                continue
            text += f'**{names[r["client"]]} · {label(r["client"], r["version"])}** (`{r["version"]}`)\n\n'
            for c in failures:
                text += f'- [{c["topic"]}]({relative(output/"decisions"/(c["topic"]+".md"), path.parent)}): {c["requirement"]} {c.get("detail", "")}\n'
            for err in errors:
                text += f'- Result shape at `{err["path"] or "/"}`: {cell(err["message"])}\n'
            text += '\n'
        text += '</details>\n'
        save(path, text)

    # Each family has one review page, with stable per-build entry points as well.
    def client_page(f, selected, path):
        profile = editorial['clients'][f]
        text = f'# {profile["name"]}: changes to review\n\n{profile["summary"]}\n\n[All clients](../README.md) · [Client fixes](../../docs/client-fixes.md) · [Source guide](../sources.md)\n\n'
        if f in progress and path.name == f + '.md':
            text += progress_line(f)
            prs = [pr for pr in sorted(fixes['prs'], key=lambda pr: pr['order']) if pr['client'] == f and pr['state'] != 'closed' and not pr.get('retired')]
            save(path.with_name(f + '-work.svg'), work_svg(profile['name'], [
                (t, d['title'], progress[f]['buckets'][t],
                 [(pr['label'].removeprefix(profile['name'] + ' '), 'open' if pr['state'] == 'open' else 'built' if progress[f]['build'] in pr['builds'] else 'merged',
                   t in pr.get('partial', [])) for pr in prs if t in pr['decisions']],
                 coverage_summary(by_client[progress[f]['build']].get(t, [])) if progress[f]['buckets'][t] == 'unmeasured' else '')
                for t, d in decisions.items()]))
            text += (f'![{profile["name"]} decisions by outcome, with fix PRs]({f}-work.svg)\n\n'
                     'Each decision on the development build, grouped as in the [progress chart](../README.md#progress), with the client’s fix PRs '
                     '([client fixes](../../docs/client-fixes.md)), styled by stage as its legend shows: in the measured development build, merged but not in that build yet, or open, with a dashed edge when a PR covers only part of the decision.\n\n')
        text += table(['Tested version', 'Commit', 'Commit date (UTC)', 'Tested (UTC)'], build_rows(selected, build_runs, revisions, path.parent))
        versions = {r['version'] for r in records if r['client'] in selected}
        for build_note in profile.get('build_notes', []):
            if versions and versions <= set(build_note['versions']):
                text += build_note['text'] + '\n\n'
        text += 'Code links use the tested development sources (master for Geth and Nimbus). These are proposed changes for the tested builds. “Checked cases agree” refers to the linked examples, not every behavior of a method. [Test status key](../technical.md#test-status-key).\n\n'
        rows = []
        placed = placements(selected, by_client, decisions)
        observations, partial, matched, untested = (placed[s] for s in ('observations', 'gaps', 'agree', 'unchecked'))
        # A decision placed for only some of the family's builds names them.
        builds = lambda found: '' if found == selected else ' (' + ', '.join(label(c) for c in found) + ')'
        for topic, (affected, *_) in placed['differs'].items():
            checks = [q for c in selected for q in by_client[c].get(topic, [])]
            observed, change = note(editorial, affected, topic, checks)
            subject = f'[{decisions[topic]["title"]}](../decisions/{topic}.md)<br>{observed}'
            statuses = []
            for c in selected:
                cchecks = by_client[c].get(topic, [])
                value = build_verdict(c, topic)
                if coverage_summary(cchecks):
                    value += '<br>' + coverage_summary(cchecks)
                if cchecks:
                    value += '<br>' + examples(output, path.parent, cchecks, 1)
                statuses.append(value)
            links = source_links(sources, affected, topic)
            rows.append([subject, *statuses, change + ('<br>' + links if links else '')])
        text += '## Changes to discuss\n\n'
        text += table(['Behavior', *[label(c) for c in selected], 'Proposed change'], rows) if rows else 'No differences were found by the selected semantic assertions.\n\n'
        if observations:
            text += '## Open policy observations\n\nThese results record behavior whose policy is unresolved. Passing a checked part of a topic does not settle the remaining choices.\n\n'
            observation_rows = []
            for topic in observations:
                for c in selected:
                    checks = by_client[c].get(topic, [])
                    if checks:
                        detail = ' '.join(dict.fromkeys(q['detail'] for q in checks if q['status'] == 'observation'))
                        observed = [q for q in checks if q['status'] == 'observation']
                        observation_rows.append([label(c), f'[{decisions[topic]["title"]}](../decisions/{topic}.md)', coverage_summary(checks) + ' ' + detail, examples(output, path.parent, observed)])
            text += table(['Build', 'Decision', 'Observed', 'Example'], observation_rows)
        other_schema = [r for r in records if r['client'] in selected and r.get('schema', {}).get('status') == 'invalid']
        if other_schema:
            text += 'Result-shape differences are recorded on the [case pages](../technical.md#result-shape-checks); schema validity is separate from semantic coverage.\n\n'
        if partial:
            text += '## Assessment gaps\n\n'
            gap_rows = []
            for t, found in partial.items():
                for c in found:
                    checks = by_client[c].get(t, [])
                    gaps = [q for q in checks if q['status'] in ['blocked','unassessed']]
                    fix = build_verdict(c, t)
                    gap_rows.append([f'[{decisions[t]["title"]}](../decisions/{t}.md)', label(c),
                                     coverage_summary(checks) + (f'<br>{fix}' if fix != display_verdict(checks) else ''),
                                     examples(output, path.parent, gaps)])
            text += table(['Decision', 'Build', 'Reason', 'Example'], gap_rows)
        if matched:
            text += '<details><summary>✅ Behaviors with no difference in the checked cases</summary>\n\n'
            text += table(['Behavior', 'Examples'], [[f'[{decisions[t]["title"]}](../decisions/{t}.md)' + builds(found), examples(output, path.parent, [q for c in found for q in by_client[c].get(t, [])])]
                                                   for t, found in matched.items()])
            text += '</details>\n\n'
        if untested:
            text += '**⚪ Still needs review:** ' + ', '.join(f'[{decisions[t]["title"]}](../decisions/{t}.md)' + builds(found) for t, found in untested.items()) + '.\n\n'
        text += '[Method availability](../decisions/H01.md) · [All decisions](../../decisions/README.md)\n\n'
        text += 'For setup gaps, exact run inventories and reproduction, see the [technical appendix](../technical.md).\n'
        save(path, text)

    for stale in set((output/'clients').glob('*-work.svg')) - {output/'clients'/(f + '-work.svg') for f in progress}:
        stale.unlink()
    for f, selected in by_family.items():
        client_page(f, selected, output/'clients'/(f + '.md'))
        for c in selected:
            client_page(f, [c], output/'clients'/(c + '.md'))

    for topic, d in decisions.items():
        path = output/'decisions'/(topic + '.md')
        text = f'# {d["title"]}\n\n**Question:** {d["question"]}\n\n{topic} · {d["kind"]} · [All decisions](../../decisions/README.md)\n\n'
        position = positions.get(topic, {})
        text += f'**Status: {statuses[topic]}** · [Status definitions](../../decisions/README.md#status-key)\n\n'
        text += position.get('note', 'No policy conclusion has been recorded. Implementation observations below do not establish client-team agreement.') + '\n\n'
        text += blocker_summary(d, records, {f: editorial['clients'][f]['name'] for f in NATIVE_CLIENTS})
        if position.get('sources'):
            text += 'Policy evidence: ' + ' · '.join(position_source(source) for source in position['sources']) + '.\n\n'
        key = '[Client positions](../../decisions/README.md#client-positions)'
        text += f'{key}: none recorded.\n\n' if not stances[topic] else f'{key}:\n\n' + table(['Client', 'Position', 'Note', 'Sources'], [
            [editorial['clients'][c]['name'], POSITIONS[s['position']], s['note'], ' · '.join(position_source(source) for source in s['sources'])]
            if (s := stances[topic].get(c)) else [editorial['clients'][c]['name'], NO_POSITION, '', ''] for c in NATIVE_CLIENTS])
        sections = {'H12': 'signed-transactions-trace_rawtransaction', 'H13': 'signed-transactions-trace_rawtransaction', 'H29': 'precompile-frames'}
        if topic in sections:
            text += f'[Rule in the pinned draft]({lock["repository"]}/blob/{lock["commit"]}/docs-api/docs/trace-notes.md#{sections[topic]})\n\n'
        text += f'## Recommendation\n\n{d["recommendation"]}\n\n{d["rationale"]}\n\n'
        if d.get('background'):
            text += '## Background\n\n' + '\n\n'.join(d['background']) + '\n\n'
        if d.get('references'):
            text += 'Supporting controls (not standalone assertions): ' + ' · '.join(
                f'[{ref}](../cases/{ref}.md)' for ref in d['references']) + '.\n\n'
        text += f'## {d.get("comparison_heading", "What changes for clients")}\n\n'
        text += '[Test status key](../technical.md#test-status-key) · Build labels show the captured version and source commit.\n\n'
        rows = []
        for f, selected in by_family.items():
            checks = [q for c in selected for q in by_client[c].get(topic, [])]
            affected = next((c for c in selected if any(q['status'] in BAD for q in by_client[c].get(topic, []))), None)
            if affected:
                observed, change = note(editorial, affected, topic, checks)
                behavior = observed + '<br>**Proposed:** ' + change
            elif any(q['status'] in ['unassessed','blocked'] for q in checks):
                behavior = 'Some cases remain blocked or unassessed; see the per-build reasons. Matching checks do not establish agreement for this topic.'
            elif any(q['status'] == 'observation' for q in checks):
                details = []
                for c in selected:
                    observed = list(dict.fromkeys(q['detail'] for q in by_client[c].get(topic, [])
                                                  if q['status'] == 'observation' and q['detail']))
                    if observed:
                        details.append(f'{label(c)}: ' + ' '.join(observed))
                extension = all(q.get('extension') for q in checks if q['status'] == 'observation')
                behavior = ('Evaluated requirements agree in the checked cases. ' if any(q['status']=='matches' for q in checks) else '') + '<br>'.join(details) + (
                    ' The extension observations are outside baseline conformance.' if extension else
                    ' Policy remains open; these observations alone do not require a baseline change.')
            else:
                behavior = 'No change identified in the checked cases.' if checks else 'No automated assertion yet; review the recommendation.'
            build_cells = '<br>'.join(f'{label(c)}: {build_verdict(c, topic)}' +
                (f'<br>{coverage_summary(by_client[c].get(topic, []))}' if coverage_summary(by_client[c].get(topic, [])) else '') for c in selected)
            links = examples(output, path.parent, checks)
            code = source_links(sources, selected[0], topic)
            evidence_links = '<br>'.join(x for x in (
                '🧪 Tests: ' + links if links else '',
                '💻 Client code: ' + code if code else '',
            ) if x)
            rows.append([f'[{editorial["clients"][f]["name"]}](../clients/{f}.md)', build_cells, behavior, evidence_links])
        if topic == 'H01':
            text += '📬 Returned results establish method availability, not conformance. ⛔ Unavailable means unsupported; 🟡 marks mixed availability, ↩️ errors only, and ⚪ no observation. Errors for malformed input are expected.\n\n'
            method_rows = []
            for method in sorted(m for m in availability if m.startswith('trace_')):
                values = []
                for f, selected in by_family.items():
                    labels = [method_status(method, c) for c in selected]
                    values.append(labels[0] if len(set(labels)) == 1 else '<br>'.join(f'{label(c)}: {value}' for c,value in zip(selected,labels)))
                method_rows.append([f'`{method}`', *values])
            text += table(['Method', *[editorial['clients'][f]['name'] for f in families]], method_rows)
            missing = {editorial['clients'][f]['name']: [m for m in sorted(availability) if m.startswith('trace_')
                                                         and any(method_status(m, c).startswith('⛔') for c in selected)]
                       for f, selected in by_family.items()}
            text += (''.join(f'{name} does not serve {", ".join(f"`{m}`" for m in methods)} on a measured build.\n\n' for name, methods in missing.items() if methods)
                     or 'Every measured build serves all nine methods.\n\n')
        else:
            text += table(['Client', 'Tested builds', 'Impact', 'Examples and code'], rows)
        text += f'## Decision needed\n\n{d["next_step"]}\n'
        save(path, text)

    text = '# Trace API: what would change?\n\nThe clients already share much of the `trace_*` API. These reports show where adopting the [draft specification](' + lock['repository'] + '/tree/' + lock['commit'] + ') would change their behavior. Start with your client, then use the examples and source links to review a proposed change.\n\n'
    text += freshness
    if previous:
        text += 'For verdicts that changed since the last capture, see [changes since the previous matrix](changes.md).\n\n'
    if native:
        def client_progress(f):
            p = progress[f]
            return dict(client=f, name=editorial['clients'][f]['name'],
                        counts={key: p['counts'][key] for key, *_ in BUCKETS}, dev_only=p['dev_only'],
                        partial=p['partial'], prs=dict(zip(('merged', 'open'), p['prs'])),
                        builds={channel: scores(c) for channel, c in (('development', p['build']), ('release', release_build(f))) if c in by_client})

        charted = [client_progress(f) for f in shown]
        save(output/'progress.svg', svg(charted, len(decisions)))
        write(output/'progress.json', dict(decisions=len(decisions), clients=charted,
              separate=[],
              harmonized=dict(development=sum('Harmonized' in s for s in statuses.values()),
                              release=sum(s.endswith('stable') for s in statuses.values()))))
        text += '## Progress\n\n' + headline + '\n\n![Development outcomes and stable agreement by client](progress.svg)\n\n'
        text += table(['Client', 'Build', *[f'{symbol} {label}' for _, symbol, label in BUCKETS], 'In dev, not stable', 'Fix PRs merged / open'], [
            [f'[{editorial["clients"][f]["name"]}](clients/{f}.md)', label(progress[f]['build']),
             *[str(progress[f]['counts'][key]) + (signed(progress[f]['gained']).replace(' since the previous capture', '') if key == 'agree' and progress[f]['gained'] else '')
               for key, *_ in BUCKETS],
             '—' if progress[f]['dev_only'] is None else str(progress[f]['dev_only']), '{} / {}'.format(*progress[f]['prs'])]
            for f in shown])
        text += ('The chart splits development agreements into those shared with stable and those seen only in development. '
                 'Differences include unavailable methods. Unmeasured covers the remaining decisions. A dash marks an absent release. '
                 'Each score shows gains and losses since the previous capture of that channel. The table groups development results by fix status. “No fix” includes partial fixes. '
                 '“Converged” and “under review” refer to the decision’s policy status. “In dev, not stable” counts agreements that the stable release does not share yet. '
                 'Fix PRs include upstream changes in client libraries and exclude closed PRs. Anvil replays compatible fixture chains, so its fork-transition and reorg scenarios stay unmeasured. '
                 '[Status key](technical.md#test-status-key) · [Policy status](../decisions/README.md#status-key)\n\n')
        text += ('### Reference implementations\n\n'
                 '[Geth](clients/geth.md) and [Nimbus](clients/nimbus.md) follow the draft. Both master builds count toward progress. '
                 'Their agreement does not add independent policy votes. Nimbus has no trace-enabled stable release in this matrix.\n\n')
    else:
        (output/'progress.svg').unlink(missing_ok=True)
        (output/'progress.json').unlink(missing_ok=True)
    replay = json.loads((root/selection['fixtures']/'summary.json').read_text()) if selection.get('fixtures') else None
    text += finish_lines(statuses, converged, fixes, replay)
    text += '## Start with your client\n\n'
    text += table(['Client', 'Main review areas'], [[f'[{editorial["clients"][f]["name"]}](clients/{f}.md)', editorial['clients'][f]['summary']] for f in families])
    text += '## Decisions to review\n\n'
    text += 'The largest API choices are [tree-path lookup](decisions/H02.md), [address-filter composition](decisions/H03.md), and [failed-frame results](decisions/H09.md). Other rows concern missing information or inconsistent execution/reporting. All recommendations remain proposals for client review.\n\n'
    text += table(['Question', 'Status', 'Proposed behavior'], [
        [f'[{title}](decisions/{topic}.md)', statuses[topic], behavior]
        for topic, title, behavior in [
            ('H02', 'How does trace_get select a frame?', 'Follow one tree path; return one object or null. An empty path selects the root.'),
            ('H03', 'How do address filters combine?', 'OR within each list, AND between sender and recipient lists.'),
            ('H30', 'Where does an unbounded filter start?', 'Default both omitted bounds to latest; historical searches specify fromBlock.'),
            ('H31', 'What block does trace_callMany use by default?', 'Accept an omitted block and use latest, matching trace_call.'),
            ('H32', 'Which tags and pending state can trace methods use?', 'Resolve mined-block tags; agree pending state and localization per method.'),
            ('H09', 'What survives a failed call?', 'Keep the error on that frame and preserve revert bytes and measured gas when available.'),
            ('H29', 'Which precompile frames are visible?', 'Keep root frames and nested frames with nonzero value; omit zero-value nested frames.'),
            ('H13', 'Signed transaction execution validity', 'Validate against the selected state, including nonce, funds and gas. Keep pool policies separate; reject each invalid transaction for its own violation.'),
        ]])
    text += '[Status definitions](../decisions/README.md#status-key). Policy direction is distinct from verified implementation on the captured builds.\n\n'
    text += '[All decisions](../decisions/README.md) · [Method availability](decisions/H01.md)\n\n'
    text += '[Client fixes](../docs/client-fixes.md) · [Client source guide](sources.md) · [Run a case](../docs/usage.md) · [Builds, coverage and raw results](technical.md) · [Consistency laws](laws.md) · [Spec decision tables](spec-tables.md)' + (' · [Upstream fixtures](fixtures.md)' if selection.get('fixtures') else '') + ' · [Standardization discussion](https://github.com/ethereum/execution-apis/issues/890)\n'
    save(output/'README.md', text)

    if laws is not None:
        notes = json.loads((root/'decisions/laws.json').read_text()) if output == (root/'reports').resolve() else {}
        save(output/'laws.md', laws_page(laws, notes, lambda c: names[c] + ' ' + label(c)))
    if tables is not None:
        save(output/'spec-tables.md', tables_page(tables, lock))

    if selection.get('fixtures'):
        folder = root/selection['fixtures']
        save(output/'fixtures.md', fixtures_page(json.loads((folder/'summary.json').read_text()), folder, editorial, revisions, output))
    else:
        (output/'fixtures.md').unlink(missing_ok=True)
    if previous:
        save(output/'changes.md', changes_page(previous, records, by_client, decisions, editorial, revisions, root/selection['matrix'], output))
    else:
        (output/'changes.md').unlink(missing_ok=True)

    text = '# Client source guide\n\nEntry points for reviewing the proposed changes. Links are pinned to the tested development revisions (master for Geth and Nimbus), so line numbers remain stable. They identify relevant code, not necessarily the full fix.\n\n'
    for f in families:
        text += f'## {editorial["clients"][f]["name"]}\n\n'
        text += table(['Area', 'Source', 'Revision'], [[group.capitalize(), f'[{ref["label"]}]({source_url(ref)})', f'`{ref["commit"][:12]}`'] for group, ref in sources[f].items()])
    text += 'Reth’s and Anvil’s inspector links point into the `revm-inspectors` 0.43.0 dependency. File hashes and anchor text are retained in [the source catalog](../decisions/sources.json).\n'
    save(output/'sources.md', text)

    text = '# Technical appendix\n\n[Back to the maintainer overview](README.md)\n\n'
    text += freshness
    text += 'The human reports summarize selected assertions against a proposed specification. Agreement is not full conformance, and an RPC error can be the correct result for an invalid-input case. Setup failures are excluded from semantic assessment. Version and commit labels identify captured builds; channel identifiers in raw artifacts describe how updates are discovered.\n\n'
    text += ('Geth’s and Nimbus’s implementations were written against the draft, so their agreement is not an independent vote for the decisions. '
             'The [long history scenario](../docs/scenarios.md#unavailable-historical-state) includes Geth. Nimbus has no verified retention adapter. Its master reports the version of its latest release, so its commit identifies the build.\n\n')
    text += ('Anvil has no Engine API, so it is captured by [replaying each chain](../docs/usage.md#replica-captures) rather than through Hive. '
             'Every replayed block is compared with the fixture header; chains whose forks activate after genesis, reorgs and pruning are not captured for it.\n\n')
    text += ('## Test status key\n\n'
             '- ✅ **Checked cases agree:** the evaluated cases match the proposed contract; not full conformance.\n'
             '- ⚠️ **Differs:** at least one checked assertion differs from the proposal.\n'
             '- 🛠️ **Fix submitted:** the build differs, lacks the method or is partially assessed, and linked PRs for its client and decision cover the measured difference. '
             'Each is open, or merged but not yet in the build: its commit, or for a library its release, is not in the build’s source or lockfile. '
             'The captured checks are unchanged; the marker leaves a build once the recorded uptake facts show the fix in it. A difference with only partial fixes keeps ⚠️, ⛔ or 🟡 and links them as “partial fix”. '
             '[Related PRs](../docs/client-fixes.md).\n'
             '- ⛔ **Method unavailable:** the tested method is unsupported.\n'
             '- 🟡 **Partially assessed:** some declared cases or topics were not evaluated.\n'
             '- ⚪ **Not assessed:** no evaluated assertion establishes an outcome.\n'
             '- 🚧 **Blocked:** a missing response, failed setup or earlier failure prevents this check.\n'
             '- 🔎 **Control / not applicable:** reference evidence or a property that does not apply; never a semantic pass.\n'
             '- ❔ **Policy open:** observed behavior is recorded without a settled assertion.\n\n'
             'Build labels show versions and source commits. Test outcomes are separate from '
             '[policy agreement and harmonization](../decisions/README.md#status-key).\n\n')
    text += '## Reproduction and machine-readable results\n\nSee [usage](../docs/usage.md) for commands and [stateful scenarios](../docs/scenarios.md) for setup requirements. '
    text += '[checks.json](checks.json) retains every assertion; [comparisons.json](comparisons.json) groups exact responses; [assessment.json](assessment.json) pins the specification and assessment source hashes. Each case links its original response and run manifest.\n\n'
    text += 'To reproduce one case, use its linked manifest and the exact client, corpus and case name:\n\n```sh\nuv run trace-interop run --lock evidence/2026-09-21/RUN/manifest.json \\\n  --clients CLIENT --corpus CORPUS --case "^CASE$" --output runs/reproduce\n```\n\n'
    gaps = sorted({(r['client'],r['run'],r['corpus']) for r in records if not r['eligible']})
    text += '## Assertion coverage\n\nCoverage below counts all selected trace observations, including missing responses and failed setup, separately from schema validation. Partially assessed means at least one assertion has a verdict and another is blocked or unassessed. This includes follow-on properties blocked by a client defect, unsupported methods, and missing independent evidence; it is a coverage label, not a client verdict. A checked assertion is not proof of the rest of the topic.\n\n'
    text += table(['Coverage', 'Observations'], [[{'assessed': '🔎 Assessed', 'partial': '🟡 Partial', 'unassessed': '⚪ Unassessed', 'blocked':'🚧 Blocked', 'control':'🔎 Control'}[status], sum(r.get('assessment')==status for r in records if r['method'].startswith('trace_'))] for status in ['assessed','partial','unassessed','blocked','control']])
    partial_records = [r for r in records if r['method'].startswith('trace_') and r.get('assessment') == 'partial']
    partial_differences = sum(any(c['status'] == 'change_needed' for c in r['checks']) for r in partial_records)
    text += f'\nOf the partial observations, {partial_differences} already have a differing assertion; {len(partial_records)-partial_differences} have only support or evidence gaps alongside their checked assertions. Result-schema validation is reported separately.\n\n'
    property_gaps = defaultdict(lambda: defaultdict(int))
    for r in records:
        if r['method'].startswith('trace_'):
            for c in r['checks']:
                if c['status'] in ['unassessed','blocked','control','not_applicable']:
                    property_gaps[(c['topic'],c['status'],c.get('detail',''))][r['client']] += 1
    text += '\n### Unevaluated properties\n\nEach row names the reason; controls and inapplicable properties do not count as passes. Counts are topic obligations, so one response may appear more than once.\n\n'
    text += table(['Topic','Disposition','Reason','Observations'], [[topic,kind,detail,sum(counts.values())] for (topic,kind,detail),counts in sorted(property_gaps.items())])
    text += 'Eligibility is recomputed from the frozen head and independent scenario controls. `capture_eligible` in checks.json preserves the original capture decision; original summaries and wire observations are unchanged.\n\n'
    uncaptured = defaultdict(lambda: (set(), set()))
    for c in clients:
        for topic, checks in by_client[c].items():
            for q in checks:
                if q.get('requirement') == 'Capture the declared case.':
                    cases, builds = uncaptured[topic, q['corpus']]
                    cases.add(q['case']); builds.add(c)
    text += ('## Uncaptured declared cases\n\nA decision declares the cases that are its evidence. A build that never ran one of them is not fully measured on that decision, '
             'whatever its other cases show, and the decision cannot harmonize until every native build has run them.\n\n')
    text += table(['Decision', 'Scenario', 'Cases', 'Builds without a capture'], [
        [f'[{topic}](decisions/{topic}.md)', corpus, ', '.join(f'[{case}](cases/{corpus}/{case}.md)' for case in sorted(cases)),
         ', '.join(names[c] + ' ' + label(c) for c in sorted(builds))]
        for (topic, corpus), (cases, builds) in sorted(uncaptured.items())]) if uncaptured else 'Every build ran every declared case.\n\n'
    text += '## Setup gaps\n\n'
    text += table(['Build', 'Scenario', 'Run evidence'], [[names[c]+' · '+label(c), corpus, f'[{run}]({relative(run_manifests[run].parent/"summary.json", output)})'] for c,run,corpus in gaps]) if gaps else 'All selected runs passed their scenario eligibility checks.\n\n'
    text += '## Result-shape checks\n\nThese cases returned results that differ from the draft schema. The case pages retain the validation details; an unclassified schema failure is not silently counted as agreement.\n\n'
    shape = defaultdict(list)
    for r in records:
        if r.get('schema', {}).get('status') == 'invalid':
            shape[(r['corpus'],r['case'])].append(r['client'])
    text += table(['Case', 'Affected builds'], [[f'[{corpus}/{case}](cases/{corpus}/{case}.md)', ', '.join(names[c]+' '+label(c) for c in sorted(set(cs)))] for (corpus,case),cs in sorted(shape.items())])
    text += '## Runs\n\nCapture completeness records whether requests finished, not whether their results match the proposal.\n\n'
    text += table(['Run', 'Corpus', 'Capture complete'], [[f'[{row["name"]}]({row["manifest"]})',row['corpus'],'✅ Yes' if row['complete'] else '⚠️ No'] for row in run_rows])
    save(output/'technical.md', text)
    if output == (root/'reports').resolve():
        text = '# Trace API decisions\n\n[Client reports](../reports/README.md) · [Tested builds and coverage](../reports/technical.md) · [Source guide](../reports/sources.md)\n\n'
        index_families = dict.fromkeys([*NATIVE_CLIENTS, *REFERENCE_BUILDS, *REPORTED_CLIENTS])
        text += ('The target is a useful, precise contract. Historical implementations explain compatibility costs, '
                 'but do not decide the recommendation. Intentional departures need a concrete benefit and an '
                 'explicit migration cost; observed agreement alone does not establish correctness.\n\n')
        if native:
            text += headline + ' [Progress by client](../reports/README.md#progress).\n\n'
        def channel_symbols(topic, channel):
            symbols = []
            for f in index_families:
                client = release_build(f) if channel == 'release' else progress_build(f)
                symbols.append(build_verdict(client, topic).split(' ', 1)[0] if client in by_client else '—')
            return ''.join(symbols)
        text += table(['Decision', 'Status', 'Positions', 'Question', 'Stable', 'Dev'], [
            [f'[{t}](../reports/decisions/{t}.md)', statuses[t],
             ''.join(POSITIONS[stances[t][c]['position']].split(' ')[0] if c in stances[t] else NO_POSITION.split(' ')[0] for c in NATIVE_CLIENTS),
             f'**{d["title"]}**<br>{d["question"]}', channel_symbols(t, 'release'), channel_symbols(t, 'development')]
            for t,d in decisions.items()])
        text += '## Status key\n\n### Client checks\n\n'
        text += '**Client order:** ' + ' → '.join(f'[{editorial["clients"][f]["name"]}](../reports/clients/{f}.md)' for f in index_families) + '. Geth has separate stable and master captures. A dash marks a missing build, including Nimbus stable. Geth, Nimbus and Anvil stay outside harmonization and positions.\n\n'
        text += ('Stable/dev symbols describe captured checks: ✅ agree · ⚠️ differ · 🛠️ fix submitted · ⛔ unavailable · '
                 '🟡 partial · ⚪ unassessed · 🚧 blocked · ❔ policy open · 🔎 control/N/A. '
                 '🛠️ replaces ⚠️, ⛔ or 🟡 while [related PRs](../docs/client-fixes.md) for that client and decision cover the measured difference '
                 'and are not yet in the build; partial fixes leave ⚠️, ⛔ or 🟡 in place. The captured checks are unchanged. '
                 '[Outcome details](../reports/technical.md#test-status-key).\n\n')
        text += '### Policy status\n\n' + LEGEND + '\n\n### Client positions\n\n' + POSITION_LEGEND + '\n'
        text += '\nDecision pages link directly relevant upstream issues and PRs as context. A filed issue, proposed patch or merged change does not establish cross-client agreement or change the captured checks for the pinned builds; 🛠️ only marks a difference with a submitted fix, and [client fixes](../docs/client-fixes.md) tracks implementation and retesting.\n'
        save(root/'decisions/README.md', text)
        save(root/'docs/client-fixes.md', fixes_page(fixes, root, root/'docs', editorial['clients']))

"""Policy progress is editorial; implementation milestones require captured evidence."""

from datetime import date, datetime

NATIVE_CLIENTS = ('besu', 'erigon', 'nethermind', 'reth')
# Implementations counted in the progress totals with the native clients, but outside harmonization and positions.
REPORTED_CLIENTS = ('anvil',)
# Implementations that follow the draft, each with one captured build because no release has the namespace yet.
# They are reported separately: outside the progress totals, harmonization and positions.
SEPARATE_BUILDS = {'geth': 'go-ethereum_trace', 'nimbus': 'nimbus-el_development'}
POLICY_LABELS = {'review': '⚪ Under review', 'diverging': '🔀 Diverging', 'converged': '🤝 Converged'}
LEGEND = (
    '- ⚪ **Under review:** no recorded policy conclusion. '
    '\n- 🔀 **Diverging:** competing policy positions. '
    '\n- 🤝 **Converged:** direction aligned, implementation work or verification remains; not unanimous formal approval. '
    '\n- 🧪 **Harmonized · dev:** converged and all declared cases pass on the captured development builds of Besu, Erigon, Nethermind and Reth. '
    '\n- ✅ **Harmonized · stable:** the same is also verified on their captured releases. '
    '\n\nMissing cases, ineligible runs, unsupported methods, unchecked assertions and invalid result schemas prevent harmonization. '
    'A declared case that another decision’s rule governs for that request is not applicable: it neither blocks nor counts as evidence. Each decision page lists what still blocks it. '
    'Each client/channel uses its most recently captured immutable build; evidence from different builds is never combined. These are milestones for the declared cases at the linked revisions, not full conformance or a claim about the latest builds. '
    'Geth and Nimbus, captured from their master branches because no release has the namespace yet, and Foundry’s Anvil development node are reported separately and are not policy votes.'
)


BLOCKERS = {
    'uncaptured': 'declared case not captured',
    'ineligible': 'capture not eligible',
    'unchecked': 'no assertion evaluated',
    'change_needed': 'differs',
    'unsupported': 'method unavailable',
    'blocked': 'check blocked',
    'unassessed': 'not assessed',
    'schema': 'schema-invalid result',
    'build': 'no single newest build with provenance',
    'scope': 'no declared cases',
}


def harmonization_blockers(decision, records, channel):
    """What keeps a channel from harmonizing a decision, as (client, corpus/case or None, BLOCKERS key) rows.

    A declared case whose checks for this decision are all not applicable belongs to another decision's
    rule for that request: it neither blocks nor counts as assessed evidence.
    """
    required = set(decision['cases'])
    if not required:
        return [(None, None, 'scope')]
    topic = decision['id']
    blockers = []
    for family in NATIVE_CLIENTS:
        captured = [r for r in records if r['client'] == f'{family}_{channel}']
        try:
            times = [datetime.fromisoformat(r['captured_at']) for r in captured]
        except (ValueError, TypeError):
            times = []
        builds = {r['build_id'] for r, t in zip(captured, times) if t == max(times)} if times else set()
        if (not captured or len(times) != len(captured) or any(not r.get('build_id') for r in captured)
                or any(t.tzinfo is None for t in times) or len(builds) != 1):
            blockers.append((family, None, 'build'))
            continue
        current = next(iter(builds))
        relevant = [r for r in captured if r['build_id'] == current
                    and (r['corpus']+'/'+r['case'] in required
                         or any(c['topic'] == topic for c in r['checks']))]
        found = [(family, case, 'uncaptured') for case in sorted(required - {r['corpus']+'/'+r['case'] for r in relevant})]
        assessed = False
        for record in relevant:
            case = record['corpus']+'/'+record['case']
            topical = [c for c in record['checks'] if c['topic'] == topic]
            checks = [c for c in topical if c['status'] not in ['control','not_applicable','observation']]
            if not checks and (case not in required
                               or record['eligible'] and any(c['status'] in ['observation','not_applicable'] for c in topical)):
                continue
            if not record['eligible']:
                found.append((family, case, 'ineligible'))
            elif not checks:
                found.append((family, case, 'unchecked'))
            else:
                found += [(family, case, status) for status in sorted({c['status'] for c in checks} - {'matches'})]
                if record.get('schema', {}).get('status') == 'invalid':
                    found.append((family, case, 'schema'))
                assessed = True
        if not assessed and not found:
            found.append((family, None, 'unchecked'))
        blockers += found
    return blockers


def channel_harmonized(decision, records, channel):
    return not harmonization_blockers(decision, records, channel)


def decision_status(decision, records, position):
    policy = position.get('policy', 'review')
    if policy not in POLICY_LABELS:
        raise ValueError(f'Unknown policy status: {policy}')
    if policy != 'review' and (not position.get('sources') or not position.get('note')):
        raise ValueError('A policy conclusion needs a note and source links')
    if policy == 'converged' and channel_harmonized(decision, records, 'development'):
        if channel_harmonized(decision, records, 'release'):
            return '✅ Harmonized · stable'
        return '🧪 Harmonized · dev'
    return POLICY_LABELS[policy]


POSITIONS = {'agree': '👍 Agrees', 'implemented': '🔧 Implemented', 'scoped': '◐ Scoped support', 'conditional': '✋ Conditional', 'object': '👎 Objects', 'previous': '◷ Earlier proposal'}
NO_POSITION = '· No response'
POSITION_LEGEND = (
    '**Client order:** Besu → Erigon → Nethermind → Reth. 👍 agrees · 🔧 implemented · ◐ supports the named part only · ✋ agrees on conditions · 👎 objects · ◷ earlier proposal · `·` no response. '
    'A position is a client team’s stated view of the recommendation. 🔧 marks a client with no stated view whose maintainers merged a fix implementing it '
    '(a complete, non-partial PR in [client fixes](../docs/client-fixes.md)): evidence of implementation at the time of the merge, not an endorsement of the current text. Private feedback is explicitly marked with its provenance and has no public evidence link. Positions are separate from the policy status and from the captured checks.'
)


def valid_position_source(source):
    if not source.get('label'):
        return False
    if source.get('kind', 'public') == 'public':
        return bool(source.get('url'))
    if source.get('kind') != 'private' or source.get('url') or not source.get('provenance'):
        return False
    try:
        date.fromisoformat(source['received_at'])
    except (KeyError, TypeError, ValueError):
        return False
    return True


def position_source(source):
    """Public evidence links and explicitly attributed, unlinked private feedback."""
    if source.get('kind') == 'private':
        return f'{source["label"]} (private; {source["provenance"]}; received {source["received_at"]})'
    return f'[{source["label"]}]({source["url"]})'


def check_positions(status, decisions):
    """Recorded client positions name a known decision and native client, with a note and sources."""
    for topic, entry in status.items():
        if topic not in decisions:
            raise ValueError(f'Policy status references an unknown decision: {topic}')
        for client, position in entry.get('positions', {}).items():
            if (client not in NATIVE_CLIENTS or position.get('position') not in POSITIONS or not position.get('note')
                    or not position.get('sources') or any(not valid_position_source(s) for s in position['sources'])):
                raise ValueError(f'invalid client position: {topic}/{client}')
    return status


def client_positions(recorded, merged):
    """Recorded positions, plus implementation without a stated view from merged (client, source) fixes; a recorded position wins."""
    positions = {}
    for client, source in merged:
        positions.setdefault(client, {'position': 'implemented', 'note': 'Merged a fix implementing the recommendation; no stated position.', 'sources': []})['sources'].append(source)
    for client, position in recorded.items():
        known = {s['url'] for s in position['sources'] if s.get('url')}
        positions[client] = dict(position, sources=position['sources'] + [s for s in positions.get(client, {}).get('sources', []) if s['url'] not in known])
    return positions

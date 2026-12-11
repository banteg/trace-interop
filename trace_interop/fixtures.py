"""The draft's own fixtures, replayed through unmodified upstream Hive against a matrix's builds.

The matrix measures clients against this repository's cases and models. This is the other view: Hive's
rpc-compat simulator, at the upstream revision below, clones execution-apis at the pinned draft commit,
builds its OpenRPC document and replays each `trace_*` fixture, comparing the response exactly as
upstream CI will once the draft merges. Neither the simulator nor a client adapter is changed.
"""
import json
from pathlib import Path
import re
import subprocess

# The first upstream Hive revision whose Geth adapter serves the trace namespace (ethereum/hive#1682).
HIVE = '3d79c09493e2d22b771bfc5e321d64e652a1a3f4'
SPEC = 'https://github.com/ethereum/execution-apis'
SUITE = 'ethereum/rpc-compat'
# `testing_*` fixtures commit blocks before the trace fixtures run, so they are replayed and not counted.
LIMIT = '/(testing_|trace_)'
# Hive clients whose adapter does not serve the trace namespace at that revision, which unmodified Hive cannot replay.
UNSERVED = {'nimbus-el'}
CASE = re.compile(r'(trace_\w+/[\w-]+) \((.+)\)')


def checkout():
    from .cli import ROOT, run
    path = ROOT/'.cache/hive-fixtures'
    if not path.exists():
        path.mkdir(parents=True)
        run('git', 'init', '-q', str(path))
        run('git', 'remote', 'add', 'origin', 'https://github.com/ethereum/hive.git', cwd=path)
        run('git', 'fetch', '--depth=1', 'origin', HIVE, cwd=path)
        run('git', 'checkout', '--detach', 'FETCH_HEAD', cwd=path)
    if run('git', 'rev-parse', 'HEAD', cwd=path, capture=True).strip() != HIVE or run('git', 'status', '--porcelain', cwd=path, capture=True).strip():
        raise ValueError('the fixture Hive cache is not the clean pinned revision')
    if not (path/'hive').exists():
        run('go', 'build', '-o', 'hive', '.', cwd=path)
    return path


def hosted(lock):
    """The builds of a clients lock that Hive hosts, which a replay of that lock has to cover."""
    from .replica import REPLICA_CLIENTS
    return sorted(name for name, info in lock['clients'].items() if info['client'] not in REPLICA_CLIENTS | UNSERVED)


def summarize(result, fixtures, builds):
    """{fixtures, builds: {build: {version, passed, failed}}} from one Hive suite result, over the draft's pinned
    `fixtures` and the `builds` the lock names. Whatever the suite never ran counts as failed, a fixture or
    a whole build; a trace fixture or a build outside the pins belongs to another draft or another matrix."""
    if len(set(fixtures)) != len(fixtures) or len(set(builds)) != len(builds):
        raise ValueError('duplicate fixture or build in replay pins')
    outcomes = {}
    for case in result['testCases'].values():
        if (match := CASE.fullmatch(case['name'])):
            ran = outcomes.setdefault(match[2], {})
            if match[1] in ran:
                raise ValueError('duplicate trace fixture result: ' + case['name'])
            passed = case['summaryResult']['pass']
            if type(passed) is not bool:
                raise ValueError('invalid trace fixture result: ' + case['name'])
            ran[match[1]] = passed
    unpinned = sorted({name for ran in outcomes.values() for name in ran} - set(fixtures)) + sorted(outcomes.keys() - set(builds))
    if unpinned or not fixtures or not builds:
        raise ValueError('the replay does not match its pins: ' + (', '.join(unpinned) or 'no fixture or no build is pinned'))
    return {'fixtures': sorted(fixtures),
            'builds': {build: {'version': result['clientVersions'].get(build, '').strip().partition('\n')[0], 'passed': sum(outcomes.get(build, {}).get(name, False) for name in fixtures),
                               'failed': [name for name in sorted(fixtures) if not outcomes.get(build, {}).get(name)]}
                       for build in sorted(builds)}}


def standing(summary, channel):
    """(builds of `channel` that pass every pinned fixture, builds of the channel). The channel has reached
    the suite when the two are equal and not zero."""
    builds = [build for name, build in summary['builds'].items() if name.endswith('_' + channel)]
    return sum(not build['failed'] and build['passed'] == len(summary['fixtures']) > 0 for build in builds), len(builds)


def replay(lock_path, spec, output):
    """Run the suite against every build of the lock that Hive hosts and write the evidence folder."""
    from .cli import docker_state, read, remove_capture_leftovers, run, sha, verified_image, write
    output.mkdir(parents=True)
    hive = checkout()
    lock, entries, created = read(lock_path), [], []
    for name in hosted(lock):
        info = lock['clients'][name]
        image, local, tag = verified_image(name, info), 'trace-interop/'+info['client'], info['image_id'].split(':')[1]
        if 'local_image' not in info and subprocess.run(['docker', 'image', 'inspect', f'{local}:{tag}'], capture_output=True).returncode:
            created.append(f'{local}:{tag}')
        run('docker', 'tag', image, f'{local}:{tag}')
        entries.append({'client': info['client'], 'nametag': name.removeprefix(info['client']+'_'), 'build_args': {'baseimage': local, 'tag': tag}})
    write(output/'clients.yaml', entries)  # JSON is valid YAML
    before = docker_state()
    with (output/'runner.log').open('w') as log:
        process = subprocess.run([str(hive/'hive'), '--client-file', str(output/'clients.yaml'), '--sim', SUITE, '--sim.limit', LIMIT,
                                  '--sim.buildarg', 'branch='+spec['commit'], '--sim.parallelism', '1', '--results-root', str(output/'hive')],
                                 cwd=hive, stdout=log, stderr=subprocess.STDOUT)
    remove_capture_leftovers(before, created)
    result, = [p for p in (output/'hive').glob('*.json') if p.name != 'hive.json']
    write(output/'summary.json', {'spec': {'repository': SPEC, 'commit': spec['commit']}, 'hive': HIVE, 'suite': SUITE, 'limit': LIMIT,
                                  'lock_sha256': sha(lock_path), 'result': str(result.relative_to(output)), 'result_sha256': sha(result),
                                  'runner_exit_code': process.returncode, **summarize(json.loads(result.read_text()), spec['fixtures'], hosted(lock))})
    return read(output/'summary.json')

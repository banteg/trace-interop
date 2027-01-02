"""Resolve current published client builds once, then capture immutable digests."""
import datetime as dt
import json
import os
from pathlib import Path
import re
import urllib.request

CLIENTS = {
    # Geth master is built from source below. Releases ship in the official client-go image.
    'go-ethereum': dict(repository='ethereum/go-ethereum', release_image='ethereum/client-go', prefix='v'),
    'reth': dict(repository='paradigmxyz/reth', release_image='ghcr.io/paradigmxyz/reth',
                 development='ghcr.io/paradigmxyz/reth:nightly', prefix='v'),
    'erigon': dict(repository='erigontech/erigon', release_image='erigontech/erigon',
                   development='erigontech/erigon:main-latest', prefix='v'),
    'nethermind': dict(repository='NethermindEth/nethermind', release_image='nethermind/nethermind',
                       development='nethermindeth/nethermind:master', prefix=''),
    'besu': dict(repository='besu-eth/besu', release_image='hyperledger/besu',
                 development='hyperledger/besu:develop', prefix=''),
    # Foundry's `stable` tag lags its releases, so the release channel uses the version tag.
    'anvil': dict(repository='foundry-rs/foundry', release_image='ghcr.io/foundry-rs/foundry',
                  development='ghcr.io/foundry-rs/foundry:nightly', prefix='v'),
    # Nimbus first shipped the trace namespace in v0.4.6.
    'nimbus-el': dict(repository='status-im/nimbus-eth1', release_image='statusim/nimbus-eth1',
                      development='statusim/nimbus-eth1:master', prefix='v'),
}
NAMES = [f'{client}_{channel}' for client, config in CLIENTS.items() for channel in ['release','development']
         if ('release_image' if channel == 'release' else channel) in config]


def github_json(path):
    headers = {'Accept':'application/vnd.github+json', 'User-Agent':'trace-interop'}
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if token:
        headers['Authorization'] = 'Bearer '+token
    request = urllib.request.Request('https://api.github.com/'+path, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def current_references(names, fetch=None):
    """Never fall back to an old version if release discovery is unavailable."""
    if not names or len(names)!=len(set(names)) or any(n not in NAMES for n in names):
        raise ValueError('select distinct known client channels')
    fetch = fetch or github_json
    references = {}
    for name in names:
        client, channel = name.split('_')
        config = CLIENTS[client]
        info = dict(client=client, repository='https://github.com/'+config['repository'], channel=channel)
        if channel == 'release':
            release = fetch('repos/'+config['repository']+'/releases/latest')
            tag = release['tag_name']
            if release.get('draft') or release.get('prerelease') or not re.fullmatch(r'v?\d+\.\d+\.\d+',tag):
                raise ValueError('unexpected stable release: '+str(tag))
            info.update(requested=config['release_image']+':'+config['prefix']+tag.removeprefix('v'),
                        release=dict(tag=tag, published_at=release['published_at'], url=release['html_url']))
        else:
            info['requested'] = config['development']
        references[name] = info
    return references


def resolve_native(output, names=None):
    from .cli import run, write, HIVE
    output = Path(output)
    if output.exists():
        raise ValueError('use a new lock filename; existing locks are immutable')
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    references = current_references(NAMES if names is None else names)
    clients = {}
    for name, info in references.items():
        image = info['requested']
        run('docker','pull',image)
        meta = json.loads(run('docker','image','inspect',image,capture=True))[0]
        repository = image.rsplit(':',1)[0]
        digest = next(d for d in meta['RepoDigests'] if d.startswith(repository+'@'))
        clients[name] = dict(info, digest=digest, image_id=meta['Id'], architecture=meta['Architecture'],
                             created=meta['Created'], labels=meta['Config'].get('Labels') or {})
    lock = dict(resolution='latest-published', resolution_started_at=started,
                resolved_at=dt.datetime.now(dt.timezone.utc).isoformat(), hive_commit=HIVE, clients=clients)
    write(output,lock)
    return lock


GETH = dict(repository='https://github.com/ethereum/go-ethereum', ref='refs/heads/master')


def resolve_geth(output):
    """Build upstream Geth master independently of the stable image."""
    from .cli import ROOT, run, read
    import sys
    source = ROOT/'.cache/geth-current'
    if not source.exists():
        source.mkdir(parents=True)
        run('git','init','-q',str(source))
        run('git','remote','add','origin',GETH['repository'],cwd=source)
    if run('git','remote','get-url','origin',cwd=source,capture=True).strip()!=GETH['repository']:
        raise ValueError('unexpected Geth cache origin')
    if run('git','status','--porcelain',cwd=source,capture=True).strip():
        raise ValueError('Geth resolver cache is dirty; refusing to replace local work')
    run('git','fetch','--depth=1','origin',GETH['ref'],cwd=source)
    run('git','checkout','--detach','FETCH_HEAD',cwd=source)
    run(sys.executable,str(ROOT/'scripts/build_geth.py'),'--source',str(source),'--ref',GETH['ref'],'--output',str(output))
    return read(output)


def matrix_lock(output, reproduce=None):
    from .cli import read, write, HIVE
    output = Path(output)
    if output.exists():
        raise ValueError('use a new lock filename; existing locks are immutable')
    if reproduce:
        lock = read(reproduce)
        expected = set(NAMES) | {'go-ethereum_trace'}
        # Stable Geth and Nimbus joined in that order. Preserve both historical layouts.
        before_nimbus = expected - {'nimbus-el_release'}
        if set(lock['clients']) not in (expected, before_nimbus, before_nimbus - {'go-ethereum_release'}):
            raise ValueError('reproduction requires a lock with every native build and Geth')
    else:
        lock = resolve_native(output.parent/'native.lock.json')
        geth = resolve_geth(output.parent/'geth.lock.json')
        if lock['hive_commit'] != geth['hive_commit']:
            raise ValueError('incompatible Hive revisions')
        lock['clients'].update(geth['clients'])
    if lock['hive_commit'] != HIVE:
        raise ValueError('incompatible Hive revision')
    write(output,lock)
    return lock


def lagging_development(clients):
    """Development builds created before their client's release build.

    A moving development tag can be current yet older than a release that shipped after it was
    built (for example a nightly published hours before the release). Such a build measures an
    earlier revision than the release, so it is reported rather than silently labeled newer.
    """
    created = lambda info: dt.datetime.fromisoformat(info['created'])
    lagging = {}
    for client in CLIENTS:
        development, release = (clients.get(f'{client}_{channel}') for channel in ('development', 'release'))
        if development and release and created(development) < created(release):
            lagging[f'{client}_development'] = dict(created=development['created'], release=release['release']['tag'],
                                                    release_created=release['created'])
    return lagging


def check_current(lock):
    """Live preflight: stale references/digests or a moved Geth head fail closed.

    A suite checks once before its first corpus and uses that immutable snapshot
    throughout. Moving tags are never re-resolved in the middle of a matrix.
    """
    from .cli import run
    if not lock.get('clients'):
        raise ValueError('empty client lock')
    native = [name for name in lock['clients'] if name != 'go-ethereum_trace']
    references = current_references(native) if native else {}
    stale = []
    for name, info in references.items():
        pinned = lock['clients'][name]
        image = info['requested']
        if pinned['requested'] != image:
            stale.append(f'{name}: {pinned["requested"]} -> {image}')
            continue
        # pull contacts the registry; inspecting the local tag alone can be stale.
        run('docker','pull',image)
        meta = json.loads(run('docker','image','inspect',image,capture=True))[0]
        if meta['Id'] != pinned.get('image_id') or pinned.get('digest') not in meta['RepoDigests']:
            stale.append(f'{name}: published image moved from {pinned.get("image_id")} to {meta["Id"]}')
    geth = lock['clients'].get('go-ethereum_trace')
    if geth:
        source = geth['source']
        refs = run('git','ls-remote',source['repository'],source['ref'],capture=True).splitlines()
        if len(refs)!=1 or not re.fullmatch(r'[0-9a-f]{40}\s+'+re.escape(source['ref']),refs[0]):
            raise ValueError('could not establish the current Geth head')
        head = refs[0].split()[0]
        if source['dirty'] or source['commit'] != head:
            stale.append(f'go-ethereum_trace: source moved to {head}')
    if stale:
        raise ValueError('stale client lock; resolve a fresh matrix or explicitly reproduce history:\n'+'\n'.join(stale))
    return dict(checked_at=dt.datetime.now(dt.timezone.utc).isoformat(), status='current',
                clients={name:info['image_id'] for name,info in lock['clients'].items()},
                lagging_development=lagging_development(lock['clients']))

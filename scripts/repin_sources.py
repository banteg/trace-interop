"""Re-pin decisions/sources.json to the measured development builds (master for Geth and Nimbus).

Each reference names a file, a line and that line's text (`anchor`). For a reference in the client's own
repository, the script fetches the file at the measured build's commit, finds the anchor again and rewrites
`commit`, `line` and `sha256` (of the file). A reference whose file or anchor is gone, or whose anchor is
no longer unique, is left unchanged and reported: it needs a new anchor chosen by hand. Library references
are reported too, since the build's lockfile, not its commit, selects the library revision.
"""
import hashlib
import json
from pathlib import Path
import subprocess

from refresh_fixes import current_builds
from trace_interop.presentation import family

ROOT = Path(__file__).resolve().parents[1]


def fetch(repository, commit, path):
    """A file's bytes at a commit, or None when it does not exist there."""
    name = repository.removeprefix('https://github.com/')
    result = subprocess.run(['gh', 'api', f'repos/{name}/contents/{path}?ref={commit}', '-H', 'Accept: application/vnd.github.raw'],
                            capture_output=True, check=False)
    return result.stdout if result.returncode == 0 else None


def repin(sources, builds):
    """Rewrite the references in place; returns [(client, group, reason)] for those left unchanged."""
    targets = {family(client): ref for client, ref in builds.items() if client.endswith(('_development', '_trace'))}
    skipped = []
    for client, groups in sources.items():
        target = targets[client]
        for group, ref in groups.items():
            if ref['repository'] != target['repository']:
                skipped.append((client, group, f'library reference in {ref["repository"]}'))
                continue
            content = fetch(ref['repository'], target['commit'], ref['path'])
            lines = [] if content is None else content.decode().splitlines()
            found = [number for number, line in enumerate(lines, 1) if line.strip() == ref['anchor'].strip()]
            if len(found) != 1:
                skipped.append((client, group, 'file is gone' if content is None else f'anchor found {len(found)} times'))
                continue
            ref.update(commit=target['commit'], line=found[0], sha256=hashlib.sha256(content).hexdigest())
    return skipped


if __name__ == '__main__':
    path = ROOT/'decisions/sources.json'
    sources = json.loads(path.read_text())
    skipped = repin(sources, current_builds(ROOT))
    path.write_text(json.dumps(sources, indent=2) + '\n')
    for client, group, reason in skipped:
        print(f'{client}/{group}: left unchanged, {reason}')
    print(f'Re-pinned {sum(map(len, sources.values())) - len(skipped)} references; {len(skipped)} need attention.')

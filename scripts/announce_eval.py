"""Print the Telegram caption announcing the eval matrix that reports.lock.json selects.

The caption gives each client's development and stable scores from reports/progress.json, the
decisions its build agrees on with their change since the previous matrix, and links to the
pages at `--url`. It is Telegram HTML whose visible text stays within the 1024-character photo
caption limit; the progress chart is sent as the photo.
"""
import argparse
from html import escape, unescape
import json
from pathlib import Path
import re

from trace_interop.progress import score_label

ROOT = Path(__file__).resolve().parents[1]
CAPTION_LIMIT = 1024


def channel(clients, name):
    return ' · '.join(f'{escape(c["name"])} {score_label(c["builds"].get(name))}' for c in clients)


def caption(root, url):
    matrix = Path(json.loads((root/'reports.lock.json').read_text())['matrix'])
    progress = json.loads((root/'reports/progress.json').read_text())
    clients = progress['clients']
    total = {key: sum(c['builds']['development'].get(key, 0) for c in clients) for key in ('agree', 'gained', 'lost')}
    total['agree'] = f'{total["agree"]} of {len(clients) * progress["decisions"]} agree'
    links = [('Progress', 'reports/README.md#progress')]
    if (root/'reports/changes.md').exists():
        links.append(('Changes', 'reports/changes.md'))
    links.append(('Eval notes', (matrix/'README.md').as_posix()))
    text = '\n'.join([
        f'<b>Eval {escape(matrix.parent.name)}</b> · {score_label(total)}',
        '',
        f'Dev: {channel(clients, "development")}',
        f'Stable: {channel(clients, "release")}',
        '',
        f'Scores count decisions that agree with the draft, of {progress["decisions"]}.',
        ' · '.join(f'<a href="{escape(f"{url}/{path}")}">{name}</a>' for name, path in links),
    ])
    visible = len(unescape(re.sub(r'<[^>]+>', '', text)))
    if visible > CAPTION_LIMIT:
        raise ValueError(f'caption is {visible} characters; Telegram allows {CAPTION_LIMIT}')
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--url', required=True, help='base URL of the repository files, e.g. a GitHub blob URL at the commit')
    args = parser.parse_args()
    print(caption(ROOT, args.url.rstrip('/')))


if __name__ == '__main__':
    main()

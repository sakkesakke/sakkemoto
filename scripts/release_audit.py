#!/usr/bin/env python3
"""Verify every inventoried legacy path against this deliberately curated release."""
import json
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit


def audit(root, out):
    manifest = json.loads((root/'content/migration.json').read_text())
    entries = manifest['routes']
    redirects = {r['source']: r for r in json.loads((root/'content/redirects.json').read_text())}
    articles = json.loads((root/'content/articles.json').read_text())
    if manifest['selectedArticleCount'] != len(articles):
        raise ValueError('Release article count differs from selected content')
    paths = [r['path'] for r in entries]
    if len(paths) != 804 or len(set(paths)) != len(paths):
        raise ValueError('Legacy inventory is incomplete or contains duplicate paths')
    for row in entries:
        path = row['path']
        if not path.startswith('/') or '..' in path.split('/') or urlsplit(row['originalUrl']).path != path:
            raise ValueError('Invalid legacy path: '+path)
        page = out/path.lstrip('/')/'index.html'
        if row['kind'] == 'retained':
            if row['expectedStatus'] != 200 or not page.is_file() or path in redirects:
                raise ValueError('Retained legacy route is missing or shadowed: '+path)
        elif row['kind'] == 'redirect':
            rule = redirects.get(path)
            if row['expectedStatus'] != 301 or not rule or row['destination'] != rule['destination']:
                raise ValueError('Legacy redirect differs from release decision: '+path)
        elif row['kind'] == 'preserved_outside_release':
            if row['expectedStatus'] != 404 or page.exists() or path in redirects:
                raise ValueError('Outside-release route has an unreviewed live outcome: '+path)
        else:
            raise ValueError('Unknown release decision: '+path)
    result = dict(edition=manifest['edition'],selectedArticles=len(articles),legacyPaths=len(paths),outcomes=dict(Counter(r['kind'] for r in entries)))
    print('PASS: 804 legacy release decisions; '+json.dumps(result['outcomes']))
    return result


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    audit(root, root/'dist')

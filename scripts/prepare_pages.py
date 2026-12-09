#!/usr/bin/env python3
"""Prepare the validated static build for GitHub Pages."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
if not (OUT / 'index.html').is_file():
    raise SystemExit('Run the production build and checks first')
redirects = json.loads((ROOT / 'content/redirects.json').read_text())
for rule in redirects:
    source, destination = rule['source'], rule['destination']
    if not source.startswith('/') or '..' in Path(source).parts:
        raise ValueError(f'Unsafe redirect source: {source}')
    target = OUT / source.lstrip('/') / 'index.html'
    if target.exists():
        raise ValueError(f'Redirect would replace a real page: {source}')
    target.parent.mkdir(parents=True, exist_ok=True)
    url = html.escape(destination, quote=True)
    target.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="robots" content="noindex,follow">'
        f'<meta http-equiv="refresh" content="0;url={url}">'
        f'<link rel="canonical" href="{url}"><title>Page moved · Sakkemoto</title>'
        f'</head><body><p>This page has moved. <a href="{url}">Continue to the page</a>.</p>'
        '</body></html>', encoding='utf-8')
(OUT / '.nojekyll').touch()
for name in ('_headers', '_redirects'):
    (OUT / name).unlink(missing_ok=True)
print(f'GitHub Pages ready: {len(redirects)} redirect pages; unknown URLs use 404.html')

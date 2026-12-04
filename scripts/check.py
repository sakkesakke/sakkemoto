#!/usr/bin/env python3
"""Validate the actual generated site and its migration-preview boundaries."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.assets = []
        self.ids = set()
        self.labels = set()
        self.inputs = []
        self.scripts = []
        self.headings = 0
        self.robots = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.add(a['id'])
        if tag == 'h1':
            self.headings += 1
        if tag == 'label':
            self.labels.add(a.get('for'))
        if tag == 'input':
            self.inputs.append(a.get('id'))
        if tag == 'a' and 'href' in a:
            self.links.append(a['href'])
        if tag in ['script', 'img'] and 'src' in a:
            self.assets.append(a['src'])
        if tag == 'script' and 'src' in a:
            self.scripts.append(a['src'])
        if tag == 'link' and a.get('rel') in ['stylesheet', 'icon']:
            self.assets.append(a['href'])
        if tag == 'meta' and a.get('name') == 'robots':
            self.robots = a.get('content')


pages = {}
for file in OUT.rglob('*.html'):
    page = Page()
    page.feed(file.read_text())
    pages[file] = page

errors = []
for file, page in pages.items():
    if page.headings != 1:
        errors.append(f'{file}: expected one h1, got {page.headings}')
    if page.robots != 'noindex,nofollow':
        errors.append(f'{file}: preview indexing protection missing')
    for field in page.inputs:
        if not field or field not in page.labels:
            errors.append(f'{file}: input missing a label: {field}')
    for src in page.scripts:
        if not src.startswith('/'):
            errors.append(f'{file}: remote script in preview: {src}')
    for url in page.assets + page.links:
        parts = urlsplit(url)
        if parts.scheme or parts.netloc:
            continue
        if parts.path.startswith('/'):
            target = OUT / unquote(parts.path.lstrip('/'))
        elif parts.path:
            target = file.parent / unquote(parts.path)
        else:
            target = file
        if target.is_dir():
            target = target / 'index.html'
        if not target.is_file():
            errors.append(f'{file}: missing local destination {url}')
        elif parts.fragment and target in pages and parts.fragment not in pages[target].ids:
            errors.append(f'{file}: missing anchor {url}')

if 'Disallow: /' not in (OUT/'robots.txt').read_text():
    errors.append('Preview robots.txt does not disallow indexing')
for element in ET.parse(OUT/'sitemap.xml').findall('.//{*}loc'):
    target = OUT/urlsplit(element.text).path.lstrip('/')/'index.html'
    if not target.is_file():
        errors.append(f'Missing sitemap destination {element.text}')
if list(OUT.rglob('*.json')) or (OUT/'source').exists():
    errors.append('Unexpected source/snapshot data in deploy output')
articles = json.loads((ROOT/'content/articles.json').read_text())
if len({a['id'] for a in articles}) != len(articles):
    errors.append('Duplicate article ID')
for a in articles:
    if len(a['sections']) < 3 or len(' '.join(p for _, p in a['sections']).split()) < 250:
        errors.append(f'Incomplete article {a["slug"]}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} HTML pages; links, assets, anchors, labels, sitemap, preview controls and source isolation')

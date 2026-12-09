#!/usr/bin/env python3
"""Validate the actual generated site and its migration-preview boundaries."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import html
import json
import re
import os
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
PRODUCTION = os.environ.get('SITE_MODE') == 'production'
ORIGIN = os.environ.get('SITE_ORIGIN', 'https://sakkemoto.com').rstrip('/')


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
        self.canonicals = []
        self.description = None
        self.in_title = False
        self.title = ''
        self.in_schema = False
        self.schema_text = ''
        self.schemas = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.add(a['id'])
        if tag == 'h1':
            self.headings += 1
        if tag == 'title':
            self.in_title = True
        if tag == 'script' and a.get('type') == 'application/ld+json':
            self.in_schema = True
            self.schema_text = ''
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonicals.append(a.get('href'))
        if tag == 'meta' and a.get('name') == 'description':
            self.description = a.get('content')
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

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_schema:
            self.schema_text += data

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        if tag == 'script' and self.in_schema:
            self.schemas.append(self.schema_text)
            self.in_schema = False


pages = {}
for file in OUT.rglob('*.html'):
    page = Page()
    page.feed(file.read_text())
    pages[file] = page

errors = []
titles = set()
if not pages or OUT/'index.html' not in pages:
    errors.append('Missing home page or empty build')
for file, page in pages.items():
    if page.headings != 1:
        errors.append(f'{file}: expected one h1, got {page.headings}')
    expected_robots = ('noindex,follow' if file.name == '404.html' else 'index,follow') if PRODUCTION else 'noindex,nofollow'
    if page.robots != expected_robots:
        errors.append(f'{file}: incorrect indexing mode')
    relative = file.relative_to(OUT).as_posix()
    route = '/' + (relative[:-10] if relative.endswith('index.html') else relative)
    if page.canonicals != [ORIGIN + route]:
        errors.append(f'{file}: missing, duplicate or incorrect canonical URL')
    if not page.title.strip() or page.title in titles:
        errors.append(f'{file}: empty or duplicate title')
    titles.add(page.title)
    if len(html.unescape(page.title)) > 60 and file.name != '404.html':
        errors.append(f'{file}: title longer than 60 characters ({len(html.unescape(page.title))})')
    if not page.description or not page.description.strip():
        errors.append(f'{file}: missing description')
    for data in page.schemas:
        try:
            schema = json.loads(data)
            if not isinstance(schema, dict) or schema.get('@context') != 'https://schema.org':
                raise ValueError('Schema context is missing')
        except (ValueError, TypeError):
            errors.append(f'{file}: invalid structured data')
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

robots = (OUT/'robots.txt').read_text()
headers = (OUT/'_headers').read_text()
if PRODUCTION:
    if 'Disallow: /' in robots or 'Sitemap: '+ORIGIN+'/sitemap.xml' not in robots or 'X-Robots-Tag: noindex' in headers:
        errors.append('Production indexing configuration is inconsistent')
elif 'Disallow: /' not in robots or 'X-Robots-Tag: noindex' not in headers:
    errors.append('Preview indexing protection is incomplete')
for element in ET.parse(OUT/'sitemap.xml').findall('.//{*}loc'):
    if not element.text.startswith(ORIGIN+'/'):
        errors.append(f'Incorrect sitemap origin {element.text}')
    target = OUT/urlsplit(element.text).path.lstrip('/')/'index.html'
    if not target.is_file():
        errors.append(f'Missing sitemap destination {element.text}')
if list(OUT.rglob('*.json')) or (OUT/'source').exists():
    errors.append('Unexpected source/snapshot data in deploy output')
articles = json.loads((ROOT/'content/articles.json').read_text())
if len({a['id'] for a in articles}) != len(articles):
    errors.append('Duplicate article ID')
if len({a['slug'] for a in articles}) != len(articles) or len({a['focusKeyphrase'] for a in articles}) != len(articles):
    errors.append('Duplicate article route or focus keyphrase')
for a in articles:
    if len(a['sections']) < 3 or len(' '.join(p for _, p in a['sections']).split()) < 250:
        errors.append(f'Incomplete article {a["slug"]}')
# Redirects must stay exact, terminate at a page and match both deploy formats.
redirects = json.loads((ROOT/'content/redirects.json').read_text())
sources = [r['source'] for r in redirects]
if len(sources) != len(set(sources)):
    errors.append('Duplicate redirect source')
expected_lines = []
for rule in redirects:
    source, destination = rule['source'], rule['destination']
    if not re.fullmatch(r'/(?:[a-z0-9-]+/)+', source) or not re.fullmatch(r'/(?:[a-z0-9-]+/)*[a-z0-9-]+(?:/|\.xml)', destination):
        errors.append(f'Unexpected non-exact redirect: {source}')
    if rule['status'] != 301 or destination in sources or source == destination:
        errors.append(f'Invalid status, chain or loop: {source}')
    destination_file = OUT/destination.lstrip('/')
    if destination.endswith('/'):
        destination_file = destination_file/'index.html'
    if not destination_file.is_file():
        errors.append(f'Missing redirect destination: {destination}')
    if (OUT/source.lstrip('/')/'index.html').exists():
        errors.append(f'Redirect shadows a retained page: {source}')
    expected_lines.append(f'{source} {destination} 301')
if (OUT/'_redirects').read_text().splitlines() != expected_lines:
    errors.append('Portable redirects differ from reviewed mappings')
blueprint = (ROOT/'render.yaml').read_text()
blueprint_pairs = re.findall(r'      - type: redirect\n        source: (\S+)\n        destination: (\S+)', blueprint)
if blueprint_pairs != [(r['source'], r['destination']) for r in redirects]:
    errors.append('Render routes differ from reviewed mappings')

feed_items = ET.parse(OUT/'feed.xml').findall('./channel/item')
if len(feed_items) != len(articles):
    errors.append('RSS feed does not match article collection')
if {item.findtext('guid') for item in feed_items} != {a['originalGuid'] for a in articles}:
    errors.append('RSS identities differ from verified WordPress GUIDs')
for item in feed_items:
    if item.findtext('link') not in {ORIGIN+'/'+a['slug']+'/' for a in articles} or item.find('guid').get('isPermaLink') != 'false' or not item.findtext('pubDate'):
        errors.append('Incomplete RSS entry')

collections = json.loads((ROOT/'content/collections.json').read_text())
if len({c['path'] for c in collections}) != len(collections):
    errors.append('Duplicate collection path')
for collection in collections:
    if not collection['path'].startswith('/category/') or collection['path'] in sources:
        errors.append('Collection path conflicts with migration mapping')
    if len(collection['articleIds']) != len(set(collection['articleIds'])) or len(collection['articleIds']) < 2:
        errors.append('Empty or duplicate collection selection')
    if not set(collection['articleIds']).issubset({a['id'] for a in articles}):
        errors.append('Collection references missing article')

if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} HTML pages; mode={"production" if PRODUCTION else "preview"}; links, assets, labels, metadata, JSON-LD, sitemap, indexing, redirects and source isolation')



from release_audit import audit
audit(ROOT, OUT)

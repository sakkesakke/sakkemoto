#!/usr/bin/env python3
"""Audit generated metadata and crawl paths; export the actual 52-page keyword map."""
import csv, json, re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from build import ARTICLES, TOPIC_BY_NAME, related_articles, PLANNING_TOOLS, MONEY_TOOLS

ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.meta={}; self.links=[]; self.ids=set(); self.title=''; self.text=''; self.in_title=False; self.schemas=[]; self.schema=None; self.headings=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='meta': self.meta[a.get('name',a.get('property',''))]=a.get('content','')
        if tag=='a': self.links.append(a.get('href',''))
        if tag=='title': self.in_title=True
        if tag=='script' and a.get('type')=='application/ld+json': self.schema=''
        if re.fullmatch('h[1-6]',tag): self.headings.append(int(tag[1]))
    def handle_data(self,data):
        self.text+=' '+data
        if self.in_title:self.title+=data
        if self.schema is not None:self.schema+=data
    def handle_endtag(self,tag):
        if tag=='title':self.in_title=False
        if tag=='script' and self.schema is not None:self.schemas.append(json.loads(self.schema));self.schema=None

pages={}
for f in (ROOT/'dist').rglob('*.html'):
    if f.name=='404.html':continue
    p=Page();p.feed(f.read_text());pages['/'+f.relative_to(ROOT/'dist').as_posix().removesuffix('index.html')]=p
incoming=Counter()
for p in pages.values():
    for url in set(p.links):
        u=urlsplit(url)
        if not u.scheme and u.path in pages:incoming[u.path]+=1
expected_pages=26+len(ARTICLES)+len(PLANNING_TOOLS)+len(MONEY_TOOLS)  # 25 hub, info and tool-index pages, plus the client question builder
assert len(pages)==expected_pages
assert len({p.meta['description'] for p in pages.values()})==expected_pages
for route,p in pages.items():
    assert p.meta['og:image'].endswith('/assets/social.png'),route
    assert p.meta['twitter:card']=='summary_large_image',route
    assert incoming[route]>0,('Orphan page',route)
    assert all(b<=a+1 for a,b in zip(p.headings,p.headings[1:])),('Skipped heading level',route)
rows=[]
assert len({a['focusKeyphrase'].lower() for a in ARTICLES})==len(ARTICLES)
for a in ARTICLES:
    route='/'+a['slug']+'/';p=pages[route]
    types={x.get('@type') for x in p.schemas}
    assert {'BlogPosting','BreadcrumbList'}<=types,route
    schema=next(x for x in p.schemas if x.get('@type')=='BlogPosting')
    assert schema['datePublished']==a['originalDate'],route
    assert p.meta['og:type']=='article',route
    rows.append({'url':'https://sakkemoto.com'+route,'topic':a['category'],'focus_keyphrase':a['focusKeyphrase'],'search_intent':'Practical informational guide','seo_title':p.title,'heading':a['title'],'meta_description':p.meta['description'],'hub':'https://sakkemoto.com/'+TOPIC_BY_NAME[a['category']]['slug']+'/','related_guides':' | '.join('https://sakkemoto.com/'+b['slug']+'/' for b in related_articles(a)),'incoming_internal_pages':incoming[route],'contextual_links':' | '.join((x['path'] if x['path'].startswith('http') else 'https://sakkemoto.com'+x['path']) for x in a.get('sectionLinks',[])),'search_volume':'Not measured','search_console_clicks':'Not connected / not verified'})
target=ROOT/'migration/seo-keywords-52.csv'
with target.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n");w.writeheader();w.writerows(rows)
print(f'PASS: {expected_pages} unique descriptions, social metadata, heading hierarchy and no orphan pages; {len(ARTICLES)} unique keyword targets, article and breadcrumb schemas, original publication dates.')
print('Keyword map:',target.relative_to(ROOT))

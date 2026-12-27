#!/usr/bin/env python3
"""Build portable static pages. Python standard library; no package installation."""
import datetime as dt
from email.utils import format_datetime
import html
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import xml.etree.ElementTree as ET
from planning_pages import TOOLS as PLANNING_TOOLS, tool_cards, build_pages
import money_pages
from money_pages import TOOLS as MONEY_TOOLS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
ORIGIN = os.environ.get('SITE_ORIGIN', 'https://sakkemoto.com').rstrip('/')
PRODUCTION = os.environ.get('SITE_MODE') == 'production'
ARTICLES = json.loads((ROOT / 'content/articles.json').read_text())
TOPICS = json.loads((ROOT / 'content/topics.json').read_text())
REDIRECTS = json.loads((ROOT / 'content/redirects.json').read_text())
COLLECTIONS = json.loads((ROOT / 'content/collections.json').read_text())
PUBLISHER = json.loads((ROOT / 'content/publisher.json').read_text())
ADSENSE = json.loads((ROOT / 'content/adsense.json').read_text())
if ADSENSE.get('mode') != 'verification-only' or not re.fullmatch(r'pub-[0-9]{16}', ADSENSE.get('publisherId', '')):
    raise ValueError('Expected a real AdSense publisher ID in verification-only mode')
ADSENSE_META = ('<meta name="google-adsense-account" content="ca-'+ADSENSE['publisherId']+'">') if PRODUCTION else ''
TOPIC_BY_NAME = {topic['name']: topic for topic in TOPICS}
H = html.escape
TODAY = '2026-12-04'
THEME_SCRIPT = "<script>(function(){var t;try{t=localStorage.getItem('sakkemoto-theme')}catch(e){}document.documentElement.dataset.theme=t==='dark'||t==='light'?t:(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')})()</script>"
THEME_BUTTON = '<button class="theme-toggle" type="button" data-theme-toggle aria-label="Switch to dark mode" title="Light or dark mode"><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></button>'
ASSET_VERSION = hashlib.sha256((ROOT/'assets/style.css').read_bytes()+(ROOT/'assets/app.js').read_bytes()).hexdigest()[:12]


def write(path, content):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')


def link(slug):
    return f'/{slug}/'


def mark():
    return '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="currentColor" d="M38 6H21a11 11 0 0 0 0 22h6a3 3 0 0 1 0 6H10l4 8h13a11 11 0 0 0 0-22h-6a3 3 0 0 1 0-6h13z"/></svg>'


def author_byline(dates):
    """Byline row (mark, author, dates, print button) with the author bio below it."""
    author = (PUBLISHER.get('authors') or [{}])[0]
    name = H(author.get('name', 'Sakkemoto editorial'))
    role = f' · {H(author["role"])}' if author.get('role') else ''
    bio = f'<p class="author-bio">{H(author["bio"])}</p>' if author.get('bio') else ''
    return f'<div class="byline"><span class="author-mark">S</span><span><strong>{name}</strong>{role}<br><span class="muted">{dates}</span></span><button type="button" class="print-button" data-print>Print guide</button></div>{bio}'


def shell(title, description, body, path='/', active='', social_type='website'):
    body = body.replace('info@sakkemoto.com', H(PUBLISHER['contactEmail'], quote=True))
    nav = ''.join(f'<a href="{url}"'+(' aria-current="page"' if key == active else '')+f'>{label}</a>' for key, url, label in [('guides', '/guides/', 'Guides'), ('tools', '/tools/', 'Free tools'), ('offer', '/quicktools-client-intake-setup/', 'For businesses'), ('about', '/about/', 'Our story')])
    robots = 'index,follow' if PRODUCTION else 'noindex,nofollow'
    canonical = ORIGIN + path
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">{ADSENSE_META}<meta name="viewport" content="width=device-width,initial-scale=1">{THEME_SCRIPT}
<title>{H(title)} · Sakkemoto</title><meta name="description" content="{H(description, quote=True)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{H(canonical, quote=True)}"><link rel="alternate" type="application/rss+xml" title="Sakkemoto guides" href="/feed.xml"><meta property="og:title" content="{H(title, quote=True)}"><meta property="og:description" content="{H(description, quote=True)}"><meta property="og:type" content="{social_type}"><meta property="og:site_name" content="Sakkemoto"><meta property="og:url" content="{H(canonical, quote=True)}"><meta property="og:image" content="{H(ORIGIN)}/assets/social.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="600"><meta property="og:image:alt" content="Sakkemoto — make room for what comes next"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{H(title, quote=True)}"><meta name="twitter:description" content="{H(description, quote=True)}"><meta name="twitter:image" content="{H(ORIGIN)}/assets/social.png"><meta name="theme-color" content="#143e34">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css?v={ASSET_VERSION}"><script src="/assets/app.js?v={ASSET_VERSION}" defer></script></head>
<body><a href="#main" class="skip">Skip to content</a>
<header class="site-header"><div class="wrap header-inner"><a class="brand" href="/" aria-label="Sakkemoto home">{mark()}<span>sakkemoto<span class="brand-dot">.</span></span></a><nav aria-label="Main navigation">{nav}</nav><div class="header-tools"><a class="search-link" href="/guides/#search" aria-label="Find a guide"><svg width="19" height="19" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 5 5" stroke="currentColor" stroke-width="1.8"/></svg><span>Find a guide</span></a>{THEME_BUTTON}</div></div></header>
<main id="main">{body}</main>
<footer class="site-footer"><div class="wrap"><div class="footer-top"><div><a class="brand" href="/">{mark()}<span>sakkemoto.</span></a><p>A clearer head.<br>A more considered next step.</p></div><div class="footer-links"><div><strong>Explore</strong><a href="/guides/">All guides</a><a href="/topics/">Topic collections</a><a href="/tools/">Free tools</a><a href="/free-e-books/">Free workbooks</a><a href="/feed.xml">RSS feed</a><a href="/about/">Our story</a></div><div><strong>The details</strong><a href="/editorial-policy/">Editorial approach</a><a href="/advertising/">Advertising &amp; links</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy</a><a href="/cookie-policy/">Cookies</a><a href="/terms-of-service/">Terms</a><a href="/disclaimer/">Disclaimer</a></div></div></div><div class="footer-bottom"><span>© 2026 Sakkemoto. Established 2021.</span><span>General education. Your circumstances matter.</span></div></div></footer>
</body></html>'''


def page_schema(page_type, name, path, description, crumbs=(), items=None):
    """JSON-LD for hubs and info pages; links to the WebSite and Organization on the homepage."""
    node = {'@type': page_type, '@id': ORIGIN+path+'#webpage', 'url': ORIGIN+path, 'name': name, 'description': description, 'inLanguage': 'en',
            'isPartOf': {'@id': ORIGIN+'/#website'}, 'publisher': {'@id': ORIGIN+'/#publisher'}}
    if items:
        node['mainEntity'] = {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i+1, 'url': ORIGIN+url, 'name': label} for i, (url, label) in enumerate(items)]}
    trail = [('Home', '/')] + list(crumbs) + [(name, path)]
    breadcrumbs = {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i+1, 'name': label, 'item': ORIGIN+url} for i, (label, url) in enumerate(trail)]}
    return '<script type="application/ld+json">'+json.dumps({'@context': 'https://schema.org', '@graph': [node, breadcrumbs]}).replace('<', '\\u003c')+'</script>'


def with_schema(page, schema):
    return page.replace('</head>', schema+'</head>', 1)


def card(article, featured=False, heading_level=3):
    words = len(' '.join(p for _, p in article['sections']).split())
    minutes = max(2, round(words / 200))
    return f'''<article class="guide-card{' featured-card' if featured else ''}"><a href="{link(article['slug'])}" class="card-art art-{article['art']}" tabindex="-1" aria-hidden="true"><img src="/assets/{article['art']}.svg" alt="" width="640" height="400" loading="lazy"></a><div class="card-copy"><div class="card-meta"><span>{H(article['category'])}</span><span>{minutes} min read</span></div><h{heading_level}><a href="{link(article['slug'])}">{H(article['title'])}</a></h{heading_level}><p>{H(article['description'])}</p><a class="text-link" href="{link(article['slug'])}" aria-label="Read: {H(article['title'], quote=True)}">Read the guide</a></div></article>'''


def homepage():
    template = (ROOT / 'content/landing.html').read_text()
    robots = 'index,follow' if PRODUCTION else 'noindex,nofollow'
    write('index.html', template.replace('{{ROBOTS}}', robots).replace('{{ORIGIN}}', H(ORIGIN, quote=True)).replace('</head>', ADSENSE_META+'</head>'))


def guide_index():
    # All cards rendered server-side (visible without JS)
    # JS progressively enhances with filtering
    cards = ''.join(f'<div class="filter-card" data-category="{H(a["category"])}" data-search="{H((a["title"]+" "+a["description"]).lower(), quote=True)}">{card(a, heading_level=2)}</div>' for a in ARTICLES)
    filters = ''.join(f'<button type="button" data-filter="{x}" aria-pressed="{str(x == "All").lower()}">{x}</button>' for x in ['All', 'Money essentials', 'Online business', 'Work smarter'])
    body = f'''<section class="wrap page-intro"><p class="eyebrow">THE READING ROOM</p><h1>Practical guides for<br><em>money, business and focus.</em></h1><p>Choose a topic. Follow your curiosity. Leave with something you can use.</p><a class="text-link" href="/topics/">Browse focused topic collections</a></section><section class="wrap guide-library section-tight"><form id="search" role="search"><label for="guide-search">Search the guides</label><div class="search-field"><input type="search" id="guide-search" placeholder="Try budget, business or focus…" autocomplete="off"><button type="submit" class="button">Search</button></div></form><div class="filter-bar" role="group" aria-label="Filter guides by topic">{filters}</div><p id="result-count" class="muted" role="status">{len(ARTICLES)} guides</p><div class="card-grid">{cards}</div><div id="no-results" class="empty-state" hidden><h2>No guide matches that search.</h2><p>Try a shorter phrase or choose another topic.</p><button type="button" id="clear-search" class="button">Show all guides</button></div></section><noscript><p class="noscript-notice">Guide filtering requires JavaScript. All {len(ARTICLES)} guides are shown above.</p></noscript>'''
    description = 'Browse practical Sakkemoto guides by topic, or search for a useful next step.'
    schema = page_schema('CollectionPage', 'Guides for money, business and focused work', '/guides/', description, items=[(link(a['slug']), a['title']) for a in ARTICLES])
    write('guides/index.html', with_schema(shell('Guides for money, business and focused work', description, body, '/guides/', 'guides'), schema))


def topic_pages():
    for topic in TOPICS:
        items = [a for a in ARTICLES if a['category'] == topic['name']]
        route = '/' + topic['slug'] + '/'
        steps = ''.join(f'<section><h2>{H(title)}</h2><p>{H(text)}</p></section>' for title, text in topic['steps'])
        cards = ''.join(card(a) for a in items)
        body = f'<section class="wrap page-intro"><p class="eyebrow">{H(topic["name"])}</p><h1>{H(topic["title"])}</h1><p>{H(topic["description"])}</p></section><div class="wrap topic-overview"><p>{H(topic["intro"])}</p><div class="topic-steps">{steps}</div><p>{H(topic["tool"])}</p><a class="text-link" href="/tools/">Explore the free tools</a></div><section class="wrap section"><div class="section-heading"><h2>Choose a useful next step.</h2><a class="text-link" href="/guides/">All guides</a></div><div class="card-grid">{cards}</div></section>'
        schema = {'@context':'https://schema.org','@type':'CollectionPage','name':topic['title'],'description':topic['description'],'url':ORIGIN+route,'mainEntity':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'url':ORIGIN+link(a['slug']),'name':a['title']} for i,a in enumerate(items)]}}
        page = shell(topic['title'],topic['description'],body,route,'guides').replace('</head>','<script type="application/ld+json">'+json.dumps(schema).replace('<','\\u003c')+'</script></head>')
        write(topic['slug']+'/index.html',page)


def collection_pages():
    by_id = {a['id']: a for a in ARTICLES}
    entries = []
    for collection in COLLECTIONS:
        route = collection['path']
        items = [by_id[id] for id in collection['articleIds']]
        steps = ''.join(f'<section><h2>{H(title)}</h2><p>{H(text)}</p></section>' for title, text in collection['steps'])
        body = f'<section class="wrap page-intro"><p class="eyebrow">A FOCUSED READING ROUTE</p><h1>{H(collection["title"])}</h1><p>{H(collection["description"])}</p></section><div class="wrap topic-overview"><p>{H(collection["intro"])}</p><div class="topic-steps">{steps}</div></div><section class="wrap section"><div class="section-heading"><h2>Choose a useful starting point.</h2><a class="text-link" href="/topics/">All topic collections</a></div><div class="card-grid">{''.join(card(a) for a in items)}</div></section>'
        schema = page_schema('CollectionPage', collection['title'], route, collection['description'], [('Topic collections', '/topics/')], [(link(a['slug']), a['title']) for a in items])
        write(route.strip('/')+'/index.html', with_schema(shell(collection.get('seoTitle', collection['title']), collection['description'], body, route, 'guides'), schema))
        entries.append(f'<article class="guide-card"><div class="card-copy"><p class="eyebrow">{len(items)} GUIDES</p><h2><a href="{H(route, quote=True)}">{H(collection["title"])}</a></h2><p>{H(collection["description"])}</p><a class="text-link" href="{H(route, quote=True)}">Explore the collection</a></div></article>')
    body = '<section class="wrap page-intro"><p class="eyebrow">FOLLOW ONE QUESTION</p><h1>A more focused<br><em>reading route.</em></h1><p>Curated collections connect related guides around one practical subject.</p></section><section class="wrap section-tight"><div class="card-grid">'+''.join(entries)+'</div></section>'
    description = 'Browse focused collections on publishing, marketing, independent work and practical AI use.'
    schema = page_schema('CollectionPage', 'Topic collections for practical decisions', '/topics/', description, items=[(c['path'], c['title']) for c in COLLECTIONS])
    write('topics/index.html', with_schema(shell('Topic collections for practical decisions', description, body, '/topics/', 'guides'), schema))


def related_articles(article):
    preferred = {
      36747:[29641,30555,29496],30458:[44768,30419,63553],46597:[28612,38828,6737],63553:[44768,30419,30458],28610:[26973,38886,36747],29491:[29496,29641,38831],
      44768:[30419,63553,30458],30419:[44768,63553,30458],
      29496:[29491,46597,38828],29641:[36747,30555,38886],30427:[36747,29496,38863],26973:[28610,38886,36747],30555:[36747,29641,26973],
      38886:[38863,29641,36747],38831:[38828,29491,6737],38863:[38886,36747,30427],28612:[46597,38828,6737],38828:[29496,46597,38831],42135:[30427,38828,6737],6737:[46597,38828,42135]
    }
    preferred.update({
      41642:[41647,44780,44768],41627:[30458,26564,63656],26564:[41627,63656,42716],38891:[41647,44780,44762],41647:[38891,41642,44768],63645:[30419,44768,30458],
      42716:[44768,30419,26564],41249:[44782,30419,44768],42790:[30419,63645,42748],44762:[44765,63656,44768],44780:[41642,41647,38891],63656:[26564,41627,44762],
      41612:[36747,44756,46597],36304:[28610,3435,4091],3435:[36304,2538,4091],38168:[38886,26973,30555],42597:[27135,36469,29496],42748:[29491,36747,42790],
      42709:[42794,42739,29496],42794:[42709,42739,44756],44756:[41612,42794,29641],31675:[3435,38168,42135],
      41261:[43018,27135,42790],27135:[41197,36469,42597],36469:[27135,42597,43018],43018:[41261,46597,27135],42739:[42794,44774,42709],44774:[42135,42739,62921]
    })
    preferred.update({4091:[18,3435,42748],18:[62921,36747,4091],62921:[44774,42135,46597],2538:[31675,3435,38168]})
    preferred.update({70002:[70005,42790,36747],70003:[70004,30458,63645],70004:[70006,38891,44780],70005:[70002,29496,36747],70006:[44768,70004,70003], 44765:[38891,26564,44768], 41197:[27135,36469,42790], 44782:[41249,70004,44765], 70007:[70002,70005,30427]})
    by_id = {a['id']:a for a in ARTICLES}
    ids = preferred.get(article['id'],[a['id'] for a in ARTICLES if a['category']==article['category'] and a['id']!=article['id']][:3])
    return [by_id[id] for id in ids if id in by_id]


FIT_CHECK_MAIL = 'mailto:info@sakkemoto.com?subject=QuickTools%20free%20fit%20check&amp;body=Hi%20Said%2C%0A%0AMy%20business%3A%0ACountry%3A%0ADetails%20clients%20often%20forget%3A%0AHow%20I%20handle%20it%20today%3A%0A%0APlease%20reply%20about%20this%20request%20only.%0A'
OFFER_ID = 70007
# Guides and tools read by people who deal with clients.
PROMO_IDS = {36747, 41612, 29496, 29491, 42709, 30427, 70002, 70005}


def offer_box():
    """Price, contents and one action at the top of the commercial page."""
    return f'''<div class="offer-box"><p class="eyebrow">OUR OWN PRODUCT · COMMERCIAL</p><p class="offer-price"><strong>€149</strong> <span>once, no subscription in this offer</span></p><ul><li>One short intake form with your own questions</li><li>One test together with made-up details</li><li>One walkthrough of the answers</li></ul><p><a class="button" href="{FIT_CHECK_MAIL}">Ask for a free fit check</a></p><p class="offer-small">No email app? Write to <strong>info@sakkemoto.com</strong> with your business, country and the details clients often forget. Asking is free and is not an order. Any taxes are stated in your written quote. For businesses outside Morocco. Offered by Said Amghar, who also runs Sakkemoto.</p></div>'''


def offer_promo():
    return f'''<aside class="takeaway" aria-label="Own-product advertisement"><span class="eyebrow">OUR OWN PRODUCT · COMMERCIAL</span><h2>Clients forget to tell you the basics?</h2><p>Said Amghar, who runs Sakkemoto, sets up a short intake form with your own questions: €149 once. The first check is free, and he will tell you if you do not need it.</p><p><a class="button" href="/quicktools-client-intake-setup/">See what you get</a></p></aside>'''


def data_table(table):
    head = ''.join(f'<th scope="col">{H(x)}</th>' for x in table['head'])
    rows = ''.join('<tr>'+''.join(f'<td data-label="{H(table["head"][i], quote=True)}">{H(x)}</td>' for i, x in enumerate(row))+'</tr>' for row in table['rows'])
    return f'<table class="guide-table"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'


def article_page(a):
    topic = TOPIC_BY_NAME[a['category']]
    breadcrumb = f'<div class="breadcrumb"><a href="/guides/">All guides</a> / <a href="/{topic["slug"]}/">{H(a["category"])}</a></div>'
    toc = ''.join(f'<a href="#section-{i}">{H(title)}</a>' for i, (title, _) in enumerate(a['sections']))
    contextual = {}
    for item in a.get('sectionLinks', []):
        contextual.setdefault(item['section'], []).append(f'<p>{H(item["before"])}<a href="{H(item["path"], quote=True)}">{H(item["text"])}</a>{H(item["after"])}</p>')
    sections = ''.join(f'<section id="section-{i}"><h2>{H(title)}</h2><p>{H(text)}</p>{data_table(a["table"]) if a.get("table", {}).get("section") == i else ""}{"".join(contextual.get(i, []))}</section>' for i, (title, text) in enumerate(a['sections']))
    modified = a.get('modifiedDate', TODAY)
    revised = dt.date.fromisoformat(modified).strftime('%-d %B %Y')
    refs = ''.join(f'<li><a href="{H(url, quote=True)}" rel="noopener noreferrer">{H(title)}</a></li>' for title, url in a['sources'])
    sources = f'<section class="article-sources"><h2>Further reading</h2><ul>{refs}</ul><p>External resources are provided for context. Availability and information may change.</p></section>' if refs else ''
    # Author byline from publisher.json
    byline_html = author_byline(f"Revised {revised} · First published {dt.date.fromisoformat(a['originalDate']).strftime('%-d %B %Y')}")
    promo = offer_promo() if a['id'] in PROMO_IDS else ''
    is_offer = a['id'] == OFFER_ID
    top = offer_box() if is_offer else f'<img class="article-cover" src="/assets/{a["art"]}.svg" alt="" width="640" height="400">'
    if is_offer:
        promo = f'<p><a class="button" href="{FIT_CHECK_MAIL}">Ask for a free fit check</a></p>'
    body = f'''<header class="wrap article-heading">{breadcrumb}<h1>{H(a['title'])}</h1><p class="article-deck">{H(a['description'])}</p>{'' if is_offer else byline_html}</header><div class="wrap article-layout"><aside class="article-toc{' offer-toc' if is_offer else ''}" aria-label="In this guide"><p class="eyebrow">IN THIS GUIDE</p>{toc}<a class="toc-tools" href="/tools/">Explore the free tools</a></aside><article class="article-body">{top}{sections}<div class="takeaway"><span class="eyebrow">YOUR NEXT SMALL STEP</span><p>{H(a['takeaway'])}</p></div>{promo}{sources}<p class="article-note">This guide is general educational material. Examples are illustrative and do not promise results.</p></article></div><section class="wrap section"><div class="section-heading"><h2>Keep exploring.</h2><a class="text-link" href="/guides/">All guides</a></div><div class="related-links">{''.join(f'<a href="{link(b["slug"])}">{H(b["title"])}</a>' for b in related_articles(a))}</div></section>'''
    schema = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': a['title'], 'description': a['description'], 'datePublished': a['originalDate'], 'dateModified': modified, 'inLanguage': 'en', 'image': ORIGIN+'/assets/social.png', 'author': {'@type': 'Organization', 'name': 'Sakkemoto editorial', 'url': ORIGIN+'/editorial-policy/'}, 'publisher': {'@type': 'Organization', 'name': 'Sakkemoto', 'url': ORIGIN+'/', 'logo': {'@type':'ImageObject', 'url': ORIGIN+'/assets/logo.svg'}}, 'mainEntityOfPage': ORIGIN + link(a['slug'])}
    breadcrumbs = {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Guides','item':ORIGIN+'/guides/'},{'@type':'ListItem','position':2,'name':a['category'],'item':ORIGIN+'/'+topic['slug']+'/'},{'@type':'ListItem','position':3,'name':a['title'],'item':ORIGIN+link(a['slug'])}]}
    page = shell(a.get('seoTitle', a['title']), a['description'], body, link(a['slug']), 'offer' if is_offer else 'guides', social_type='article').replace('</head>', '<script type="application/ld+json">'+json.dumps(schema).replace('<', '\\u003c')+'</script><script type="application/ld+json">'+json.dumps(breadcrumbs).replace('<', '\\u003c')+'</script></head>')
    write(a['slug']+'/index.html', page)


def tools_page():
    body = '''<section class="wrap page-intro"><p class="eyebrow">A LITTLE CLARITY, ON THE HOUSE</p><h1>Plan your monthly budget.<br><em>See the numbers clearly.</em></h1><p>Simple tools for a considered plan. No sign-up, no stored figures.</p></section><section class="wrap tools-layout" id="budget-planner"><div class="tool-panel"><div class="tool-title"><span class="eyebrow">YOUR MONTH AT A GLANCE</span><h2>Budget planner</h2><p>Use the same currency and monthly period for every figure.</p></div><form id="budget-form"><label for="income">Monthly income</label><div class="number-field"><input id="income" name="income" type="number" min="0" max="1000000000000" step="0.01" inputmode="decimal" value="2400" required></div><div class="input-pair"><div><label for="essentials">Essential costs</label><input id="essentials" name="essentials" type="number" min="0" max="1000000000000" step="0.01" inputmode="decimal" value="1450" required></div><div><label for="flexible">Flexible costs</label><input id="flexible" name="flexible" type="number" min="0" max="1000000000000" step="0.01" inputmode="decimal" value="450" required></div></div><label for="savings">Planned savings</label><input id="savings" name="savings" type="number" min="0" max="1000000000000" step="0.01" inputmode="decimal" value="300" required><div class="form-actions"><button class="button" type="submit">Update my plan</button><button class="quiet-button" type="button" id="budget-clear">Clear figures</button></div><div class="budget-result" role="status" aria-live="polite"><span id="balance-label">Room in this plan</span><output id="balance">200.00</output><p id="balance-note">Illustrative starting figures. Change them to explore your own plan.</p></div><button class="text-link quiet-button" type="button" id="budget-download">Download this plan as CSV</button></form></div><aside class="tools-aside"><div class="advice-card"><span class="eyebrow">A PLAN, NOT A VERDICT</span><h2>Start with what<br>you know.</h2><p>Include bills and day-to-day costs. Label estimates. A negative result shows a gap in the entered figures; it does not assess your circumstances.</p><a class="text-link" href="/financial-freedom-habits/">Build a money-review habit</a></div><p class="privacy-note">These tools calculate in your browser. Entries are not saved or sent by the tools. Closing or refreshing clears your changes. A downloaded file contains the figures you chose.</p><a class="download-link" href="/downloads/monthly-budget.csv" download>Download a blank budget template</a><p><a href="/free-e-books/">Explore the printable workbooks</a></p></aside></section><section class="wrap section"><div class="savings-panel" id="savings-milestone"><div><p class="eyebrow">ONE MILESTONE AT A TIME</p><h2>Savings<br><em>milestone planner.</em></h2><p>Calculate how much remains and the number of contributions needed. No interest or investment return is assumed.</p><a class="text-link" href="/emergency-fund-importance-start/">Read the emergency fund guide</a></div><form id="milestone-form"><div class="input-pair"><div><label for="target">Target amount</label><input id="target" type="number" min="0" max="1000000000000" step="0.01" value="300" required></div><div><label for="saved">Already saved</label><input id="saved" type="number" min="0" max="1000000000000" step="0.01" value="0" required></div></div><label for="contribution">Amount per contribution</label><input id="contribution" type="number" min="0.01" max="1000000000000" step="0.01" value="25" required><button class="button" type="submit">Calculate contributions</button><p id="milestone-result" class="milestone-result" role="status" aria-live="polite">300.00 remaining · 12 contributions of 25.00</p></form></div></section>'''
    body = body.replace('<section class="wrap tools-layout"', money_pages.tool_cards()+tool_cards()+'<section class="wrap tools-layout"', 1)
    body = body.replace('<section class="wrap tools-layout"', "<section class=\"wrap section\" aria-labelledby=\"client-workflow-resources\"><div class=\"section-heading\"><div><p class=\"eyebrow\">FREE RESOURCES FROM OUR OWN PRODUCT</p><h2 id=\"client-workflow-resources\">Prepare your next client enquiry.</h2></div><a class=\"text-link\" href=\"/free-e-books/#client-workflow-resources\">Browse resources by language</a></div><div class=\"card-grid\"><article class=\"guide-card tool-card\"><div class=\"card-copy\"><h3><a href=\"https://sakkesakke.github.io/quicktools-web/intake-templates/\">Six client intake templates</a></h3><p>Four practical questions per example, for adult workshops, commercial photography, events, studio hire and creative work. Five languages are available. Copy the questions into your existing workflow; no account needed for the templates.</p><a class=\"text-link\" href=\"https://sakkesakke.github.io/quicktools-web/intake-templates/\">Explore the free templates</a><p><a class=\"text-link\" href=\"https://sakkesakke.github.io/quicktools-web/intake-templates/#intake-rehearsal\">Compare five fictional workshop enquiries</a> (English, with an offline checklist). Try your current process first and keep it if it works.</p></div></article><article class=\"guide-card tool-card\"><div class=\"card-copy\"><h3><a href=\"https://sakkesakke.github.io/quicktools-web/gift-vouchers/#voucher-test\">Five-case voucher checklist</a></h3><p>Rehearse single-use voucher status checks with made-up cases. Keep payments and bookings in your existing system. No actual vouchers are issued or redeemed.</p><a class=\"text-link\" href=\"https://sakkesakke.github.io/quicktools-web/gift-vouchers/#voucher-test\">Try the free rehearsal</a></div></article></div><p>These resources are from QuickTools, created and operated by Said Amghar, who also runs Sakkemoto. They are free to access without buying the separate, optional setup service. <a href=\"/quicktools-client-intake-setup/\">Commercial offer and limits</a> (businesses outside Morocco only).</p></section>"+'<section class="wrap tools-layout"', 1)
    body = body.replace('Plan your monthly budget.<br><em>See the numbers clearly.</em>', 'Make a clearer plan.<br><em>For your money and your work.</em>').replace('Simple tools for a considered plan. No sign-up, no stored figures.', 'Nine free tools: price your work, check your subscriptions, plan debt repayments, make an invoice, plan projects and your week, or explore a monthly budget. No sign-up.')
    title, description = 'Free Money, Freelance and Planning Tools', 'Calculate a freelance rate, check subscription costs, compare debt payoff methods, make an invoice, plan projects or a monthly budget. Free, no account.'
    write('tools/index.html', with_schema(shell(title, description, body, '/tools/', 'tools'), page_schema('CollectionPage', title, '/tools/', description)))


INFO_PAGE_TYPES = {'about': 'AboutPage', 'contact': 'ContactPage', 'free-e-books': 'CollectionPage'}


def info_page(slug, eyebrow, title, intro, sections, seo_title=None):
    resource_ids = {'A clearer money plan':'money-workbook', 'A small offer worth testing':'small-offer-workbook', 'Client workflow resources from QuickTools':'client-workflow-resources'} if slug == 'free-e-books' else {}
    content = ''.join(f'<section'+(f' id="{resource_ids[heading]}"' if heading in resource_ids else '')+f'><h2>{H(heading)}</h2>{text}</section>' for heading, text in sections)
    body = f'<section class="wrap page-intro"><p class="eyebrow">{H(eyebrow)}</p><h1>{H(title)}</h1><p>{H(intro)}</p></section><article class="wrap info-content">{content}</article>'
    schema = page_schema(INFO_PAGE_TYPES.get(slug, 'WebPage'), title, link(slug), intro)
    write(slug+'/index.html', with_schema(shell(seo_title or title, intro, body, link(slug), 'about' if slug == 'about' else ''), schema))


def resources_page():
    info_page('free-e-books', 'FREE TO PRINT AND USE', 'Free Budget Templates and Business Planning Worksheets', 'Printable workbooks and a budget spreadsheet for a clearer monthly plan or a small business experiment. Free downloads, no email required.', [
        ('A clearer money plan', '<p>A three-page printable workbook covering a monthly budget, payment timing and a savings milestone. Worked examples show the assumptions; blank tables leave room for your own notes.</p><p><a class="button" href="/downloads/clearer-money-plan.pdf" download>Download the money workbook (PDF)</a></p>'),
        ('A small offer worth testing', '<p>A three-page printable workbook to define a deliverable, estimate time and costs, and record what a limited trial teaches you. Fictional examples are clearly labelled.</p><p><a class="button" href="/downloads/small-offer-workbook.pdf" download>Download the small-offer workbook (PDF)</a></p>'),
        ('Client workflow resources from QuickTools', "<p>QuickTools is created and operated by Said Amghar, who also operates Sakkemoto. These free resources from our own product can be used with your current workflow; no registration or purchase is required to access them. Use only fictional examples when testing.</p><p>Six copyable, four-question adult business enquiry templates in each language:</p><ul><li><a href=\"https://sakkesakke.github.io/quicktools-web/intake-templates/\" lang=\"en\" hreflang=\"en\">English</a></li><li><a href=\"https://sakkesakke.github.io/quicktools-web/klantintake-sjablonen/\" lang=\"nl\" hreflang=\"nl\">Nederlands</a></li><li><a href=\"https://sakkesakke.github.io/quicktools-web/modeles-demandes-clients/\" lang=\"fr\" hreflang=\"fr\">Français</a></li><li><a href=\"https://sakkesakke.github.io/quicktools-web/plantillas-solicitudes/\" lang=\"es\" hreflang=\"es\">Español</a></li><li><a href=\"https://sakkesakke.github.io/quicktools-web/vorlagen-kundenanfragen/\" lang=\"de\" hreflang=\"de\">Deutsch</a></li></ul><p><a href=\"https://sakkesakke.github.io/quicktools-web/intake-templates/#oficinas-br\" lang=\"pt-BR\">Português (Brasil) — exercício para oficinas corporativas</a> — a Portuguese five-case workshop exercise with instructions for the English comparison worksheet. The rest of the page is in English.</p><p><a href=\"https://sakkesakke.github.io/quicktools-web/gift-vouchers/#voucher-test\">Free five-case single-use voucher test</a> — check your procedure for open, used or unknown codes, pending payment and different-service requests. No real voucher or payment is involved.</p><p>Use the questions or rehearsal with your existing process first. If a recurring gap remains, see <a href=\"/quicktools-client-intake-setup/\">the clearly labelled optional personal setup offer</a> for businesses outside Morocco. The free resources do not require this service.</p>"),
        ('Use the online calculators', '<p>Try the <a href="/tools/#budget-planner">monthly budget planner</a> or <a href="/tools/#savings-milestone">savings milestone calculator</a>. Figures stay in your open browser tab. The tools show arithmetic, not financial recommendations.</p>'),
        ('Prefer a spreadsheet?', '<p><a href="/downloads/monthly-budget.csv" download>Download the blank monthly budget CSV</a>, or try the <a href="/tools/">browser-based planners</a>. The PDFs are designed for printing and writing by hand; they do not contain interactive form fields.</p>'),
        ('For a class, workshop or reading list', '<p>Use the money workbook to practise a monthly plan and payment timing, or the small-offer workbook to discuss a customer problem, delivery time and costs. These are general educational exercises, not an accredited course. Preview the files to decide whether the language and tasks suit your group.</p><p>You can link directly to this resource page without asking readers to create an account. For adaptations or redistribution of the files, <a href="/contact/">contact Sakkemoto</a>.</p>'),
        ('Share a useful starting point', '<div class="share-resource"><label for="resource-link">Resource page</label><input id="resource-link" type="text" readonly value="https://sakkemoto.com/free-e-books/"><button class="button" type="button" data-copy-target="resource-link">Copy resource link</button><label for="resource-citation">Suggested description for a reading list</label><textarea id="resource-citation" rows="4" readonly>Sakkemoto — free budget templates and business planning worksheets. Two three-page printable workbooks, a blank budget CSV and browser-based calculators. No sign-up required. https://sakkemoto.com/free-e-books/</textarea><button class="quiet-button" type="button" data-copy-target="resource-citation">Copy description</button><p id="copy-status" role="status" aria-live="polite"></p></div>'),
        ('About this collection', '<p>These newly written Sakkemoto workbooks replace the earlier download collection in this edition. Older third-party files are still being checked and are not included here. Material is general education and does not promise financial or business outcomes.</p>')],
        seo_title='Free Budget Templates and Business Worksheets')


def info_pages():
    publisher_details = f'<p>Publisher: {H(PUBLISHER["name"])}.</p>'
    official_site = ('Our only website', '<p>Sakkemoto is an information site. The Sakkemoto information website is <strong>sakkemoto.com</strong>, spelled with a double k. Editorial enquiries use addresses ending in @sakkemoto.com. Separately, Said Amghar also operates QuickTools, linked from our clearly labelled commercial page at <a href="/quicktools-client-intake-setup/">QuickTools personal setup</a>. QuickTools enquiries use info@sakkemoto.com as shown on that product website. We do not run an online shop, we do not sell or ship physical products, and we never ask for payment in cryptocurrency or gift cards.</p><p>Shops and websites with similar-sounding names are not connected to Sakkemoto. If you paid a site that uses a similar name and something went wrong, contact your bank or card provider straight away and report the site to your national consumer protection or fraud authority. You are welcome to let us know at <a href="mailto:info@sakkemoto.com">info@sakkemoto.com</a>, so we can warn other readers.</p>')
    info_page('about', 'CURIOUS SINCE 2021', 'A clearer way forward.', 'Sakkemoto explores the everyday decisions behind money, independent work and a more considered life.', [
        ('Publisher', publisher_details),
        official_site,
        ('Our starting point', '<p>Sakkemoto began in March 2021 as a place to explore financial freedom and online business. This new edition puts practical explanations, honest limits and useful next steps at the centre.</p>'),
        ('What you will find here', '<p>Guides about money habits, small online businesses and focused work, alongside simple tools you can use without an account. We aim to make a topic easier to understand rather than promise a particular outcome.</p>'),
        ('What a useful guide should do', '<p>Explain the task, distinguish examples from evidence, identify limitations and leave the reader with a manageable next action. Personal experiences should be real, and claims should be supported where support is needed.</p><p><a class="text-link" href="/editorial-policy/">Read our editorial approach</a></p>'),
        ('Get in touch', '<p>For a correction, question or topic suggestion, email <a href="mailto:info@sakkemoto.com">info@sakkemoto.com</a>. Please do not send bank details, identity documents or other sensitive information.</p>')])
    info_page('contact', 'KEEP THE CONVERSATION USEFUL', 'Get in touch.', 'Questions, corrections and considered ideas are welcome.', [
        ('Publisher details', publisher_details),
        ('Email Sakkemoto', '<p><a class="contact-email" href="mailto:info@sakkemoto.com">info@sakkemoto.com</a></p><p>For a correction, include the article address, the section concerned and a reliable source if you have one. We do not offer personal financial advice.</p>'),
        official_site,
        ('Your privacy', '<p>Only include information needed to explain your question. Sending email uses your email provider and sends the message to our mailbox. Do not include passwords, account balances, identity documents or banking details.</p>')])
    info_page('editorial-policy', 'HOW WE APPROACH THE WORK', 'Useful. Clear. Considered.', 'The standards guiding this edition of Sakkemoto.', [
        ('Original and honest', '<p>We aim to publish useful explanations and original examples. Illustrative scenarios are labelled. We do not present invented personal experience, credentials, product tests or testimonials as real.</p>'),
        ('Sources and corrections', '<p>Where an article relies on an external factual source, we link to it. Tools and prices can change; a date is not a guarantee that every external detail remains current. Email corrections to <a href="mailto:info@sakkemoto.com">info@sakkemoto.com</a>.</p>'),
        ('Tools and limits', '<p>Our calculators show their assumptions and perform arithmetic. They do not connect to a bank or assess financial suitability. Examples of business processes are suggestions to adapt, not guarantees of income.</p>'),
        ('Commercial relationships', '<p>Any future paid placement should be labelled as advertising. Recommendations with a commission relationship should disclose it near the recommendation. We clearly label promotion of the owner\'s QuickTools product and optional paid setup service. There are no external advertising-network or affiliate-tracking integrations.</p>'),
        ('This edition', f'<p>This edition contains {len(ARTICLES)} guides and offer explanations. Educational guides have been rewritten from existing Sakkemoto topics with AI assistance; the QuickTools commercial page describes the owner\'s own offer. They include original illustrative exercises; sources are linked where used. We do not claim specialist review or independently tested results. Further original-site content remains under review. The remainder of the original site is being reviewed separately; it has not been deleted from WordPress.</p>')])
    info_page('privacy-policy', 'PRIVACY NOTICE', 'Know what happens to your information.', 'This notice describes the features implemented in this edition, revised 12 December 2026.', [
        ('Who to contact', publisher_details + '<p>The site is presented under the Sakkemoto name. Privacy questions can be sent to <a href="mailto:info@sakkemoto.com">info@sakkemoto.com</a>. The publisher name shown here was supplied by the site owner. Any additional operator identification required by applicable law remains subject to operator confirmation. This edition is published through Sites on Cloudflare infrastructure. The public website is sakkemoto.com.</p>'),
        ('The tools', '<p>Budget and milestone calculations happen in your browser. The site\'s tool code does not transmit the entered figures or save them in cookies or local storage. If you download a CSV, that file contains your entries and is saved according to your browser settings. The invoice maker builds the invoice in your open tab; a PDF you save is created by your own browser. The light/dark switch only remembers your chosen mode on your device; see the <a href="/cookie-policy/">cookie notice</a>.</p>'),
        ('Reading and hosting', '<p>The site\'s own code includes no analytics, advertising tags, newsletter registration or account system. This edition is published through Sites on Cloudflare infrastructure and can be read without a Sakkemoto account. Delivering pages requires network requests to the hosting infrastructure. Hosting-related processing is separate from the site\'s calculators; see <a href="https://openai.com/policies/privacy-policy/" rel="noopener noreferrer">OpenAI\'s privacy information</a> and <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener noreferrer">Cloudflare\'s privacy information</a>. The operator must confirm any provider retention periods and applicable international transfer safeguards; these are not established by the calculator code.</p>'),
        ('Email and external links', '<p>If you email us, your provider sends the information in your message to our mailbox. We use it to understand and respond to the request. External links take you to services with their own privacy practices. Avoid including sensitive information in messages.</p>'),
        ('Before advertising is activated', '<p>This notice will need to identify the actual advertising and consent services, information collected, purposes, applicable choices, retention and recipients before those services are enabled. No advertising network is connected in this edition.</p>'),
        ('Privacy requests', '<p>Contact us to ask about information you have provided or request its correction or deletion. Applicable privacy rights and response requirements depend on the relevant law and the processing involved. Requests can be sent to the contact above.</p>')])
    info_page('terms-of-service', 'WEBSITE TERMS · OPERATOR REVIEW PENDING', 'Using Sakkemoto.', 'An outline for the informational website. The operator must review any additional legal requirements applicable to this informational website.', [
        ('Publisher', publisher_details),
        ('Information and examples', '<p>Sakkemoto provides general educational content and simple calculation tools. Illustrative scenarios are not promises of results. The content does not assess an individual\'s circumstances or establish an advisory relationship.</p>'),
        ('Tools', '<p>Calculators use the figures entered and the assumptions shown. Check entries and results before relying on them. They do not connect to bank accounts, select investments or replace professional judgement.</p>'),
        ('Material and external resources', '<p>Rights in material remain with the relevant rights holders. External links are provided for context and are governed by the linked service\'s own terms and practices.</p>'),
        ('Contact and privacy', '<p>Questions about the site can be sent to <a href="mailto:info@sakkemoto.com">info@sakkemoto.com</a>. See the <a href="/privacy-policy/">privacy notice</a> and <a href="/disclaimer/">disclaimer</a> for the current website\'s scope.</p>'),
        ('Service scope', '<p>Any future accounts, paid services or advertising integrations require a review of the relevant terms and notices before activation. This website does not offer accounts, payments or a subscription service.</p>')])
    info_page('cookie-policy', 'COOKIE NOTICE', 'Cookies and browser storage.', 'What the website code and hosting infrastructure use.', [
        ('The site code', '<p>The authored site code does not set cookies or load advertising and analytics tags. Calculators keep the current figures only in the open page. A downloaded CSV or PDF is a file saved at the visitor\'s request.</p><p>If you use the light/dark switch, your choice is saved in your browser\'s local storage under the name sakkemoto-theme, so the next page opens in the same mode. It stays on your device, is not sent to us and contains nothing else. You can remove it by clearing this site\'s data in your browser. If you never use the switch, nothing is stored and the site follows your device setting.</p>'),
        ('Hosting security', '<p>This edition is published through Sites on Cloudflare infrastructure; readers do not sign in to Sakkemoto. The absence of cookies in our own code does not establish that hosting infrastructure never processes connection information or uses a service or security cookie. See <a href="https://openai.com/policies/privacy-policy/" rel="noopener noreferrer">OpenAI\'s privacy information</a> and <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener noreferrer">Cloudflare\'s privacy information</a>. The hosting infrastructure uses the __cf_bm security cookie, observed on sakkemoto.com, to help distinguish legitimate requests from automated traffic. It is separate from the calculator code; visitors can inspect current cookies in their browser. Cookie duration and provider processing may change.</p>'),
        ('Advertising changes', '<p>No advertising network is activated in this edition. Before advertising or other tracking features are added, the notice and any required consent controls must match the services actually used. A decorative cookie banner is not a substitute for a working consent implementation.</p>'),
        ('More information', '<p>Read the <a href="/privacy-policy/">privacy notice</a> or contact <a href="mailto:info@sakkemoto.com">info@sakkemoto.com</a> about the site\'s use of information.</p>')])
    info_page('disclaimer', 'UNDERSTAND THE LIMITS', 'Education, with context.', 'Sakkemoto publishes general information about money habits, online business and work.', [
        ('General information', '<p>Content and tools do not assess your circumstances and are not personal financial, investment, tax or legal advice. Business and financial outcomes vary. No income, return, approval or other result is guaranteed.</p>'),
        ('Examples and calculators', '<p>Examples are illustrative. Budget tools subtract the figures entered; the milestone planner assumes equal contributions and no interest or withdrawals. An arithmetic result is not a recommendation about a suitable financial decision.</p>'),
        ('External information', '<p>External sources and product information can change. Check current terms and relevant local requirements before acting. No claim of professional accreditation or specialist review is made for this edition.</p>')])


def rss_feed():
    atom = 'http://www.w3.org/2005/Atom'
    ET.register_namespace('atom', atom)
    rss = ET.Element('rss', version='2.0')
    channel = ET.SubElement(rss, 'channel')
    for tag, value in [('title', 'Sakkemoto guides'), ('link', ORIGIN+'/'), ('description', 'Practical guides for money, online business and focused work.'), ('language', 'en')]:
        ET.SubElement(channel, tag).text = value
    ET.SubElement(channel, '{'+atom+'}link', href=ORIGIN+'/feed.xml', rel='self', type='application/rss+xml')
    for article in sorted(ARTICLES, key=lambda a: a['originalDate'], reverse=True):
        item = ET.SubElement(channel, 'item')
        for tag, value in [('title', article['title']), ('link', ORIGIN+link(article['slug'])), ('description', article['description']), ('category', article['category'])]:
            ET.SubElement(item, tag).text = value
        ET.SubElement(item, 'guid', isPermaLink='false').text = article['originalGuid']
        published = dt.datetime.fromisoformat(article['originalDate']).replace(tzinfo=dt.timezone.utc)
        ET.SubElement(item, 'pubDate').text = format_datetime(published, usegmt=True)
    write('feed.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(rss, encoding='unicode'))


def advertising_page():
    info_page('advertising', 'CLEAR ABOUT COMMERCIAL RELATIONSHIPS', 'Advertising and links.', 'How this edition handles commercial content, and what is currently active.', [
        ('The current edition', '<p>This edition includes clearly labelled promotion of our own QuickTools product and optional paid setup service, operated by Said Amghar. See <a href="/quicktools-client-intake-setup/">the offer and relationship disclosure</a>. It has no external display advertising, third-party sponsored placements or affiliate tracking integrations. It does not collect newsletter registrations or offer paid accounts. The site has not been approved for an advertising network through this rebuild. Links to external sources are provided for reading; a source link does not imply a commercial relationship.</p>'),
        ('If a placement is introduced', '<p>Our publication approach is to identify paid placements clearly as advertising, close to the material concerned. A paid placement should not look like an independent recommendation or an ordinary navigation button. Payment should not be presented as evidence that a claim is true.</p>'),
        ('If a link can earn a commission', '<p>Our publication approach is to disclose a commission relationship near the recommendation and identify the relevant link appropriately. A comparison should explain its evidence and limitations. We do not present invented product use, personal earnings, customer reviews or tests as real experience.</p>'),
        ('Before any integration goes live', '<p>The responsible publisher must confirm eligibility, actual service terms and the final public information. Privacy notices and any required consent choices must match the services actually used. An account approval, a consent tool or a document template does not by itself establish that every page or future change is acceptable.</p>'),
        ('Contact and corrections', '<p>Questions about a commercial relationship or a possible missing disclosure can be sent to <a href="mailto:info@sakkemoto.com">info@sakkemoto.com</a>. Read our <a href="/editorial-policy/">editorial approach</a> and <a href="/privacy-policy/">privacy notice</a> for the scope of this test edition. This page is a publication statement, not a promise of network approval or an offer of guaranteed placement.</p>')])


def llms_txt():
    lines = ['# Sakkemoto', '', '> Practical guides and free browser-based tools for beginners on money habits, small online businesses and focused independent work. '
             'General education, not personal financial, tax or legal advice. Publisher: '+PUBLISHER['name']+'.', '',
             f'- [All guides]({ORIGIN}/guides/)', f'- [Free tools]({ORIGIN}/tools/)'] + [f'  - [{t["title"]}]({ORIGIN}/tools/{t["slug"]}/): {t["description"]}' for t in PLANNING_TOOLS+MONEY_TOOLS] + [f'- [Free workbooks]({ORIGIN}/free-e-books/)', f'- [Editorial approach]({ORIGIN}/editorial-policy/)', '']
    for topic in TOPICS:
        lines += [f'## {topic["title"]}', '', f'{topic["description"]} {ORIGIN}/{topic["slug"]}/', '']
        lines += [f'- [{a["title"]}]({ORIGIN}{link(a["slug"])}): {a["description"]}' for a in ARTICLES if a['category'] == topic['name']] + ['']
    write('llms.txt', '\n'.join(lines))


def main():
    # Generated pages must reflect the current selection, including removals.
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(exist_ok=True)
    (OUT/'assets').mkdir(exist_ok=True)
    for name in ['style.css', 'app.js', 'social.png', 'planning.mjs', 'money.mjs']:
        shutil.copy2(ROOT/'assets'/name, OUT/'assets'/name)
    for art in (ROOT/'assets').glob('*.svg'):
        shutil.copy2(art, OUT/'assets'/art.name)
    homepage()
    guide_index()
    for a in ARTICLES:
        article_page(a)
    topic_pages()
    collection_pages()
    tools_page()
    build_pages(shell, write, ORIGIN)
    money_pages.build_pages(shell, write, ORIGIN)
    info_pages()
    resources_page()
    advertising_page()
    rss_feed()
    llms_txt()
    write('404.html', shell('This page is not here', 'Find a useful guide or return to Sakkemoto.', '<section class="wrap page-intro"><p class="eyebrow">PAGE NOT FOUND</p><h1>A different<br><em>starting point.</em></h1><p>This address does not have a page in this edition.</p><a class="button" href="/guides/">Explore the guides</a></section>', '/404.html').replace('content="index,follow"', 'content="noindex,follow"'))
    if PRODUCTION:
        # Authorised sellers record for the verified AdSense publisher (Google's standard line).
        write('ads.txt', 'google.com, '+ADSENSE['publisherId']+', DIRECT, f08c47fec0942fa0\n')
    write('robots.txt', 'User-agent: *\n'+('Allow: /\nSitemap: '+ORIGIN+'/sitemap.xml\n' if PRODUCTION else 'Disallow: /\n'))
    ns='http://www.sitemaps.org/schemas/sitemap/0.9'
    ET.register_namespace('', ns)
    urlset=ET.Element('{'+ns+'}urlset')
    paths=['/', '/advertising/', '/topics/', '/guides/', '/tools/', '/free-e-books/', '/about/', '/contact/', '/editorial-policy/', '/privacy-policy/', '/disclaimer/', '/terms-of-service/', '/cookie-policy/']+['/'+t['slug']+'/' for t in TOPICS]+[link(a['slug']) for a in ARTICLES]+[c['path'] for c in COLLECTIONS]+['/tools/'+t['slug']+'/' for t in PLANNING_TOOLS+MONEY_TOOLS]
    revised={link(a['slug']): a['modifiedDate'] for a in ARTICLES if a.get('modifiedDate')}
    for path in paths:
        url=ET.SubElement(urlset,'{'+ns+'}url')
        ET.SubElement(url,'{'+ns+'}loc').text=ORIGIN+path
        if path in revised:
            ET.SubElement(url,'{'+ns+'}lastmod').text=revised[path]
    write('sitemap.xml', ET.tostring(urlset, encoding='unicode'))
    write('downloads/monthly-budget.csv', 'Item,Monthly amount\nIncome,\nEssential costs,\nFlexible costs,\nPlanned savings,\nUnassigned balance,\n')
    for workbook in (ROOT/'downloads').glob('*.pdf'):
        shutil.copy2(workbook, OUT/'downloads'/workbook.name)
    write('_headers', '/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n'+('  X-Robots-Tag: noindex, nofollow\n' if not PRODUCTION else ''))
    write('_redirects', ''.join(f'{r["source"]} {r["destination"]} {r["status"]}\n' for r in REDIRECTS))
    print(f'Built {len(list(OUT.rglob("*.html")))} HTML pages; mode={"production" if PRODUCTION else "preview"}')


if __name__ == '__main__':
    main()
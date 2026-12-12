# Sakkemoto — portable static edition

Sakkemoto is now published through GitHub Pages from `sakkesakke/sakkemoto`,
branch `main`, using `.github/workflows/pages.yml`. The custom domain is
`sakkemoto.com`. Deployment and DNS checks succeeded on 9 December 2026;
HTTPS certificate provisioning and final browser verification are still pending.
See [HOSTING.md](HOSTING.md) for the exact current status and rollback records.

## Build and validate

Python 3 standard library; no package installation is required:

```sh
SITE_MODE=production SITE_ORIGIN=https://sakkemoto.com python3 scripts/build.py
SITE_MODE=production python3 scripts/check.py
node scripts/check_planning.mjs
node scripts/check_money.mjs
python3 scripts/prepare_pages.py
```

The default build without SITE_MODE=production is a noindex preview.
The production build contains 91 HTML pages, including 58 guides,
three main hubs, nine focused collections, the three planning tools and the
four money and freelance tools (rate, subscriptions, debt payoff, invoice).
Production also writes ads.txt for the verified AdSense publisher.
The homepage (content/landing.html) has a "Where do I start?" picker, and
every page has a light/dark switch that stores only the chosen mode locally.
The Pages adapter adds 32 HTML redirect pages and .nojekyll.
GitHub Pages does not support the previous Worker HTTP 301 rules or custom
response headers; the legacy redirects use HTML refreshes and canonical links.

Edit content/articles.json, content/topics.json, content/collections.json and
content/publisher.json. Public publisher details are Sakkemoto and
info@sakkemoto.com; no publisher country is shown. Browser calculators do not transmit or persist entries.
Output is dist/; migration data and raw source are not published as site assets.

## Source and deployment

The latest published Sites source (version 14, commit 32d28a7) was synchronized
into this repository before migrating, preserving newer article text, the
planning tools and AdSense verification-only metadata. The old Sites deployment
remains available for rollback; future publication runs from GitHub Actions.

The migration records account for 804 inventoried original paths: 68 retained,
31 redirects and 705 outside this selected release. The feed rule brings total
redirects to 32. Outside-release material remains in WordPress and separate
snapshots; it was not deleted. Those paths intentionally return 404 here.

The generated site requires no database, API key, external font, paid plugin,
active advertising or analytics script. The verification-only AdSense metatag
does not mean advertising is active or the site is approved. See ADVERTISING.md.

Two committed PDF workbooks are copied during builds. Optional PDF regeneration
uses scripts/workbooks.py with ReportLab and DejaVu fonts; hosting needs none
of those dependencies. Domain registration and Titan mail remain separate
services. No paid hosting or account upgrade was purchased for this migration.

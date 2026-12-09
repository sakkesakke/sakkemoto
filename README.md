# Sakkemoto — portable static edition

## GitHub Pages migration — 9 December 2026

Source has been synchronized from the latest published Sites source (version
14, commit `32d28a7`). The production build contains 81 HTML pages, including
the three planning tools. A GitHub Actions publishing workflow is prepared in
`.github/workflows/pages.yml`; the static adapter is `scripts/prepare_pages.py`.
The domain is still served by Sites until Pages eligibility and DNS cutover are
completed. See the current status and redirect tradeoff in `HOSTING.md`.

The current edition is published at https://sakkemoto-renewal.basicminnow4.chatgpt.site/. The main domain https://sakkemoto.com/ and its www redirect are live on Sites with active TLS certificates, verified in the browser on 5 December 2026. The Render preview remains a reserve. Source is held in the private GitHub repository `sakkesakke/sakkemoto`.

## Build and validate

Python 3 standard library; no package installation is needed:

```sh
python3 scripts/art.py
python3 scripts/build.py
python3 scripts/check.py
```

The default is a **noindex preview**. The 52 rewritten guides retain original paths, publication dates and verified WordPress RSS identities. The site includes three main hubs, nine focused collections, 32 exact redirects, two printable PDF workbooks and browser-local calculators. The build contains 81 HTML pages, including three independent-work tools.

Edit `content/articles.json`, `content/topics.json`, `content/collections.json` and `content/publisher.json`. The public publisher details supplied by the owner are **Sakkemoto, Morocco, info@sakkemoto.com**. The proposed hello address was not created and is not published.

`content/migration.json` records the outcomes of 804 inventoried original paths. Every build checks 68 retained paths, 31 redirects in that original inventory and 705 paths outside this selected release. The separate `/feed/` rule brings total redirects to 32. Outside-release content remains in WordPress and separate snapshots; it was not deleted or judged universally unsuitable. Such addresses would intentionally return 404 on this static edition, rather than redirecting to unrelated material.

The output is `dist/`; raw source, migration data and original snapshots are not copied into it. No database, API key, paid plugin, external font or active advertising/analytics script is required for the authored site. The calculators do not transmit or persist entries.

## Hosting

See `HOSTING.md` for deployment and DNS rollback details. Sites uses a separate synchronized deployment repository with a self-contained Worker. `_headers` and `_redirects` support compatible static hosts; Render requires equivalent native settings. The Render domain Blueprint remains unapplied.

The production build is:

```sh
SITE_MODE=production SITE_ORIGIN=https://sakkemoto.com python3 scripts/build.py
SITE_MODE=production python3 scripts/check.py
```

Production indexing is restricted to the canonical main domain by the Sites Worker; preview hosts retain noindex. Both custom domains are active and the homepage and www redirect have been verified in the browser. WordPress, domain registration and Titan mail have not been cancelled. No additional Render domain fee has been accepted.

## Publication and advertising

The site is a curated educational publication, not a full WordPress clone. Real income, rankings and ad-network approval are not promised. `ADVERTISING.md` records remaining network-specific requirements. No ad account, contract, bank setup or tax submission has been completed.

Optional regeneration of the committed printable PDFs uses `scripts/workbooks.py`, ReportLab and DejaVu fonts. Hosting builds only copy the existing PDFs and need none of those dependencies.

## Independent-work planning tools (7 December 2026)

Three new browser-local tools live under `/tools/`: a project brief builder, project time estimator and weekly capacity planner. Source and methodology are in `scripts/planning_pages.py` and `assets/planning.mjs`. The pure arithmetic is checked by `node scripts/check_planning.mjs`. The site now has 80 public HTML pages plus its 404 page; the 52 selected guides and all legacy migration decisions are retained. No entries are stored or sent by the tools.

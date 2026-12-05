# Sakkemoto — portable static edition

The current public test host is https://sakkemoto.onrender.com/. The main domain still points to WordPress. Source is held in the private GitHub repository `sakkesakke/sakkemoto`.

## Build and validate

Python 3 standard library; no package installation is needed:

```sh
python3 scripts/art.py
python3 scripts/build.py
python3 scripts/check.py
```

The default is a **noindex preview**. The 52 rewritten guides retain original paths, publication dates and verified WordPress RSS identities. The site includes three main hubs, nine focused collections, 32 exact redirects, two printable PDF workbooks and browser-local calculators. The build contains 78 HTML pages.

Edit `content/articles.json`, `content/topics.json`, `content/collections.json` and `content/publisher.json`. The public publisher details supplied by the owner are **Sakkemoto, Morocco, info@sakkemoto.com**. The proposed hello address was not created and is not published.

`content/migration.json` records the outcomes of 804 inventoried original paths. Every build checks 68 retained paths, 31 redirects in that original inventory and 705 paths outside this selected release. The separate `/feed/` rule brings total redirects to 32. Outside-release content remains in WordPress and separate snapshots; it was not deleted or judged universally unsuitable. Such addresses would intentionally return 404 on this static edition, rather than redirecting to unrelated material.

The output is `dist/`; raw source, migration data and original snapshots are not copied into it. No database, API key, paid plugin, external font or active advertising/analytics script is required for the authored site. The calculators do not transmit or persist entries.

## Hosting

See `HOSTING.md` for the exact deployment state, pending domain plan and DNS rollback records. `_headers` and `_redirects` support compatible static hosts; Render requires equivalent native settings. The private older Sites preview is not the current edition.

The production build is:

```sh
SITE_MODE=production SITE_ORIGIN=https://sakkemoto.com python3 scripts/build.py
SITE_MODE=production python3 scripts/check.py
```

Do not switch indexing or DNS merely because a production build passes. The custom-domain plan is prepared but unapplied; current free-domain capacity and HTTPS must be verified first. WordPress, the domain registration and Titan mail have not been cancelled.

## Publication and advertising

The site is a curated educational publication, not a full WordPress clone. Real income, rankings and ad-network approval are not promised. `ADVERTISING.md` records remaining network-specific requirements. No ad account, contract, bank setup or tax submission has been completed.

Optional regeneration of the committed printable PDFs uses `scripts/workbooks.py`, ReportLab and DejaVu fonts. Hosting builds only copy the existing PDFs and need none of those dependencies.

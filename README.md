# Sakkemoto — portable static rebuild

Private design preview for replacing WordPress Business with free static hosting. The live domain has not moved.

## Build

Python 3, no third-party dependencies:

```sh
python3 scripts/art.py
python3 scripts/build.py
python3 scripts/check.py
```

Edit `content/articles.json` for the selected articles. Edit `assets/style.css` and `assets/app.js` for design and browser-local tools. The output is `dist/`. No database, paid plugin, API key or server runtime is required to read the site or use its calculators.

The default build is a **noindex preview**. Forty-eight rewritten articles and three topic hubs are included. This is a working migration preview, not a completed editorial audit, full backup, legal review or AdSense-approved site.

For the eventual public launch, confirm the operator details, review privacy/advertising configuration and the URL mapping, preserve all content being retained, and validate assets and redirects before changing DNS. Use the production mode only after these checks:

```sh
SITE_MODE=production SITE_ORIGIN=https://sakkemoto.com python3 scripts/build.py
```

## Hosting

Upload `dist/` to a compatible static host. `_headers` and `_redirects` use Cloudflare Pages / Netlify format; other hosts need equivalent configuration. The archive can be moved to another provider without WordPress. The Site manifest is for the private design preview only.

The portable source is mirrored in the private repository `sakkesakke/sakkemoto`. The private Sites preview retains its own project identity. A static test site is live at https://sakkemoto.onrender.com/ in preview mode. The main domain has not moved; see `HOSTING.md` for the service and verified settings.

## Migration status

- Original editable text/HTML for all 401 posts and 18 pages was retrieved to a separate snapshot outside this project.
- Original images, downloads, comments, drafts, plugin settings and redirects have not been fully exported.
- Forty-eight articles have been rewritten for the preview while preserving their original URL paths and first-publication dates.
- `/financial-freedom-calculator/` has a candidate permanent redirect to `/tools/` on hosts supporting `_redirects`.
- The other original URLs are **not** mapped by this preview. Never point sakkemoto.com here until the complete URL disposition is resolved.
- Contact email is carried over from the existing public privacy page: `info@sakkemoto.com`. Mail delivery has not been tested.
- No ad or analytics scripts have been added. See `ADVERTISING.md` before any activation.

## Verification

The static checker verifies internal links/assets, one main heading, labels on input controls, absence of active remote scripts, preview indexing controls, sitemap destinations and absence of raw snapshot files in the deploy output. Browser QA additionally checks mobile and desktop layouts, search/filter behaviour and calculator edge cases.


The original `/free-e-books/` route now provides two original three-page printable PDFs. The standard-library build copies committed PDFs from `downloads/`; optional `scripts/workbooks.py` regeneration requires ReportLab and DejaVu fonts and is not part of the hosting build.


The collection now includes 52 rewritten articles. Four historic routes were restored with current educational content: `/passive-income-2/`, `/10-ways-to-make-money-online/`, `/side-hustles-for-students/` and `/how-to-get-more-traffic/`. Original dates and paths are preserved; fabricated first-person earnings stories and old promotional links were not carried into these rewrites.


Public publisher details supplied on 5 December 2026: Sakkemoto, Morocco. `content/publisher.json` holds these details and the currently active contact address. The requested hello alias is pending mail-provider setup; do not publish it as a working contact until configuration has been verified.

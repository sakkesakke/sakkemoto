# Free static hosting: test deployment

This project is portable HTML/CSS/JS with a Python standard-library build. It does not require WordPress, a database or a paid plugin.

## Current state

- The current test host is Render; the older Sites preview is no longer the current build.
- Private GitHub repository created: https://github.com/sakkesakke/sakkemoto. The portable source has been synchronised through the connected GitHub integration.
- GitHub CLI is not authenticated in this workspace. Repository creation was completed in the existing signed-in browser session; subsequent source writes use the GitHub connector.
- Render test site is live: https://sakkemoto.onrender.com/ (service `srv-dc9f6s9ksfps73d0f54g`, confirmed workspace `tea-dc4uo4mc6qcc73f2g74g`).
- The existing Render GitHub installation now includes only the explicitly approved Sakkemoto repository in addition to its previous brainmode access. The source repository remains private.
- First deploy `dep-dc9f6shksfps73d0f5p0` succeeded from commit `c4e6a9f4365851731c4c2c2d048435f51d5c9b24`. Automatic deployment is off.
- This is a static-site service on the hosting free tier, subject to account usage allowances. No paid compute service, plan upgrade, domain transfer or WordPress cancellation was performed.

## Applied Render configuration

Build: `python3 scripts/art.py && python3 scripts/build.py && python3 scripts/check.py`; publish directory `dist`; `SITE_MODE=preview`; dependency auto-install skipped.

`render.yaml` describes a static site and explicit security headers. The following headers were saved in the Render dashboard for `/*`: `X-Robots-Tag: noindex, nofollow`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin` and `X-Frame-Options: SAMEORIGIN`. Thirty-two exact redirect rules are now saved in the dashboard. Their source of truth is `content/redirects.json`; both the portable `_redirects` output and `render.yaml` must match it. Eleven overlapping legacy article routes were added to the two existing calculator/library aliases on 4 December 2026. Render does not use the Cloudflare-style `_headers` or `_redirects` files directly; its own routes must be kept in sync with approved migration mappings. Do not use an SPA fallback for this multipage blog.

The build remains a noindex preview by default. Do not point sakkemoto.com at a new host until every retained old URL is present or has an appropriate approved outcome, and email and domain records have been checked. A hosting free tier can still have usage limits and overage conditions; verify the actual account's limits before activation.

## Production prerequisites

1. A source repository authorised for the chosen hosting account.
2. A completed URL disposition, including posts, pages, category/tag archives, files and the old feed where relevant.
3. Content and sources reviewed for the selected articles; current operator/privacy and advertising details confirmed.
4. Domain/DNS, email and a rollback path checked.
5. Preview indexing controls changed only in the production build; sitemap and canonical paths verified.

Neither WordPress hosting nor the domain registration has been cancelled.


## DNS and email preflight, 4 December 2026

WordPress reports that sakkemoto.com is registered there, uses its nameservers and currently points to WordPress. DNS includes Titan MX, SPF/DKIM and DMARC records, WordPress mail-signing CNAMEs, and a wildcard CNAME. Preserve the mail records and review the wildcard when changing only web hosting records. Domain registration and email are separate from hosting costs; no cancellation or nameserver change has been performed.

The static RSS feed is `/feed.xml`, with the legacy `/feed/` route directed there. It includes original canonical item identities and first-publication dates, rather than inventing new publication dates for rewritten content.

Nine focused collections preserve their original category paths and have an index at `/topics/`. Three broad category aliases lead to the existing primary hubs. Cryptocurrency/trading categories and tags are still separately under review; no catch-all has been added.

Fifteen tag aliases with matching subject labels now consolidate into primary hubs or focused collections. Plural/singular digital-nomad tags share one destination. Other tags remain under review; retained WordPress memberships are not automatically treated as evidence of matching subject matter.

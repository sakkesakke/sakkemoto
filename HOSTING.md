# Sakkemoto hosting — 9 December 2026

## Current hosting

Production is published with GitHub Pages from the public repository
`sakkesakke/sakkemoto`, branch `main`. Settings > Pages uses GitHub Actions.
The custom domain is `sakkemoto.com`.

Deployment of commit `8bd56c8f710ff45bf0b99695521316a4d5e7c5be` succeeded:
https://github.com/sakkesakke/sakkemoto/actions/runs/48364264029
The initial attempt failed before Pages was enabled; attempt 2 succeeded.

Namecheap BasicDNS now has these web records:

| Type | Host | Value |
| --- | --- | --- |
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | sakkesakke.github.io. |

Both public DNS resolution and GitHub's "DNS check successful" were verified.
Titan MX, SPF, DKIM, DMARC and the existing verification records were preserved.
Domain registration stays with Namecheap.

## Remaining verification

At 17:55 UTC on 9 December, GitHub had not enabled the Enforce HTTPS control.
Certificate issuance and browser verification of the new origin remain pending.
Do not claim the full HTTPS cutover has been verified yet. Once GitHub provisions
the certificate, enable Enforce HTTPS and verify apex, www, all three planning
tools, downloads, robots.txt, sitemap.xml, ads verification and unknown routes.
GitHub documentation allows up to 24 hours for DNS and HTTPS availability.

## Build and publish

`.github/workflows/pages.yml` runs on pushes to main or manual dispatch. It
builds production output, runs the source checks and planning tests, prepares
Pages output, uploads it, and deploys using GitHub's native Pages action.

```sh
SITE_MODE=production SITE_ORIGIN=https://sakkemoto.com python3 scripts/build.py
SITE_MODE=production python3 scripts/check.py
node scripts/check_planning.mjs
python3 scripts/prepare_pages.py
```

The production build contains 81 HTML pages before the Pages adapter.
The adapter adds 32 HTML redirect pages and a .nojekyll marker. All redirect
targets and canonical links were checked. Unknown routes use 404.html.
GitHub Pages does not apply _headers or _redirects: legacy redirects are HTML
refreshes with canonical links, not HTTP 301 responses. Worker-specific response
headers and per-host noindex behavior do not carry over to Pages.

## Source and rollback

The source was synchronized from published Sites version 14, commit
`32d28a7c0fbb5977d39949e78b8e6a2302844643`, before the migration. This retains
the three planning tools, newer article text and verification-only AdSense
metadata. SEO pull request #1 remains separate and was not merged.

The old Sites deployment remains available for rollback. Its platform address:
https://sakkemoto-renewal.basicminnow4.chatgpt.site
Project: `appgprj_6b126e374a308191ad47086c7e84b20a`.

Previous web records were A @ 162.159.143.30, A @ 172.66.3.26, and CNAME www
custom-domains.chatgpt.site. Restore only those web records if rollback is
needed; preserve mail records. Existing Sites domain attachments have not
been removed while DNS caches and certificate provisioning settle.

The reserve Render preview is https://sakkemoto.onrender.com/.
WordPress and Titan mail were not cancelled by this hosting change.

## References

- https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site

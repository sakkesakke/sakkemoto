# Sakkemoto hosting — GitHub Pages migration prepared, 9 December 2026

The current live deployment remains Sites version 14, source commit
`32d28a7c0fbb5977d39949e78b8e6a2302844643`. The current source has been
recovered from that deployment repository, including all three planning tools,
the newer article text and AdSense verification-only metadata.

`.github/workflows/pages.yml` builds and validates production output on main,
then publishes `dist/` using GitHub Pages. No package installation or external
build service is needed. `scripts/prepare_pages.py` adds `.nojekyll` and 32
HTML redirect pages. GitHub Pages cannot apply `_headers` or `_redirects`:
these redirects are HTML refreshes with canonical links, not HTTP 301 responses.
The existing 404 page remains the unknown-path response. Worker-only security
headers and origin-specific preview noindex behavior cannot be reproduced by
static GitHub Pages configuration.

Migration is NOT complete. GitHub Settings > Pages currently says "Upgrade or
make this repository public to enable Pages". The repository remains private
pending the owner's explicit decision. Do not change visibility automatically.

After Pages is available, select GitHub Actions as the publishing source,
configure custom domain `sakkemoto.com`, and publish the workflow. For DNS,
replace only web A/AAAA/CNAME records with the current official GitHub Pages
targets. Preserve MX, SPF, DKIM, DMARC and other ownership-verification records.
Do not remove the working Sites custom domains until the replacement is ready.
Verify apex, www, HTTPS, key pages, downloads, 404s and legacy redirect pages
before considering the cutover complete. Enforce HTTPS once the certificate
is provisioned. Keep the old Sites deployment available for rollback.

The following section records the previous verified hosting state.

Verified live: https://sakkemoto.com/. Both apex and www custom domains have status active, with active TLS certificates. The main homepage displays the new edition and www redirects to apex in the browser. On the public Sites host, all 103 HTTP checks passed, including every retained legacy path and all 32 redirects. DNS propagation can still vary by resolver.

The primary publication target is the existing Sakkemoto Sites project. Source is packaged as a dependency-free Cloudflare Worker. The generated static pages and assets are embedded in the Worker; 32 legacy routes return real HTTP 301 responses and unknown paths return HTTP 404. Only sakkemoto.com is indexable in a production build; the Sites preview hostname is noindex.

Build with `SITE_MODE=production python3 scripts/build.py`, run `SITE_MODE=production python3 scripts/check.py`, then `SITE_MODE=production python3 scripts/build_worker.py` and `node scripts/check_worker.mjs`. The final dist contains only the Worker and hosting manifest. Sites source synchronization and publication use the supported workflow helper. The separate private GitHub source remains portable.

DNS ownership records and web targets come from the Sites custom-domain API. Preserve WordPress nameservers and Titan MX, SPF, DKIM and DMARC. The before-change DNS snapshot is saved separately. The previous apex targets were 192.0.78.159 and 192.0.78.221. WordPress default DNS restoration is the web rollback; do not change mail records.

The Render preview remains at https://sakkemoto.onrender.com/. Its domain Blueprint remains unapproved and automatic sync is off. No unverified Render custom-domain charge has been accepted. Domain registration and Titan mail remain separate services; free web hosting does not make those services free.

The selected release has 52 guides. All 804 inventoried original base routes are accounted for: 68 retained, 31 redirects and 705 outside this release (404). One additional feed redirect makes 32 redirects. Outside-release sources remain in WordPress and snapshots. This is not an exhaustive inventory of pagination, author archives or query URLs and not a judgment that all excluded material is poor.

The existing Jetpack managed backup is active; latest successful backup was 5 December 2026 00:22:43. An independent full database/media export has not been downloaded. Keep WordPress hosting until independent recovery and ongoing domain/mail arrangements are confirmed. Advertising scripts and paid account activation are not part of this release.

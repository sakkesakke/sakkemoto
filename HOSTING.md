# Hosting and domain migration state — 5 December 2026

## Working test host

- Static service: `srv-dc9f6s9ksfps73d0f54g`, name `sakkemoto`.
- Confirmed Render workspace: `tea-dc4uo4mc6qcc73f2g74g` (My Workspace).
- Source: https://github.com/sakkesakke/sakkemoto, branch `main`, private.
- URL: https://sakkemoto.onrender.com/.
- Build: `python3 scripts/art.py && python3 scripts/build.py && python3 scripts/check.py`.
- Publish directory: `dist`; automatic deployments off; `SITE_MODE=preview`, dependency installation skipped.
- Native headers retain noindex, nosniff, strict-origin-when-cross-origin and SAMEORIGIN.
- All 32 exact redirects are saved natively. `content/redirects.json`, portable output and `render.yaml` must agree. No SPA fallback or universal homepage redirect.

## Prepared domain plan — not applied

Blueprint `exs-dc9t07mk1f9s7381p21g` was created with automatic sync off and `existingResources=adopt`. Its reviewed first plan targets the existing Sakkemoto static service only. It proposes capturing that service, making `SITE_ORIGIN` explicit and adding `sakkemoto.com` (Render also manages the corresponding www alias). No additional compute service, database, disk or paid compute upgrade is proposed.

Plan link: https://dashboard.render.com/blueprint/exs-dc9t07mk1f9s7381p21g/sync/exe-dc9t07uk1f9s7381p2o0

**The plan has not been approved or applied.** Current documentation lists a workspace allowance for custom domains and fees beyond it. The connected tools do not expose the current custom-domain/billing usage, so a zero-cost domain addition has not been established. The user requested free hosting; no unverified recurring charge has been accepted. The test site's included usage is still subject to bandwidth and pipeline allowances.

Changing the remote YAML alone does not configure the host. Later source edits require replanning this paused Blueprint before applying it. A successful local schema check is not proof of a deployed or cost-free domain.

## DNS and mail, checked 5 December 2026

The domain uses WordPress nameservers. Current apex A records are `192.0.78.159` and `192.0.78.221`; resolved TTL was 300 seconds. `www.sakkemoto.com` resolves through a CNAME to `sakkemoto.com`; a wildcard CNAME also exists.

Titan is the active mail provider. Preserve MX `10 mx1.titan.email` and `20 mx2.titan.email`, SPF, both Titan DKIM keys, DMARC and any required mail records. The existing mailbox `info@sakkemoto.com` is active according to the provider listing. Delivery has not been tested by sending a message. No hello alias or Gmail forwarding was created.

No apex, www, nameserver, MX, SPF, DKIM or DMARC changes have been made. The original site's web DNS remains the rollback configuration. If a future web-only cutover fails, restore the original WordPress web records using the provider's native operation; leave mail and nameservers unchanged. The full before-change DNS snapshot is retained separately from public deploy output.

## Remaining launch actions

Confirm zero-cost domain capacity before applying the prepared plan. Preserve the selected-release URL decisions, verify certificate/routing readiness, make the minimal web-only DNS changes, and check the main domain, www, representative old routes, RSS and mail records. Only then enable production indexing and remove the host-level noindex header.

The 705 inventoried addresses outside this selected edition will return 404 here. Their source material remains preserved; omission is not a blanket claim about quality. Archive pagination and additional legacy URL types have not been exhaustively inventoried. Domain cutover can affect search visibility and old inbound links.

WordPress hosting, registration and Titan mail remain active. Do not cancel mail or domain registration as part of a hosting change. Advertising activation is a separate account/provider process, not a hosting deployment.

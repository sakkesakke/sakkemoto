# Free static hosting: deployment preparation

This project is portable HTML/CSS/JS with a Python standard-library build. It does not require WordPress, a database or a paid plugin.

## Current state

- Private preview: Sites, under the existing project identity.
- Private GitHub repository created: https://github.com/sakkesakke/sakkemoto. The portable source has been synchronised through the connected GitHub integration.
- GitHub CLI is not authenticated in this workspace. Repository creation was completed in the existing signed-in browser session; subsequent source writes use the GitHub connector.
- Render is connected as an available integration, but its static-site creation requires a repository Render can clone. Render still needs authorised access to the new private GitHub repository.
- No new Render service, paid plan or public source repository has been created.

## Prepared Render configuration

`render.yaml` describes a static site and explicit security headers. Render does not use the Cloudflare-style `_headers` or `_redirects` files directly; its own routes must be kept in sync with approved migration mappings. Do not use an SPA fallback for this multipage blog.

The build remains a noindex preview by default. Do not point sakkemoto.com at a new host until every retained old URL is present or has an appropriate approved outcome, and email and domain records have been checked. A hosting free tier can still have usage limits and overage conditions; verify the actual account's limits before activation.

## Production prerequisites

1. A source repository authorised for the chosen hosting account.
2. A completed URL disposition, including posts, pages, category/tag archives, files and the old feed where relevant.
3. Content and sources reviewed for the selected articles; current operator/privacy and advertising details confirmed.
4. Domain/DNS, email and a rollback path checked.
5. Preview indexing controls changed only in the production build; sitemap and canonical paths verified.

Neither WordPress hosting nor the domain registration has been cancelled.

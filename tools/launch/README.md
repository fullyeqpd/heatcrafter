# HeatCrafter construction release

Build from the tracked site with `python3 tools/launch/build.py /path/to/site.zip`. Direct-upload to the HeatCrafter Cloudflare Pages project. The package excludes repo documentation and tools, carries a real 404, and keeps noindex during the construction release. It maps equivalent legacy links with 301s, uses temporary category or contact routes for models with unresolved copy/pricing, and sends retired checkout/account paths to support without pretending to accept orders. No Woo data was migrated or removed from storage.

Before binding domains, verify staging, archive the current web DNS settings privately, and leave mail DNS, the WordPress origin and all historical order data untouched. Verify apex, www, redirects, held product routes, 404 and email links. To roll back, unbind the Pages domains and restore the original web records to the retained origin; never change mail records. Don't widen product availability or allow indexing until catalog and completion review.

## Legacy sitemap migration

`/sitemap_index.xml`, `/wp-sitemap.xml` and the ten old WordPress/Yoast child sitemaps permanently redirect to `/sitemap.xml`. The new XML includes only canonical HeatCrafter page URLs in the release, excluding held models, redirects, checkout and error pages. During construction the public inventory is not a Search Console submission recommendation: the pages retain their noindex safeguards until that editorial decision is made. Test old XML routes as HTTP responses (one 301 followed by XML 200), across apex and www.

Preferred temporary cutover: upload verified static output via Wrangler as a dedicated Worker, initially without production routes. Add only heatcrafter.com/* and www.heatcrafter.com/* after preview checks pass. In this route-based setup, rollback is to remove just those new Worker routes; the previous origin and DNS records remain in place. Never delete customer records, change mail DNS or take the old origin down during the construction release.

## Production receipt — 2026-12-07

HeatCrafter is now served by the Cloudflare Worker **heatcrafter-web** on both web hostnames. [Release and verification receipt](2026-12-07-release.json). GitHub Pages is still the review preview; merging to main does not replace production. For a later authorized release, build to an empty folder and validate before publishing. Reuse the managed Worker and retained routes with `wrangler deploy --config tools/launch/wrangler.production.jsonc --assets /absolute/path/to/output`. Never run the route-free staging configuration against the production Worker after cutover. Check HTTPS, banner, showroom contact, legacy 301s, held 302s, true 404 and exact XML using `python3 tools/launch/verify.py https://heatcrafter.com /absolute/path/to/output` then www. Keep original hosting intact for rollback; any shutdown or data-retention decision is separate.

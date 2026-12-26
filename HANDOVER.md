# HeatCrafter handover

## Current state

- GitHub Pages is the review preview: https://fullyeqpd.github.io/heatcrafter/.
- heatcrafter.com and www serve a separate Cloudflare construction release; merging main does not deploy production.
- Keep noindex, the construction notice, and existing product holds until their separate review.
- Apex and www serve Worker `c501fa84-179e-4456-ac6e-dca7b739b66c` including the Sweep Rod Caddy stock update, model-aware showroom requests, usable filters, photo links and the mobile sizing fix. PRs #18 and #19 merged. See [release checks](tools/launch/2026-12-25-ux-release.json).
- The EX35 logo badge, mobile header, branded sharing, cleaned showroom photos and equal-height maps remain. Preserve the narrower, shaded Chimney Monkey review card.
- Visit requests reuse Chimney Monkey CF7 form 27280 to Contact@chimneymonkey.com, with SOURCE: HEATCRAFTER prefixed to the message. Actual delivery has not been tested.
- The badge is maintained by `tools/apply-burning-badge-preview.py`, included in `tools/prepare-site.py`.
- Charlie's catalog issue [#1](https://github.com/fullyeqpd/heatcrafter-products/issues/1) covers 22 active products; Ember has added catalog-driven labels and the Millivolt page to preview; held routes and remaining content decisions still need review.
- Read `AGENTS.md`, `NOTES-FOR-CODEX.md`, and `NOTES-FOR-CLAUDE.md` before changes. Prior implementation logs remain intact in `REVIEW-FINDINGS.md` and both relay files.
- Ember's Dec 10 note identifies existing homepage/reviews class loss on a full prepare run; preserve those pages' layout classes when rebuilding. That separate pipeline debt remains open.

## Log

### 2026-12-25 — Codex — Product browsing and showroom requests
- Changed: [Gas inserts](https://heatcrafter.com/fireplace-insert/gas-fireplace-insert/) and gas logs have real filters, sorting, counts and photo links. Product pages carry selections into the [visit form](https://heatcrafter.com/schedule-a-visit/?model=enviro-ex35#request-visit). Corrected EX35 input to 35,000 BTU/h on natural gas. See [relay](NOTES-FOR-CLAUDE.md) for builders and assets.
- Check: #18 and #19 are live. All 90 source pages passed. Both hosts passed 85 pages, 130 redirects, exact CSS/JS, sitemap, noindex and 404 checks. Verified mobile photo heights, editable EX35 selection and equal desktop maps. [Receipt and rollback](tools/launch/2026-12-25-ux-release.json).
- Next: Ember should reconcile the exported components in Pencil. Request tests were offline. Real email delivery remains unverified.

### 2026-12-10 — Codex — Match map column heights
- Changed: `assets/showroom-visit.css` stretches both desktop cards to matching top/bottom edges and lets the partner map fill the remaining height. Rebuilt the visit page’s CSS version; published https://heatcrafter.com/schedule-a-visit/#showroom-map.
- Check: both live cards measure 609.99px high at 1280px; 390px retains compact stacked maps with no overflow. Builder idempotency, 90-page integrity and full apex/www release checks passed. Worker `c34b33ae-7928-46e5-bc1e-b83e6ef4df41`; receipt in `tools/launch/2026-12-10-map-heights-release.json`.
- Next: Ember should preserve this sizing when reconciling Pencil. Existing Google rating snapshot and untested form receipt notes still apply.

### 2026-12-10 — Codex — Shaded partner card emphasizes Google reviews
- Changed: https://heatcrafter.com/schedule-a-visit/#showroom-map now emphasizes Chimney Monkey’s verified 4.9 stars / 1,120 Google reviews in a smaller warm shaded card; HeatCrafter’s map remains primary. Snapshot is visibly dated December 10, 2026 and links to Google. Maintained in the showroom template/CSS.
- Check: Google listing rechecked directly; desktop/390px review and 90-page source checks passed. Live DOM confirms both map sizes, background, review count and all three cleaned photos loaded. Worker `1f2e10f3-c0c2-47c3-953b-300cb0566293`; release receipt records verification.
- Next: Refresh the dated rating snapshot when updating this page; it is not an automatic Google feed. Ember: reconcile this refinement in Pencil before export. Form receipt remains untested.

### 2026-12-10 — Codex — Both showroom maps and natural photo cleanup live
- Changed: published both maps on https://heatcrafter.com/schedule-a-visit/#showroom-map, with HeatCrafter larger and Chimney Monkey smaller, per Art. Added three lightly cleaned photo siblings while preserving originals; maintained in `templates/showroom-visit.html` and `assets/showroom-visit.css`.
- Check: desktop/mobile visual review, 90-page source and offline form checks, exact live photo bytes, plus full release checks on apex/www passed. Receipt: `tools/launch/2026-12-10-showroom-maps-photos-release.json`; Worker `548af06a-e85d-4daf-a512-36cfab8c8515`.
- Next: Ember should reconcile the visit page in Pencil before re-export. Actual inbox/attachment receipt remains untested; no test email was sent.

### 2026-12-10 — Codex — Logo previews on shared links
- Changed: published a 1200×630 card using the original logo/wordmark, plus static Open Graph and Twitter metadata on every page. `tools/apply-share-metadata.py` preserves this after exports; artwork source is `templates/share-card.html`. Worker: `5a67608d-3318-4a2f-b5b7-5e2329449458`; receipt: `tools/launch/2026-12-10-share-release.json`.
- Check: 90 source pages passed metadata/integrity checks; live crawler requests to home, visit and EX35 on apex/www receive the logo metadata and exact image bytes. Both hosts passed 85 page, 130 redirect, 12 sitemap alias, XML and 404 checks. No real social message or form email was sent.
- Next: Art explicitly approved PRs #11/#12; #11 merged and this entry accompanies the approved #12 consolidation. Older messaging previews can remain cached; actual inbox receipt is still untested.

### 2026-12-10 — Codex — Animated logo badge live, mobile verified
- Changed: Art explicitly requested live publication. Deployed Worker `37087bbb-6d47-4c5c-a539-21bf6f5c0510` with the logo-inspired animated EX35 badge. Fixed header branding wrapping/clipping at 320px in `assets/responsive.css`, with refreshed CSS versions across pages. Receipt: `tools/launch/2026-12-10-logo-release.json`.
- Check: live 320px and 390px layouts have no horizontal overflow; logo and badge text fit. Local mobile menu reaches the visit form; input sizing and reduced-motion animation passed. Both live hosts pass 85 pages, 130 redirects, 12 sitemap aliases, exact XML and true 404 checks. Actual form email receipt remains untested.
- Next: PR #11 merge was again rejected by automatic approval review because it requires explicit approval for that documentation PR. PR #12 contains the published source and mobile fix but also remains unmerged; obtain explicit merge approval for both. Production is already updated; do not overwrite it with older main.

### 2026-12-10 — Codex — Logo-inspired burning badge concept
- Changed: EX35 local preview uses the original bear-and-flame logo artwork, reuses the header’s gold illumination with unique SVG IDs, and keeps “Burning now” as live Inter text. Maintained by `tools/apply-burning-badge-preview.py`; no new production deployment.
- Check: desktop and 390px visual review, one brief 3.6-second ignition then a still state, reduced-motion behavior, unique SVG IDs, builder idempotency and 90-page integrity check passed.
- Next: Art reviews this concept before publication. The live showroom form remains verified. Release-documentation PR #11 was blocked from merging by automatic approval review pending explicit approval; this concept branch builds on that receipt.

### 2026-12-10 — Codex — Showroom form published to production
- Changed: merged PR #10 and deployed Worker version `5c05e14a-643e-4eac-98a4-8c96abb124a0`. Live form: https://heatcrafter.com/schedule-a-visit/#request-visit. EX35 has the readable “Burning now” badge. Release receipt: `tools/launch/2026-12-10-showroom-release.json`.
- Check: apex and www each passed 85 page checks, 130 redirects, 12 sitemap aliases, exact XML and real 404; source/offline form tests passed. Email/attachment receipt is still untested. The verifier now expects the approved Chimney Monkey destination on the visit page.
- Next: Art disliked the tag after publication and asked to consider the existing logo style/animation. Explore a local logo-inspired revision before another publication; preserve the live form. Prior Worker version was `3287c46f-5dd8-4512-ba11-c3b877d75afb`.

### 2026-12-10 — Codex — Make Burning now wording explicit
- Changed: EX35 review badge now reads “Burning now” in larger Inter text (16px desktop, 15px mobile), with explicit text color and block layout. The post-export helper preserves it.
- Check: desktop/mobile browser rendering and 90-page integrity checks. This revises only the EX35 sample; existing catalog seals are preserved.
- Next: review the direct EX35 local preview. Art subsequently authorized live publication on Dec 10; deployment is in progress.

### 2026-12-10 — Codex — Native badge typography and showroom request form
- Changed: replaced the EX35 raster badge with Inter text and the existing flame paths; added the appointment page, template, styles, script and three existing showroom photos. Requests use Chimney Monkey form 27280 with HEATCRAFTER attribution, per Art. [PR #10](https://github.com/fullyeqpd/heatcrafter/pull/10) remains unmerged.
- Check: 90-page integrity check; desktop/mobile visual review; catalog status and inactive transitions; offline request/response and validation tests (`node tools/test-showroom-visit.js`). No real email sent; verify receipt and optional attachment before production rollout.
- Next: Art reviews badge and form; explicit merge approval is still required by automatic approval review. Ember: reconcile both components in Pencil; see newest relay note. Cloudflare production is unchanged.

### 2026-12-10 — Codex — Round burning badge on EX35 preview
- Changed: circular flame artwork and one image-overlay badge on [Enviro EX35](https://fullyeqpd.github.io/heatcrafter/fireplace-insert/gas-fireplace-insert/enviro-ex35/), with obsolete hero status rows removed and the desktop price wrapping corrected. Export helper preserves it; search index reflects only EX35's text changes.
- Check: 90-page source/link/noindex validation; phone, tablet, desktop image loading and placement; helper idempotency. Ember: preserve this one-page treatment during re-export; Pencil source has not been changed.
- Next: Art reviews the screenshots and approves merging PR #10 to publish the GitHub Pages sample; automatic approval review blocked the merge pending that approval. Cloudflare production is not part of this preview release.

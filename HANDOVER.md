# HeatCrafter handover

## Current state

- GitHub Pages is the review preview: https://fullyeqpd.github.io/heatcrafter/.
- heatcrafter.com and www serve a separate Cloudflare construction release; merging main does not deploy production.
- Keep noindex, the construction notice, and existing product holds until their separate review.
- Live-text round “Burning now” badge and showroom visit form are prepared in [PR #10](https://github.com/fullyeqpd/heatcrafter/pull/10); Art explicitly authorized live publication on Dec 10; deployment and verification are in progress.
- Visit requests reuse Chimney Monkey CF7 form 27280 to Contact@chimneymonkey.com, with SOURCE: HEATCRAFTER prefixed to the message. Actual delivery has not been tested.
- The badge is maintained by `tools/apply-burning-badge-preview.py`, included in `tools/prepare-site.py`.
- Charlie's catalog issue [#1](https://github.com/fullyeqpd/heatcrafter-products/issues/1) covers 22 active products; Ember has added catalog-driven labels and the Millivolt page to preview; held routes and remaining content decisions still need review.
- Read `AGENTS.md`, `NOTES-FOR-CODEX.md`, and `NOTES-FOR-CLAUDE.md` before changes. Prior implementation logs remain intact in `REVIEW-FINDINGS.md` and both relay files.
- Ember's Dec 10 note identifies existing homepage/reviews class loss on a full prepare run; preserve those pages' layout classes when rebuilding. That separate pipeline debt remains open.

## Log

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

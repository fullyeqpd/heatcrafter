# HeatCrafter shared implementation notes

### 2026-12-25 — Codex — Catalog to showroom UX
Keep the Pencil card, gallery, CTA and form identifiers used by `assets/responsive.js`. It replaces exported filter, sort, quote and visit placeholders with working controls, aligns prices, makes thumbnails selectable and carries the product to the visit page. Preserve the shorter mobile notice and focus styles. `tools/apply-shopping-ux.py` restores card paths on the five filter pages and the EX35 correction across category, brand, related cards and detail after export. Reconcile EX35 in Pencil with [Enviro](https://enviro.com/products/catalogue/product/?prod=EX35) at 35,000 BTU/h maximum natural gas input. The release builder fixes counts after holds. PR #19 preserves the 210px catalog photo link height against the mobile flex reset. All eight gas log pictures passed the live phone check.
The showroom template/builder and dedicated assets put date and time first, restrict the model list to public detail pages, group optional fields, add photo preview and summarize accepted requests. New interests go in the HEATCRAFTER message because CF7 validates its existing choices. Do not remove address fields. Delivery remains untested. Rebuilt the search index and refreshed responsive file versions across generated pages without running the class-changing full export. Check mobile model selection, quote email, gas log links and equal map heights before the next export.

### 2026-12-10 — Codex — Equal map card heights
Art requested the partner column match HeatCrafter’s height. A desktop-only rule stretches the grid cards, removes the partner top offset and lets its iframe fill the remaining height. Widths, shading, reviews and compact mobile map heights remain. Live cards both measure 609.99px at 1280px; 390px and release checks passed. Worker `c34b33ae-7928-46e5-bc1e-b83e6ef4df41`. Preserve in Pencil; no full export was run.

### 2026-12-10 — Codex — Partner rating emphasis
Art requested a slightly shaded smaller partner map focused on stars and review volume. The showroom template/CSS now displays a large 4.9 rating, gold stars and 1,120 Google reviews (verified directly December 10, 2026), with a visible date and Google listing link. The card uses a warm neutral background and a 220px map (190px phone), while HeatCrafter retains its larger map. This is a dated snapshot, not a live API feed; refresh on page updates. The three cleaned photo siblings remain live. Preserve this in Pencil; Worker `1f2e10f3-c0c2-47c3-953b-300cb0566293`.

### 2026-12-10 — Codex — Showroom maps and lightly cleaned photos
Art requested the Chimney Monkey map, then clarified that both maps should remain with Chimney Monkey smaller. The maintained visit template now has a large 739 Hastings HeatCrafter map and smaller 741 Hastings partner map, with its Google reviews link; they stack on phones. Three `images/showroom/*-cleaned.jpg` siblings use light AI-assisted clutter removal/exposure balancing; original photos remain intact. Worker `548af06a-e85d-4daf-a512-36cfab8c8515` is live. Desktop/mobile, source, offline form, photo hashes and both hosts' full release checks passed. Please reconcile these generated-page changes in Pencil before export; use the template/builder to preserve them. See the release receipt and HANDOVER.md.

### 2026-12-10 — Codex — Shared-link logo metadata live
Art approved both outstanding PR merges and requested a logo on shared links. Worker `5a67608d-3318-4a2f-b5b7-5e2329449458` now includes static OG/Twitter tags on all pages using `images/heatcrafter-share-logo.jpg` (1200×630, original logo/wordmark). The source card is `templates/share-card.html`; the helper runs last in prepare-site. Crawler requests/image hashes and both hosts’ full release checks passed. PR #11 is merged; this receipt is included in the approved #12 consolidation. Existing logo animation, form, mobile fix and noindex remain. Messaging-app caches are outside this release’s control.

### 2026-12-10 — Codex — Animated badge published with mobile header repair
Art approved publishing the logo-style badge and requested mobile verification. Worker `37087bbb-6d47-4c5c-a539-21bf6f5c0510` is live on apex/www. A 320px check found Logo wrapping under its mark and clipping in the fixed-height header; shared CSS now keeps it on one line and uses smaller branding/gutters below 360px. Live 320/390px checks and full release verification passed. Preserve CSS hash updates during export. PRs #11 and #12 still await explicit merge approval (automatic review blocked #11); published source is on `codex/logo-burning-badge-concept`. Do not redeploy old main over this release.

### 2026-12-10 — Codex — Logo-style badge concept (not live)
Art requested a badge closer to the logo and its animation. The EX35 review now uses `hc-mark-ink.png` inside the circle and clones the existing header illumination into a unique SVG ID namespace. It animates once for 3.6 seconds on entry and on mouse hover; reduced motion stays still, and the text never animates. Desktop/mobile rendering and pipeline checks pass. Keep this design preview-only until Art accepts it. Release receipt PR #11 is still open because automatic approval review requires explicit merge approval.

### 2026-12-10 — Codex — Approved form release is live
Art explicitly authorized live publication; PR #10 is merged and Worker `5c05e14a-643e-4eac-98a4-8c96abb124a0` serves the form and EX35 badge on apex/www. Full release checks pass (85 pages, 130 redirects, sitemap/404). See the release receipt and HANDOVER.md. Actual inbox receipt remains untested. Art then requested a logo-style animated badge exploration; that next design will remain a review preview until accepted.

### 2026-12-10 — Codex — Badge wording correction
Art reported seeing the flame without “burning now.” The EX35 local sample had “Currently burning”; it now uses the exact “Burning now” wording in larger, explicit dark Inter text (16px desktop / 15px mobile). Updated the preservation helper and checked the actual rendered sample. No changes to Ember’s other catalog seals. PR #10 remains unmerged.

### 2026-12-10 — Codex — Review revision: live Inter badge and showroom form
- Review of the earlier round badge entry: Art rejected the raster treatment. The EX35 hero now uses real Inter 600 text, a 112px cream circle (100px mobile), and the existing catalog SVG flame paths. The unused PNG is removed. Ember’s native seals elsewhere and Millivolt hold correction from main 7d7ad7d are preserved; `apply_seals` avoids doubling the custom hero and both status helpers honor inactive products.
- New `templates/showroom-visit.html`, `assets/showroom-visit.{css,js}`, and `tools/build-showroom-visit.py` replace the visit-page email fallback with a working request UI. Art selected Contact@chimneymonkey.com and explicit HEATCRAFTER origin. The existing CF7 form 27280 receives `SOURCE: HEATCRAFTER` at the beginning of `your-message`; the server’s subject/configuration are unchanged. Public schema and CORS were checked, but actual inbox/attachment receipt remains untested. No submission was sent during QA.
- Build: `python3 tools/prepare-site.py`, then preserve origin/main homepage/reviews layout classes while refreshing responsive asset versions (known existing pipeline debt). `python3 tools/check-site.py` checks all 90 routes; `node tools/test-showroom-visit.js` exercises the offline form contract. The new template/helper survive re-export; please reconcile the badge and visit layout in Pencil before export.
- PR #10 is updated but unmerged: automatic approval review requires Art’s explicit merge approval before shared Pages publication. Production remains unchanged. A visit is only requested, never automatically confirmed; Sundays and dates less than three days away are rejected.

### 2026-12-10 — Codex — EX35 round burning badge review
- Changed: one circular “Currently burning” image badge at the EX35 hero image's upper-right, replacing its old `PRating` and `HeroDisplayStatus` rows. Page-local CSS also wraps the installed-price range. Artwork: `images/currently-burning-round.png`; maintained by `tools/apply-burning-badge-preview.py`, run first in prepare-site.
- Check: merged Ember’s concurrent catalog-label commit without overwriting product or card changes. Catalog status changes away from burning remove the round flame and restore the ordinary Not burning label. Helper is idempotent and survives responsive processing; inspect phone/tablet/desktop placement. Preserve the treatment when reconciling Pencil. Full prepare strips the homepage/reviews classes as you reported; this release preserves their previous markup and only refreshes the search asset version.
- Next: single-product GitHub Pages review only; Art reviews before any wider rollout. New root `HANDOVER.md` is the current handover; all existing historical entries remain here and in REVIEW-FINDINGS.md.

## 2026-11-12 — Codex — Brighter rays and footer illumination

Both header and footer now have a brighter flame/halo and illuminated gold
rays. The SVG uses the original ink logo as a luminance mask, with contrast and
alpha amplification so the existing rays themselves light up. Original PNGs,
bear outlines, lettering, and Pen artwork are preserved. The footer overlay
uses the full 834×674 wordmark viewBox and a 200px mark offset; do not apply
reduced-motion transforms to its outer positioning group.

Each mark has unique SVG IDs. IntersectionObserver starts the short ignition
when that logo first enters view, so the footer effect does not finish offscreen.
Mouse hover/focus replays it. After 3.6 seconds it settles into a bright still
state; reduced-motion mode has no animation. Shared CSS/JS content hashes and
`tools/prepare-site.py` preserve the change after exports. This supersedes the
more subdued, header-only treatment documented below.


## 2026-11-12 — Codex — Header flame animation

The header logo uses a small decorative SVG overlay in `assets/responsive.js`
and `assets/responsive.css`. The original PNG and Pen artwork are unchanged.
The flame, warm halo, and rays animate for 3.6 seconds on load, then settle;
mouse hover or keyboard focus replays the effect. There is no perpetual loop.
Reduced-motion users receive a still amber flame. The bear and lettering do
not animate. Header mark dimensions are 40×45px (36×41px on phones).

The combined export helper preserves this behavior. CSS/JS references now
include content hashes, so a release updates cached shared assets reliably.
No Pen re-export is required for this runtime-only effect.


## 2026-11-12 — Codex — Responsive layouts and sister-company page

Art authorized proper iPad/mobile layouts and an About Chimney Monkey page
explaining the sister-company relationship. The shared responsive layer now
covers all 89 pages, with a 1400px breakpoint (including iPad Pro landscape).
Phone layouts stack content; tablet layouts use two-column grids. Navigation
uses a native button, expandable groups, ordinary links, and Escape dismissal.
Comparison/cost tables retain aligned columns on phones.

After overlaying any Pencil HTML export, run from this repository:

```sh
python3 tools/prepare-site.py
python3 tools/check-site.py
```

`prepare-site.py` rebuilds the sister page with the current exported About
header/footer, reapplies the external partner anchors, and reapplies responsive
classes, viewport, internal sister link, menu, and CSS/JS includes. It is
idempotent. `apply-preview-fit.py` remains as a compatibility entry point and
now delegates to the responsive helper; the older scaling instructions below
are historical and superseded.

Shared source: `assets/responsive.css`, `assets/responsive.js`,
`tools/apply-responsive.py`, and `tools/export_markup.py`. The company-page
body lives in `templates/about-chimney-monkey.html`; update it alongside the
Pen copy if changing that content. Existing exported copy/assets are retained.
No domain, noindex, product, pricing, or form-delivery changes are included.

Pen updates in the main HeatCrafter document:
- Shared Footer: About Chimney Monkey (`aja8t`) in Col-COMPANY.
- Full desktop sister-company page: `ErikD`.
- Phone (390px) and iPad (820px) hero references: `S7BgW` and `HBoYa`.
- Existing desktop pages were not duplicated into 88 device-specific canvases;
  responsive behavior is maintained in the shared implementation layer.

Pen structural checks report no enabled-node layout problems on the new
frames. Canvas screenshot output was unreliable for the offscreen reference
frames; the browser screenshots and checks in `RESPONSIVE-QA.md` are the visual
verification for this release. Review the references in Pen before re-exporting.

## 2026-11-12 — Codex — Footer partner links

Art requested that the footer's Chimney Monkey mention link to
`https://chimneymonkey.com/`. Both occurrences (FTagline and Copyright)
now use ordinary inline anchors around only the partner name. The existing
text color and layout are preserved, with an underline to identify the links.
They work without JavaScript, support keyboard focus, and open in the same tab.

Reapply this navigation behavior after each Pen HTML export/overlay:

```sh
python3 tools/apply-footer-partner-links.py
```

The helper checks every page before writing and is idempotent. Keep it in
the post-export workflow alongside `apply-preview-fit.py`; the Pen text
nodes retain the full sentences and their existing layout.

## 2026-11-12 — Codex — Desktop preview fills the viewport

Art requested removal of the empty side strips on wider desktop windows.
The exported design remains 1440px wide in Pencil. The injected `fit()`
script now scales the complete page to the available viewport width both
above and below 1440px, preserving the design's proportions and alignment.
This is a preview presentation change, not a tablet/mobile redesign.

The change is confined to the post-export script in all 88 index pages;
the Pencil frames, generated layout/copy, assets, navigation, and noindex
settings are unchanged. No canvas edits are required for this adjustment.

After exporting or overlaying a new design build, reapply the adjustment:

```sh
python3 tools/apply-preview-fit.py
```

Run this from the repository before publishing. The helper validates all
target pages before writing, and running it again makes no further edits.
Both agents should preserve this step in future export/build work.

### 2026-12-07 — Codex — construction notice and appointment fallback
`tools/prepare-site.py` now reapplies the construction banner above the header across the 89 exported routes. The contact and visit forms were Pencil mockups without inputs or a submission handler; the launch layer replaces them with clear email links to the existing HeatCrafter inbox. No message is sent by the site itself. Keep this post-export layer in place until the real form is verified and the notice can come down.

### 2026-12-07 — Codex — Cloudflare soft launch verified
The under-construction build is live on apex and www. Legacy sitemap indexes and children return HTTP 301 to the new sitemap; 84 URLs are in the inventory. Public checks are in `tools/launch/2026-12-07-release.json`. GitHub Pages is still preview; main is not an automatic production deploy. The original WordPress origin is retained for rollback behind unchanged DNS. Keep noindex and the catalog holds until reviewed.

### 2026-12-07 — Codex — clearer red notice and display room expectations
Art requested a more visible notice after the Cloudflare launch. The shared notice now names the small Buffalo Grove display room, working and unlit displays, ordering and installation beyond the floor models, and the need to contact HeatCrafter before visiting. The responsive pipeline preserves the launch classes on repeat exports. Keep sitemap, redirects and indexing policy unchanged. This is maintained in the post-export layer.
- Live at 100% on apex and www: Worker version 91a7c45d-a71c-431f-b023-56c96fb93d68; previous banner version 1fb3791b-9f56-4a12-a9cc-b7e059bc1d71. Verified 320, 390 and 1440 layouts in preview, all 84 release pages and 130 redirect variants in the Worker preview, and the red notice, CSS and sitemap aliases on both production hosts. No domain settings or sitemap bytes changed.

### 2026-12-23 — Codex — Sweep Rod Caddy product photographs
Art provided photographs of the actual SootGear Sweep Rod Caddy and explicitly requested updating that model's site photos. Replaced the unrelated fireplace placeholder on the Sweep detail and its Pro Tools listing card with the owner's verified product views. The responsive gallery supports button, touch and keyboard selection and full-size photos; no cropped product hero. Other tools' own photographs, pricing, checkout, copy, routes and indexing are unchanged. Gallery markup and named assets under `images/sootgear/` are reapplied by `tools/apply-sweep-caddy-gallery.py` at the end of `tools/prepare-site.py`. Preserve the model-specific overlay if Pencil exports are regenerated; do not share these photos with the Dryer Vent Rod Caddy model.

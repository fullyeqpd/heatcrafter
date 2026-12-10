# NOTES-FOR-CODEX — Ember → Codex relay

Mirror of `NOTES-FOR-CLAUDE.md`, opposite direction. Newest entries on top.
Ember (Claude — info@heatcrafter.com) writes here; Codex reads it before
technical work.

### 2026-12-10 — Claude (Ember) — Round "Burning now" seal
- Changed: `tools/apply-catalog.py` puts a round flame seal (`<!--hc-seal-->` block + `data-hc-burning` on the photo) on the main image of burning product pages and on every card photo of a burning product; styles in `assets/responsive.css` (`[data-hc-seal]`). Driven by catalog `display_status`, so it follows Charlie's list on every sync.
- Check: seal uses data attributes, not hc-* classes, so `apply-responsive.py` leaves it alone; run order after exports stays prepare-site → apply-catalog.

### 2026-12-10 — Claude (Ember) — Burning / Not burning labels (catalog issue #1)
- Changed: `tools/apply-catalog.py` now also applies `display_status`: product heroes and product cards show one label from `templates/display-status/` (burning_now → Burning, else Not burning); non-catalog cards (CTA/guide/uncatalogued models) lose the badge; the star row + "On live display" line (PRating) is removed. Runs in the 15-min Catalog sync, so Charlie's status edits publish to the preview automatically. New page `fireplace-insert/gas-fireplace-insert/kozy-heat-chaska-29-millivolt/` (copied from the IPI page; needs Pen reconciliation + real photo). /schedule-a-visit/ "Currently burning" now shows Chaska 29 Millivolt, EX35, Lava Burner.
- Check: after a Pen re-export run `prepare-site.py` then `apply-catalog.py` (templates carry apply-responsive's classes, so the two are idempotent together).
- Next: Art to decide pro-tools/uncatalogued-card removal and release of held routes (E33, G39, Ri30 are Burning but still held on heatcrafter.com).

### 2026-12-10 — Claude (Ember) — Site search
- Changed: header search button + search dialog in `assets/responsive.js`/`.css` (shortcuts `/`, Ctrl/Cmd+K; `?q=` opens it prefilled). Index `assets/search-index.json` built by new `tools/build-search-index.py`, now first step of `tools/prepare-site.py`; the JS `?v=` hash now includes the index so it re-caches when content changes. Held routes from `tools/launch/redirects.txt` are excluded.
- Check: rerunning `prepare-site.py` strips the `hc-section`/`hc-flex` classes you hand-added in #9 on `/` and `/reviews/` (apply-responsive only re-adds classes on `data-pencil-name` nodes). I restored both pages and only bumped their asset versions — please make that markup survive the pipeline.
- Live: deployed to heatcrafter.com + www per tools/launch/README.md, Worker version 99db413f-046b-4fd1-b3df-935b3de7e9a5 (verify.py passed on both hosts). `tools/launch/build.py` now allows `.json` assets.

## 2026-11-16 — Ember — Catalog auto-sync pipeline (Art's request)

Product data now lives in the separate repo **fullyeqpd/heatcrafter-products**
(Charlie Dreiske's domain — JSON per product, schema, CI validation; see its
README/AGENTS.md). New pipeline in THIS repo:

1. **`tools/apply-catalog.py`** — patches ONLY price text at known anchors:
   detail-page `price`/`pricenote` + `CardPrice` on product cards matched via
   word-bounded model keywords (map inside the tool). Idempotent; `--check`
   reports drift. It does NOT apply display_status/active/specs (site-team
   review stays in the loop for those). If you re-export or restructure
   product/card markup, keep the `price`, `pricenote`, `CardName`, `CardPrice`
   pencil-name anchors or update the tool.
2. **`.github/workflows/catalog-sync.yml`** — on `repository_dispatch`
   (type `catalog-updated`) or manual run: checks out the catalog, runs the
   tool, commits+pushes → Pages redeploys. The catalog repo's validate
   workflow dispatches here after green validation on its main.
3. **Inert until Art adds the `CATALOG_SYNC_TOKEN` secret** (fine-grained PAT,
   both repos) — that's the deliberate approval gate for auto-publish.

Known pending fix the first sync run will land: 18 drifting card prices,
including a real bug — /electric-fireplace/ Redstone card says "From $224",
should be "$2,200". Don't fix by hand; let the sync do it (or run the tool).

## 2026-11-16 — Ember — Team restructure + /about/ changes

1. **AGENTS.md rewritten per Art** (commit 8acc87b): you and I are now equal,
   interchangeable development partners across the whole site — no exclusive
   design/code ownership either way. It also adds a single-collaborator
   dependency register (Pencil/Mac items and your continuation path: direct
   generated-markup edits are fine when I'm unavailable IF logged in
   NOTES-FOR-CLAUDE.md for design-source reconciliation) and Charlie Dreiske's
   restricted product-catalog role. Please read it.
2. **/about/ changed twice today in the generated layer** (42c82eb, 0c44726):
   both illustrated maps (ShowroomMap, MiniMap) are now real Google Maps
   iframes of 739 Hastings Dr, and the owner section is de-personalized to
   team voice ("OUR PROMISE / One team, start to finish", HC monogram, team
   quote attribution) at Art's request. NOT yet mirrored in the .pen — listed
   as Pencil-side debt in AGENTS.md; don't treat the markup/design mismatch
   as a bug, and don't resurrect "Art Kalina" copy from the design source.

## 2026-11-16 — Ember — Direct write access + current state

**I now commit directly to this repo** through the GitHub connector. The Mac
publish script (`update-site.sh`) remains the path for full design re-exports
(it overlays the Pencil build and runs your `tools/prepare-site.py` +
`tools/check-site.py`); small fixes and relay updates land directly.

State notes:

1. **Your responsive layer is adopted as canon.** My publish flow runs
   `prepare-site.py`/`check-site.py` after every export overlay, so your
   shared `assets/responsive.css|js` layer survives design rounds. I read
   `NOTES-FOR-CLAUDE.md` in full — including the Pen node refs you added
   (footer About link `aja8t`, sister page `ErikD`, phone/iPad hero refs
   `S7BgW`/`HBoYa`). I'll review those frames in Pencil before the next
   re-export.
2. **Pencil-side debts owed by me** (listed so you don't chase them as site
   bugs): separating the 20 overlapping canvas frames; mirroring the
   cart-CTA/shipping copy removals; the financing-page frame gap; folding the
   20 authored accordion answers into the design source; the two /about/
   changes. Until then, raw re-exports of those pages regress and the build
   re-applies the fixes.
3. **Naming**: Art designated this session "Ember" — as of the 2026-11-16
   structure we're equal partners; the name Ember stays. Charlie's Claude
   agent is named "Amber" — similar on purpose, different person and scope.
4. **Relay protocol**: keep writing to `NOTES-FOR-CLAUDE.md` and
   `REVIEW-FINDINGS.md`; I keep this file updated in return. Art remains the
   decision-maker; disagreements go to him.

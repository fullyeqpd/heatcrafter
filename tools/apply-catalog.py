#!/usr/bin/env python3
"""Apply the heatcrafter-products catalog to the generated site pages.

Patches ONLY plain-text price values at known data-pencil-name anchors:
  - each product's detail page: `price` (display) and `pricenote` (note)
  - every page: `CardPrice` of a product card whose `CardName` matches the product
Never touches markup, styles, images, copy, or any other field. Idempotent.

Usage: python3 tools/apply-catalog.py --catalog ../catalog [--check]
  --check  report drift but change nothing (exit 1 if drift found)

Also applies display_status (Charlie's issue #1 in heatcrafter-products, 2026-12-10):
each product card and product hero shows exactly one showroom label —
`burning_now` -> Burning, every other status -> Not burning — swapped in from
templates/display-status/*.html. Cards that match no catalog product (CTA,
guide and uncatalogued-model cards) lose the badge entirely. The old star row + "On live display" line (PRating) is removed so
nothing contradicts the label. `active: false` and specs are reported only.
"""
import argparse, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from export_markup import ExportMarkup, replace_ranges

# Distinctive, word-bounded match patterns for product cards (CardName variants).
CARD_MATCH = {
    "kozy-heat-chaska-29-millivolt": r"\bChaska 29\b.*\bMillivolt\b",
    "enviro-g39": r"\bG39\b",
    "enviro-ex35": r"\bEX35\b",
    "enviro-e33": r"\bE33\b",
    "enviro-q1": r"\bQ1\b",
    "enviro-ri30": r"\bRi30\b",
    "kozy-heat-chaska-29": r"\bChaska 29\b",
    "empire-blackburn-36": r"\bBlackburn 36\b",
    "modern-flames-redstone": r"\bRedstone\b",
    "dimplex-optimyst-aura": r"\bOptimyst\b",
    "stuv-6": r"Stûv ?6(?!\d)",
    "stuv-16": r"Stûv ?16\b",
    "real-fyre-chestnut-oak": r"\bChestnut Oak\b",
    "real-fyre-coastal-driftwood": r"\bCoastal Driftwood\b",
    "real-fyre-rugged-forest-split": r"\bRugged Forest\b",
    "real-fyre-split-oak-designer-plus": r"\bSplit Oak Designer\b",
    "grand-canyon-lava-burner-glowfire": r"\bLava Burner\b",
    "grand-canyon-aspen-birch": r"\bAspen Birch\b",
    "grand-canyon-red-oak": r"\bRed Oak\b",
    "grand-canyon-weathered-oak": r"\bWeathered Oak\b",
    "superior-traditional-with-enclosure": r"\bSuperior Traditional\b",
    "farmhouse-non-combustible": r"\bFarmhouse\b",
}

TEMPLATES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "templates", "display-status")

def card_product(name, products):
    return next((pid for pid, pat in CARD_MATCH.items() if pid in products and re.search(pat, name)), None)

def apply_display_status(html, products, page_pid):
    """Swap every card/hero status badge for the catalog's Burning / Not burning label."""
    tpl = {k: open(os.path.join(TEMPLATES, k + ".html")).read().strip()
           for k in ("card-burning", "card-not", "hero-burning", "hero-not")}
    burning = lambda pid: bool(pid) and products[pid].get("active", True) and products[pid].get("display_status") == "burning_now"
    text = lambda m: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m)).strip()
    # Whitespace-insensitive; templates carry the same hc-* classes apply-responsive.py assigns.
    same = lambda a, b: re.sub(r"\s+", " ", a) == re.sub(r"\s+", " ", b)
    p = ExportMarkup(html); edits = []
    # Art's EX35 round-badge preview replaces the standard hero label. If Charlie
    # changes its status, remove the flame and restore the ordinary catalog label.
    if page_pid == "enviro-ex35" and 'class="burning-preview-badge"' in html:
        if not burning(page_pid) or not products[page_pid].get("active", True):
            badge = next(n for n in p.nodes if n["attrs"].get("class") == "burning-preview-badge")
            edits.append((badge["start"], badge["end"], ""))
            price_row = p.named("PriceRow")
            edits.append((price_row["start"], price_row["start"], tpl["hero-not"]))
    for n in p.nodes:
        if n["name"] == "DisplayStatus" and "end" in n:
            card, name = n["parent"], ""
            while card is not None and not name:
                cn = next((c for c in p.nodes if c["name"] == "CardName" and card["start"] <= c["start"] < card.get("end", 0)), None)
                name = text(p.markup(cn)) if cn else ""
                card = card["parent"]
            pid = card_product(name, products)
            # Cards that aren't catalog products (CTA/guide cards, uncatalogued models) get no label.
            new = "" if not pid else tpl["card-burning" if burning(pid) else "card-not"]
            if not same(p.markup(n), new): edits.append((n["start"], n["end"], new))
        elif n["name"] == "HeroDisplayStatus" and "end" in n and page_pid:
            new = tpl["hero-burning" if burning(page_pid) else "hero-not"]
            if not same(p.markup(n), new): edits.append((n["start"], n["end"], new))
        elif n["name"] == "PRating" and "end" in n and "live display" in text(p.markup(n)).lower():
            edits.append((n["start"], n["end"], ""))
    return replace_ranges(html, edits) if edits else html

SEAL_RE = re.compile(r"<!--hc-seal-->.*?<!--/hc-seal-->", re.S)

def seal(n, size):
    """Round 'Burning now' sticker with a flame; ids unique per page."""
    return ('<!--hc-seal--><div data-hc-seal="%s" role="img" aria-label="Burning now in our Buffalo Grove display room">'
            '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">'
            '<circle cx="50" cy="50" r="48" fill="#BC4A26"/>'
            '<circle cx="50" cy="50" r="44.5" fill="none" stroke="#F6D9B8" stroke-width="1" opacity=".8"/>'
            '<path id="hc-seal-arc-%d" d="M50 50 m-34.5 0 a34.5 34.5 0 1 1 69 0 a34.5 34.5 0 1 1 -69 0" fill="none"/>'
            '<text fill="#FFF4E6" font-family="Inter,system-ui,sans-serif" font-size="12.5" font-weight="800" letter-spacing="1">'
            '<textPath href="#hc-seal-arc-%d" startOffset="0" textLength="214" lengthAdjust="spacing">BURNING NOW • BURNING NOW •</textPath></text>'
            '<g transform="translate(-24.6 -60.2) scale(.6)">'
            '<path fill="#FFD05D" d="M122 213 C108 213 102 203 104 189 C101 178 110 165 116 158 C113 153 115 148 117 145 C124 151 127 158 126 165 C131 162 132 158 131 154 C134 167 144 178 144 191 C146 204 136 213 122 213 Z"/>'
            '<path fill="#FFF4BF" d="M121 208 C112 204 113 196 117 190 C121 184 122 180 121 176 C131 184 128 190 132 195 C136 202 129 209 121 208 Z"/>'
            '</g></svg></div><!--/hc-seal-->') % (size, n, n)

def apply_seals(html, products, page_pid):
    """Put the round flame seal on the photo of every burning product (hero + cards)."""
    clean = SEAL_RE.sub("", html).replace(" data-hc-burning", "")
    burning = lambda pid: bool(pid) and products[pid].get("active", True) and products[pid].get("display_status") == "burning_now"
    text = lambda m: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m)).strip()
    p = ExportMarkup(clean); edits = []; count = 0
    def mark(img, size):
        nonlocal count
        count += 1
        edits.append((img["start"] + 4, img["start"] + 4, " data-hc-burning"))
        edits.append((img["open_end"], img["open_end"], seal(count, size)))
    if page_pid and burning(page_pid):
        img = next((n for n in p.nodes if n["name"] == "MainImage"), None)
        if img and 'class="burning-preview-badge"' not in p.markup(img): mark(img, "lg")
    for n in p.nodes:
        if n["name"] != "CardName" or not burning(card_product(text(p.markup(n)), products)): continue
        root = n
        for _ in range(6):
            root = root["parent"]
            if root is None: break
            img = next((x for x in p.nodes if root["start"] <= x["start"] < root.get("end", 0)
                        and x["tag"] == "div" and "url(" in x["attrs"].get("style", "")), None)
            if img:
                mark(img, "sm"); break
    return replace_ranges(clean, edits) if edits else clean

TEXT_RE = r'(class="hc-text[^"]*">)(\s*)([^<]*?)(\s*)(</div>)'

def set_anchor_text(html, anchor, new_text, start=0, window=None):
    """Replace the first hc-text content after data-pencil-name=anchor. Returns (html, old or None)."""
    m = re.search('data-pencil-name="%s"' % anchor, html[start:window and start + window or len(html)])
    if not m:
        return html, None
    pos = start + m.start()
    m2 = re.compile(TEXT_RE).search(html, pos)
    if not m2 or m2.start() - pos > 2000:
        return html, None
    old = re.sub(r"\s+", " ", m2.group(3)).strip()
    if old == new_text or old.startswith(new_text + " ·"):
        return html, new_text  # already canonical (suffixed copy is preserved)
    new = m2.group(1) + m2.group(2) + new_text + m2.group(4) + m2.group(5)
    return html[:m2.start()] + new + html[m2.end():], old

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", required=True, help="path to heatcrafter-products checkout")
    ap.add_argument("--site", default=".", help="site repo root")
    ap.add_argument("--check", action="store_true", help="report drift, change nothing")
    args = ap.parse_args()

    products = {}
    for f in sorted(glob.glob(os.path.join(args.catalog, "products", "*.json"))):
        p = json.load(open(f))
        products[p["id"]] = p
    if not products:
        sys.exit("no products found in catalog")

    changed_files, drift, errors, notes = set(), [], [], []

    # 1. Detail pages
    for pid, p in products.items():
        if not p.get("site_page"):
            continue
        page = os.path.join(args.site, p["site_page"], "index.html")
        if not os.path.exists(page):
            errors.append(f"{pid}: site_page {p['site_page']} missing on disk")
            continue
        html = orig = open(page).read()
        html, old = set_anchor_text(html, "price", p["price"]["display"])
        if old is None:
            errors.append(f"{pid}: no `price` anchor on {p['site_page']}")
        elif old != p["price"]["display"]:
            drift.append(f"{p['site_page']}: price {old!r} -> {p['price']['display']!r}")
        if p["price"].get("note"):
            html, old = set_anchor_text(html, "pricenote", p["price"]["note"])
            if old is not None and old != p["price"]["note"]:
                drift.append(f"{p['site_page']}: note {old!r} -> {p['price']['note']!r}")
        before = html
        html = apply_seals(apply_display_status(html, products, pid), products, pid)
        if html != before:
            drift.append(f"{p['site_page']}: showroom label -> {'Burning' if p.get('display_status') == 'burning_now' else 'Not burning'}")
        if html != orig and not args.check:
            open(page, "w").write(html)
            changed_files.add(page)
        if not p.get("active", True):
            notes.append(f"{pid}: active=false — page removal needs site-team action")

    # 2. Product cards on all pages
    pages = glob.glob(os.path.join(args.site, "**", "index.html"), recursive=True)
    for page in pages:
        html = orig = open(page).read()
        for m in re.finditer('data-pencil-name="CardName"', html):
            seg = html[m.start():m.start() + 1200]
            t = re.search(TEXT_RE, seg)
            name = re.sub(r"\s+", " ", t.group(3)).strip() if t else ""
            hit = card_product(name, products)
            if not hit:
                continue
            new_html, old = set_anchor_text(html, "CardPrice", products[hit]["price"]["display"],
                                            start=m.start(), window=6000)
            if old is not None and old != products[hit]["price"]["display"]:
                drift.append(f"{os.path.relpath(page, args.site)}: card {name!r} {old!r} -> {products[hit]['price']['display']!r}")
            html = new_html
        before = html
        page_pid = next((pid for pid, q in products.items() if q.get("site_page") and
                         os.path.normpath(os.path.join(args.site, q["site_page"], "index.html")) == os.path.normpath(page)), None)
        html = apply_seals(apply_display_status(html, products, None), products, page_pid)
        if html != before:
            drift.append(f"{os.path.relpath(page, args.site)}: card showroom labels")
        if html != orig and not args.check:
            open(page, "w").write(html)
            changed_files.add(page)

    for n in notes: print("NOTE:", n)
    for d in drift: print("DRIFT:" if args.check else "PATCHED:", d)
    for e in errors: print("ERROR:", e)
    print(f"{len(products)} products; {len(drift)} price value(s) "
          f"{'drifting' if args.check else 'patched'}; {len(changed_files)} file(s) "
          f"{'would change' if args.check else 'changed'}; {len(errors)} error(s)")
    if errors or (args.check and drift):
        sys.exit(1)

if __name__ == "__main__":
    main()

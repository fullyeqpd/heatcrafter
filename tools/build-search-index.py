#!/usr/bin/env python3
"""Build assets/search-index.json for the site search. Safe to rerun.

Reads every exported page, skips the shared header/footer/notice, and records
title, section, a short snippet, headings and body text for client-side
matching in assets/responsive.js. Routes held in tools/launch/redirects.txt
(models with unresolved copy/pricing) are left out so search never surfaces
them on production.
"""
from pathlib import Path
import html, json, re
from export_markup import ExportMarkup

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/search-index.json'
SKIP_NAMES = {'Header', 'Footer', 'Breadcrumb', 'Section/CrumbStrip', 'CrumbStrip', 'ProCrumb', 'Section/ProCrumb'}
SKIP_ROUTES = {'404', 'reviews'}  # no real content during construction

def held_routes():
    rules = ROOT / 'tools/launch/redirects.txt'
    if not rules.exists(): return set()
    held = set()
    for line in rules.read_text().splitlines():
        parts = line.split()
        if len(parts) == 3 and (ROOT / parts[0].strip('/') / 'index.html').is_file():
            held.add(parts[0].strip('/'))
    return held

def clean(text):
    text = html.unescape(re.sub(r'<[^>]+>', ' ', text))
    return re.sub(r'\s+', ' ', text).strip()

def px(v):
    try: return float((v or '').removesuffix('px'))
    except ValueError: return 0

def section(route):
    first = route.split('/')[0] if route else ''
    depth = route.count('/') + 1 if route else 0
    if first == 'brands': return 'Brand' if depth == 2 else 'Brands'
    if first == 'pro-tools': return 'Pro tool' if depth == 2 else 'Pro tools'
    if first == 'blog': return 'Project' if depth == 2 else 'Projects'
    if first.endswith('-fireplace-store'): return 'Location'
    if first.endswith('-fireplaces') or first == 'fireplace-by-room': return 'Room'
    if first == 'installation': return 'Installation'
    if first in ('fireplace-insert', 'gas-log-set', 'direct-vent-fireplace', 'electric-fireplace',
                 'water-vapor-fireplace', 'wood-burning-stove', 'outdoor-fireplace', 'fireplace-mantel'):
        leaf = route.split('/')[-1]
        return 'Fireplace type' if leaf in ('fireplace-insert', 'gas-log-set', 'gas-fireplace-insert',
            'wood-burning-fireplace-insert', 'vented-gas-log-set', 'ventless-gas-log-set') or depth == 1 else 'Product'
    if any(k in first for k in ('-vs-', 'explained', 'best-', 'ideas', 'guides')): return 'Guide'
    return 'Page'

def entry(path, route):
    raw = path.read_text()
    title = re.search(r'<title>(.*?)</title>', raw, re.S)
    title = clean(title.group(1)).replace(' — HeatCrafter', '').strip() if title else ''
    body = re.sub(r'<script.*?</script>|<style.*?</style>|<!-- hc-responsive-menu -->.*?<!-- /hc-responsive-menu -->', '', raw, flags=re.S)
    p = ExportMarkup(body)
    page = next((n for n in p.nodes if n['name'].startswith('Page/')), None)
    if not page: return None
    cut = [(n['start'], n['end']) for n in p.nodes
           if n['name'] in SKIP_NAMES or 'hc-launch' in n['attrs'].get('class', '')]
    def text_of(node):
        s, e = node['start'], node['end']; out, pos = [], s
        for a, b in sorted(cut):
            if b <= pos or a >= e: continue
            out.append(body[pos:max(a, pos)]); pos = max(pos, b)
        out.append(body[pos:e]); return clean(' '.join(out))
    def inside_cut(n): return any(a <= n['start'] < b for a, b in cut)
    texts = [n for n in p.nodes if 'font-size' in n['style'] and not inside_cut(n)
             and page['start'] <= n['start'] < page['end']]
    heads = [clean(p.markup(n)) for n in texts if px(n['style']['font-size']) >= 26]
    heads = [h for h in dict.fromkeys(heads) if 3 <= len(h) <= 120]
    snippet = next((clean(p.markup(n)) for n in texts
                    if 15 <= px(n['style']['font-size']) <= 22 and len(clean(p.markup(n))) >= 70), '')
    if len(snippet) > 180: snippet = snippet[:177].rsplit(' ', 1)[0] + '…'
    text = text_of(page)
    if len(text) > 1800: text = text[:1800].rsplit(' ', 1)[0]
    return {'t': title or (heads[0] if heads else route), 'u': route + '/' if route else '',
            's': section(route), 'd': snippet, 'h': ' · '.join(heads[:8]), 'x': text}

def main():
    held = held_routes(); items = []
    for path in sorted(ROOT.rglob('index.html')):
        rel = path.relative_to(ROOT)
        if rel.parts[0] in ('tools', 'templates', 'assets', 'images'): continue
        route = '/'.join(rel.parts[:-1])
        if route in held or route in SKIP_ROUTES: continue
        e = entry(path, route)
        if e: items.append(e)
    data = json.dumps(items, ensure_ascii=False, separators=(',', ':'))
    if not OUT.exists() or OUT.read_text() != data: OUT.write_text(data)
    print(f'Search index: {len(items)} pages ({len(held)} held routes skipped), {len(data)//1024} KB.')

if __name__ == '__main__':
    main()

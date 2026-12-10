#!/usr/bin/env python3
"""Preserve Art's one-product round status badge review after Pencil exports."""
from pathlib import Path
import re
from export_markup import ExportMarkup, replace_ranges

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'fireplace-insert/gas-fireplace-insert/enviro-ex35/index.html'
STYLE = '''<style id="hc-burning-badge-preview">
[data-pencil-name="ProductInfo"] { min-width: 0; }
[data-pencil-name="PriceRow"] { max-width: 100%; flex-wrap: wrap; }
[data-pencil-name="price"], [data-pencil-name="pricenote"] { max-width: 100%; white-space: normal !important; }
[data-pencil-name="MainImage"] { position: relative; }
.burning-preview-badge { position: absolute; top: 16px; right: 16px; width: 128px; height: 128px; object-fit: contain; border-radius: 50%; }
@media (max-width: 599px) { .burning-preview-badge { top: 12px; right: 12px; width: 108px; height: 108px; } }
</style>'''
BADGE = '<img class="burning-preview-badge" src="../../../images/currently-burning-round.png" alt="Currently burning" title="Currently burning in our Buffalo Grove showroom" width="128" height="128" decoding="async">'

html = original = PAGE.read_text()
# A later catalog change takes precedence over this visual review sample.
status_doc = ExportMarkup(html)
status = next((n for n in status_doc.nodes if n['name'] == 'HeroDisplayStatus'), None)
if status and 'Not burning' in status_doc.markup(status):
    print('EX35 round burning badge: skipped (catalog says Not burning)')
    raise SystemExit(0)
html = re.sub(r'<style id="hc-burning-badge-preview">.*?</style>\s*', '', html, flags=re.S)
html = re.sub(r'<img class="burning-preview-badge"[^>]*>', '', html)
doc = ExportMarkup(html)
hero = doc.named('Section/ProductHero')
main_image = doc.named('MainImage')
edits = [(main_image['close_start'], main_image['close_start'], BADGE)]
for node in doc.nodes:
    if hero['start'] < node['start'] < hero['end'] and node['name'] in ('PRating', 'HeroDisplayStatus'):
        edits.append((node['start'], node['end'], ''))
html = replace_ranges(html, edits)
html = re.sub(r'\n[ \t]+\n', '\n\n', html)
html = html.replace('</head>', STYLE + '\n</head>')
if html != original:
    PAGE.write_text(html)
print('EX35 round burning badge: ' + ('updated' if html != original else 'unchanged'))

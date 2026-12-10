#!/usr/bin/env python3
"""Preserve Art's EX35 badge review using the site's live Inter typography."""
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
.burning-preview-badge { position:absolute; top:16px; right:16px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:4px; box-sizing:border-box; width:112px; height:112px; padding:12px; border:1px solid #D8B396; border-radius:50%; background:#FBF8F2; color:#1C1917; text-align:center; }
.burning-preview-badge svg { display:block; flex:none; width:31px; height:39px; }
.burning-preview-label { display:block; color:#1C1917; font:600 16px/1.2 Inter,system-ui,sans-serif; letter-spacing:0; }
@media (max-width:599px) { .burning-preview-badge { top:12px; right:12px; width:100px; height:100px; padding:10px; gap:3px; } .burning-preview-badge svg { width:27px; height:34px; } .burning-preview-label { font-size:15px; } }
</style>'''
# Flame paths are the site's existing catalog-seal artwork; lettering is real text.
BADGE = '''<span class="burning-preview-badge" role="img" aria-label="Burning now in our Buffalo Grove showroom"><svg viewBox="100 143 47 72" aria-hidden="true" focusable="false"><path fill="#BC4A26" d="M122 213 C108 213 102 203 104 189 C101 178 110 165 116 158 C113 153 115 148 117 145 C124 151 127 158 126 165 C131 162 132 158 131 154 C134 167 144 178 144 191 C146 204 136 213 122 213 Z"/><path fill="#E0A458" d="M121 208 C112 204 113 196 117 190 C121 184 122 180 121 176 C131 184 128 190 132 195 C136 202 129 209 121 208 Z"/></svg><span class="burning-preview-label" aria-hidden="true">Burning<br>now</span></span>'''

html = original = PAGE.read_text()
doc = ExportMarkup(html)
status = next((n for n in doc.nodes if n['name']=='HeroDisplayStatus'), None)
if status and 'Not burning' in doc.markup(status):
    print('EX35 badge: skipped (catalog says Not burning)')
    raise SystemExit(0)
html = re.sub(r'<style id="hc-burning-badge-preview">.*?</style>\s*', '', html, flags=re.S)
doc = ExportMarkup(html)
html = replace_ranges(html, [(n['start'], n['end'], '') for n in doc.nodes if n['attrs'].get('class')=='burning-preview-badge'])
doc = ExportMarkup(html); main_image=doc.named('MainImage')
image_markup = re.sub(r'<!--hc-seal-->.*?<!--/hc-seal-->', '', doc.markup(main_image), flags=re.S)
html = replace_ranges(html, [(main_image['start'],main_image['end'],image_markup)])
doc=ExportMarkup(html);hero=doc.named('Section/ProductHero');main_image=doc.named('MainImage')
edits=[(main_image['close_start'],main_image['close_start'],BADGE)]
for n in doc.nodes:
    if hero['start']<n['start']<hero['end'] and n['name'] in ('PRating','HeroDisplayStatus'):
        edits.append((n['start'],n['end'],''))
html=replace_ranges(html,edits)
html=re.sub(r'\n[ \t]+\n','\n\n',html)
html=html.replace('</head>',STYLE+'\n</head>')
if html!=original: PAGE.write_text(html)
print('EX35 live-type badge: '+('updated' if html!=original else 'unchanged'))

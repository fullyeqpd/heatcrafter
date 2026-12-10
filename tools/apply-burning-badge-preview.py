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
.burning-preview-badge { position:absolute; top:16px; right:16px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px; box-sizing:border-box; width:128px; height:128px; padding:12px; border:1px solid #BDA77A; border-radius:50%; background:#FBF8F2; color:#1C1917; text-align:center; }
.burning-preview-emblem { display:block; position:relative; flex:none; width:55px; height:62px; }
.burning-preview-emblem img { display:block; width:100%; height:100%; object-fit:contain; }
.burning-preview-label { display:block; color:#1C1917; font:600 16px/1.2 Inter,system-ui,sans-serif; letter-spacing:-.25px; white-space:nowrap; }
@media (max-width:599px) { .burning-preview-badge { top:12px; right:12px; width:116px; height:116px; padding:10px; gap:5px; } .burning-preview-emblem { width:48px; height:54px; } .burning-preview-label { font-size:14px; } }
</style>'''
# Reuse the original brand mark and header illumination, rather than a new symbol.
BADGE = '''<span class="burning-preview-badge" role="img" aria-label="Burning now in our Buffalo Grove showroom"><span class="burning-preview-emblem"><img src="../../../images/hc-mark-ink.png" width="413" height="466" alt="" aria-hidden="true"></span><span class="burning-preview-label" aria-hidden="true">Burning now</span></span>'''
MOTION = '''<script id="hc-burning-badge-motion">
document.addEventListener('DOMContentLoaded', () => {
  const badge = document.querySelector('.burning-preview-badge');
  const mark = badge?.querySelector('.burning-preview-emblem');
  const source = document.querySelector('[data-pencil-name="Header"] .hc-logo-fire');
  if (!mark || !source) return;
  mark.insertAdjacentHTML('beforeend', source.outerHTML.replace(/hc-fire-\d+/g, 'hc-badge-fire'));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let timer;
  const ignite = () => {
    if (reduce.matches || badge.classList.contains('hc-logo-igniting')) return;
    badge.classList.add('hc-logo-igniting');
    timer = setTimeout(() => badge.classList.remove('hc-logo-igniting'), 3600);
  };
  reduce.addEventListener('change', () => {
    if (reduce.matches) { clearTimeout(timer); badge.classList.remove('hc-logo-igniting'); }
  });
  badge.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse') ignite(); });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      if (entries.some(entry => entry.isIntersecting)) { ignite(); observer.disconnect(); }
    }, { threshold:.35 });
    observer.observe(badge);
  } else ignite();
});
</script>'''

html = original = PAGE.read_text()
doc = ExportMarkup(html)
status = next((n for n in doc.nodes if n['name']=='HeroDisplayStatus'), None)
if status and 'Not burning' in doc.markup(status):
    print('EX35 badge: skipped (catalog says Not burning)')
    raise SystemExit(0)
html = re.sub(r'<script id="hc-burning-badge-motion">.*?</script>\s*', '', html, flags=re.S)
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
html=html.replace('</body>',MOTION+'\n</body>')
if html!=original: PAGE.write_text(html)
print('EX35 live-type badge: '+('updated' if html!=original else 'unchanged'))

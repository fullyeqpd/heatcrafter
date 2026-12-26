#!/usr/bin/env python3
"""Build the reviewed visit form inside the existing Pencil header/footer."""
from pathlib import Path
import re, hashlib
from html import escape, unescape
from export_markup import ExportMarkup, replace_ranges
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'schedule-a-visit/index.html';old=html=p.read_text()
body=(ROOT/'templates/showroom-visit.html').read_text().strip()
# Keep query parameters limited to actual public product pages.
holds = {line.split()[0] for line in (ROOT/'tools/launch/redirects.txt').read_text().splitlines()
         if line.endswith(' 302')}
options = []
for page in ROOT.rglob('index.html'):
    route = '/' + page.parent.relative_to(ROOT).as_posix() + '/'
    if route in holds:
        continue
    source = page.read_text()
    if 'data-pencil-name="ProductInfo"' not in source:
        continue
    doc = ExportMarkup(source)
    for title in doc.nodes:
        if title['name'] != 'PTitle' or title['parent']['name'] != 'ProductInfo':
            continue
        label = unescape(source[title['open_end']:title['close_start']].strip())
        interest = next((value for key,value in (
            ('/gas-fireplace-insert/', 'Gas inserts'), ('/gas-log-set/', 'Gas log sets'),
            ('/stuv-6/', 'Wood-burning inserts'), ('/stuv-16/', 'Wood stoves'), ('/electric', 'Electric fireplaces'),
            ('/water-vapor','Water vapor fireplaces'), ('/superior-traditional', 'Outdoor fireplaces'), ('/farmhouse-', 'Mantels')) if key in route), 'Other')
        options.append((label, page.parent.name, interest))
body = body.replace('<!-- visit-model-options -->', ''.join(
    f'<option value="{escape(slug)}" data-interest="{interest}">{escape(label)}</option>'
    for label,slug,interest in sorted(options)))
if '<!-- hc-showroom-start -->' in html:
    html=re.sub(r'<!-- hc-showroom-start -->.*?<!-- hc-showroom-end -->',lambda m:body,html,flags=re.S)
else:
    doc=ExportMarkup(html);start=doc.named('Section/CrumbStrip')['start'];end=doc.named('Footer')['start']
    html=replace_ranges(html,[(start,end,body+'\n')])
html=re.sub(r'<link data-showroom[^>]+>\s*','',html)
html=re.sub(r'<script data-showroom[^>]*></script>\s*','',html)
for asset in ('css','js'):
    version=hashlib.sha256((ROOT/f'assets/showroom-visit.{asset}').read_bytes()).hexdigest()[:10]
    tag=f'<link data-showroom rel="stylesheet" href="../assets/showroom-visit.css?v={version}">' if asset=='css' else f'<script data-showroom src="../assets/showroom-visit.js?v={version}" defer></script>'
    closing='</head>' if asset=='css' else '</body>'
    html=html.replace(closing,tag+'\n'+closing)
html=re.sub(r'<title>.*?</title>','<title>Request a Showroom Visit — HeatCrafter</title>',html,flags=re.S)
if html!=old:p.write_text(html)
print('Showroom visit page: '+('updated' if html!=old else 'unchanged'))

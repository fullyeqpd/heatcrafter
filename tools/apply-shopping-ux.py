"""Keep EX35 specifications consistent after a Pencil export."""
from pathlib import Path
from html import unescape
import json, re, unicodedata
from export_markup import ExportMarkup, replace_ranges

# https://enviro.com/products/catalogue/product/?prod=EX35 — Max Input BTU (NG)
root = Path(__file__).resolve().parents[1]
for page in root.rglob('index.html'):
    html = page.read_text()
    if 'data-pencil-name="FilterChips"' in html:
        # Reuse the exporter's destination table for real links on card images and names.
        routes = json.loads(re.search(r'var MAP=(.*?);var PREFIX', html)[1])
        html = re.sub(r' data-hc-detail="[^"]+"', '', html)
        links = []
        for node in ExportMarkup(html).nodes:
            if node['name'] != 'CardName':
                continue
            text = unescape(html[node['open_end']:node['close_start']])
            key = re.sub('[^a-z0-9]', '', unicodedata.normalize('NFKD', text).lower())
            path = routes.get(key, '').strip('/')
            if not path and page.relative_to(root).parts[0] == 'gas-log-set':
                # Some card names include a vent type that isn't in the exported map key.
                matches = [p.parent for p in (root/'gas-log-set').glob('*/*/index.html')
                           if all(word in re.findall(r'[a-z0-9]+', text.lower()) for word in p.parent.name.split('-'))]
                if len(matches) == 1:
                    path = matches[0].relative_to(root).as_posix()
            if path and (root/path/'index.html').is_file():
                pos = node['parent']['open_end'] - 1
                links.append((pos,pos,f' data-hc-detail="{path}/"'))
        html = replace_ranges(html, links)
        if html != page.read_text():
            page.write_text(html)
    if 'EX35' not in html:
        continue
    if page.parent.name == 'enviro-ex35':
        html = (html.replace('Up to 40,000 BTU · natural gas or LP',
                             '35,000 BTU/h max input (natural gas) · LP available')
                    .replace('Max output', 'Max input (natural gas)')
                    .replace('Up to ~40,000 BTU/hr', '35,000 BTU/h'))
    doc = ExportMarkup(html)
    changes = []
    for node in doc.nodes:
        if node['name'] != 'CardBody':
            continue
        children = {c['name']: c for c in node['children']}
        name, spec = children.get('CardName'), children.get('CardSpec')
        if name and spec and 'EX35' in html[name['open_end']:name['close_start']]:
            changes.append((spec['open_end'], spec['close_start'],
                            '35,000 BTU/h max input (natural gas)'))
    html = replace_ranges(html, changes)
    if html != page.read_text():
        page.write_text(html)

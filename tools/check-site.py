#!/usr/bin/env python3
"""Check export integrity, local links, and responsive entry points."""
from pathlib import Path
import re
from export_markup import ExportMarkup
ROOT=Path(__file__).resolve().parents[1]
pages=list(ROOT.rglob('index.html'))
for path in pages:
    text=path.read_text()
    if 'data-pencil-name="Page/' not in text:continue
    assert text.count('class="hc-launch-notice"')==1,path
    assert text.count('width=device-width')==1,path
    assert text.count('id="hc-mobile-nav"')==1,path
    assert text.count('class="hc-sister-footer"')==1,path
    assert 'document.body.style.zoom=w>=1400?w/1440:1;' in text,path
    assert 'noindex, nofollow' in text,path
    assert text.count('property="og:image"')==1,path
    assert text.count('name="twitter:card" content="summary_large_image"')==1,path
    assert 'https://heatcrafter.com/images/heatcrafter-share-logo.jpg' in text,path
    assert 'property="og:image:width" content="1200"' in text,path
    assert 'property="og:image:height" content="630"' in text,path
    for n in ExportMarkup(text).nodes:
        if n['tag'] not in ('a','link','script','img'):continue
        attr='src' if n['tag'] in ('script','img') else 'href'
        url=n['attrs'].get(attr,'')
        if not url or re.match(r'(?:https?:|mailto:|tel:|#|data:)',url):continue
        target=(path.parent/url.split('#')[0].split('?')[0]).resolve()
        assert target.exists(),f'{path.relative_to(ROOT)}: missing {url}'
assert 'class="hc-sister-page"' in (ROOT/'about-chimney-monkey/index.html').read_text()
for target in ('contact',):
    content=(ROOT/target/'index.html').read_text()
    assert 'class="hc-launch-contact"' in content and 'mailto:info@heatcrafter.com' in content,target
    assert 'data-pencil-name="FormSubmit"' not in content,target
visit=(ROOT/'schedule-a-visit/index.html').read_text()
assert 'id="showroom-visit-form"' in visit and 'Contact@chimneymonkey.com' in visit
assert 'class="hc-launch-contact"' not in visit
print(f'Checked {len(pages)} pages: responsive entry points, sister links, local targets/assets, and noindex preserved.')

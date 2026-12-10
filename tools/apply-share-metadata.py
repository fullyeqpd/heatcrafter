#!/usr/bin/env python3
"""Keep the existing brand logo in server-rendered link previews after exports."""
from pathlib import Path
import html, re

ROOT = Path(__file__).resolve().parents[1]
IMAGE = 'https://heatcrafter.com/images/heatcrafter-share-logo.jpg'
changed = 0
for path in sorted(ROOT.rglob('index.html')):
    text = original = path.read_text()
    if 'data-pencil-name="Page/' not in text:
        continue
    text = re.sub(r'\s*<!-- hc-share-start -->.*?<!-- hc-share-end -->', '', text, flags=re.S)
    title = html.unescape(re.search(r'<title>(.*?)</title>', text, re.S).group(1)).strip()
    route = path.relative_to(ROOT).as_posix().removesuffix('index.html')
    description = ('Request a visit to HeatCrafter’s Buffalo Grove fireplace showroom. Choose a preferred time; our team will contact you to confirm.'
                   if route == 'schedule-a-visit/' else
                   'Explore fireplaces, inserts and gas log sets at HeatCrafter’s appointment-only showroom in Buffalo Grove, Illinois.')
    tags = [('og:type','website'),('og:site_name','HeatCrafter'),('og:locale','en_US'),
            ('og:title',title),('og:description',description),('og:url','https://heatcrafter.com/'+route),
            ('og:image',IMAGE),('og:image:type','image/jpeg'),('og:image:width','1200'),('og:image:height','630'),
            ('og:image:alt','HeatCrafter bear-and-flame logo and Fireplace Showroom wordmark'),
            ('twitter:card','summary_large_image'),('twitter:title',title),('twitter:description',description),
            ('twitter:image',IMAGE),('twitter:image:alt','HeatCrafter bear-and-flame logo and Fireplace Showroom wordmark')]
    block = '\n<!-- hc-share-start -->\n' + '\n'.join(
        f'<meta {"name" if name.startswith("twitter:") else "property"}="{name}" content="{html.escape(value, quote=True)}">'
        for name,value in tags) + '\n<!-- hc-share-end -->'
    text = text.replace('</head>',block+'\n</head>')
    if text != original:
        path.write_text(text)
        changed += 1
print(f'Updated share metadata on {changed} pages.')

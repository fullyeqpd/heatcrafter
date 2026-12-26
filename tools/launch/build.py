"""Package only approved static paths for a reversible Pages soft launch."""
import filecmp, re, shutil, subprocess, sys, zipfile
from xml.sax.saxutils import escape
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from export_markup import ExportMarkup, replace_ranges
root=Path(__file__).resolve().parents[2]; here=Path(__file__).resolve().parent
# Keep noindex for this construction release. Product details on hold are excluded.
lines=[line.split() for line in (here/'redirects.txt').read_text().splitlines() if line.strip()]
assert len({src for src,_,_ in lines})==len(lines)
rules={}
for src,dst,status in lines:
    assert dst=='/sitemap.xml' or (root/dst.strip('/')/'index.html').is_file(),dst
    assert src!=dst and status in ('301','302')
    rules[src]=(dst,status)
    if src!='/' and src.endswith('/') and src.rstrip('/') not in rules: rules[src.rstrip('/')]=(dst,status)
assert all(dst not in rules for dst,_ in rules.values())
held={src.strip('/')+'/index.html' for src in rules if (root/src.strip('/')/'index.html').is_file()}
files=subprocess.check_output(['git','-C',str(root),'ls-files','-z']).decode().split('\0')
files=[p for p in files if (p=='index.html' or p.endswith('/index.html') and not p.startswith(('tools/','templates/')) or p.startswith(('assets/','images/'))) and p not in held]
assert len(files)+5 < 1000
asset_ext=('.png','.jpg','.jpeg','.svg','.webp','.gif','.avif','.js','.css','.woff','.woff2','.ico','.json')
hold_models=re.compile(r'\b(?:Blackburn\s*36|Enviro\s+(?:E33|G39|Ri30)|Chaska\s*29(?!\s*Millivolt))\b',re.I)
def remove_held_cards(html):
    nodes=ExportMarkup(html).nodes
    edits={}
    for n in nodes:
        if n['name']!='CardName' or 'close_start' not in n: continue
        if not hold_models.search(html[n['open_end']:n['close_start']]): continue
        card=n['parent']['parent']
        if card and 'end' in card: edits[card['start']]=(card['start'],card['end'],'')
    html = replace_ranges(html,edits.values())
    # The preview includes held models. Count the actual release cards even before JS loads.
    if edits and 'data-pencil-name="FilterChips"' in html:
        count = html.count('data-pencil-name="CardName"')
        html = re.sub(r'(data-pencil-name="(?:CMeta|SortLabel)"[^>]*>\s*)\d+(?= models)', lambda m:m[1]+str(count), html)
    if edits and 'Two sealed direct vent models' in html:
        html = html.replace('2 models · no existing fireplace needed', 'No existing fireplace needed')
        html = html.replace('Two sealed direct vent models — see them lit in our Buffalo Grove display room.', 'Ask our team about direct vent models for your home.')
        html = html.replace('2 models · by appointment', 'By appointment')
    return html
class Folder:
    def __init__(self, path):
        self.path=path
    def __enter__(self):
        self.path.mkdir(parents=True,exist_ok=True)
        return self
    def __exit__(self,*exc): return False
    def write(self, source, to):
        target=self.path/to
        target.parent.mkdir(parents=True,exist_ok=True)
        if not target.is_file() or not filecmp.cmp(source,target,shallow=False):
            shutil.copyfile(source,target)
    def writestr(self,name,text):
        target=self.path/name
        target.parent.mkdir(parents=True,exist_ok=True)
        if not target.is_file() or target.read_text()!=text:
            target.write_text(text)
out=Path(sys.argv[1])
expected=set(files)|{'404.html','sitemap.xml','robots.txt','_redirects','_headers'}
if out.is_dir():
    stale={str(p.relative_to(out)) for p in out.rglob('*') if p.is_file()}-expected
    assert not stale, sorted(stale)
with (zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=4) if out.suffix=='.zip' else Folder(out)) as z:
    for p in files:
        f=root/p
        assert f.is_file() and f.stat().st_size<25*1024**2,p
        if p.endswith('/index.html') or p=='index.html':
            html=f.read_text()
            assert 'Site under construction.' in html and 'noindex' in html,p
            z.writestr(p,remove_held_cards(html))
        else:
            assert f.suffix.lower() in asset_ext,p
            z.write(f,p)
    z.write(here/'404.html','404.html')
    urls = sorted('https://heatcrafter.com/'+p[:-len('index.html')] for p in files if p.endswith('index.html'))
    z.writestr('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + ''.join(f'  <url><loc>{escape(u)}</loc></url>\n' for u in urls) + '</urlset>\n')
    z.writestr('robots.txt','User-agent: *\nAllow: /\nSitemap: https://heatcrafter.com/sitemap.xml\n')

    z.writestr('_redirects',''.join(f'{src} {dst} {status}\n' for src,(dst,status) in rules.items()))
    z.writestr('_headers','/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n')
print(f'{len(files)} public files, {len(lines)} legacy or hold paths plus slash variants, {len(held)} detail routes held.')

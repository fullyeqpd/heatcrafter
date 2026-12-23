#!/usr/bin/env python3
"""Preserve the owner's real Sweep Rod Caddy photos after Pen exports."""
from pathlib import Path
from html import escape
import re
from export_markup import ExportMarkup, replace_ranges

ROOT=Path(__file__).resolve().parents[1]
PAGE=ROOT/'pro-tools/sweep-rod-caddy/index.html'
CATALOG=ROOT/'pro-tools/index.html'
PHOTOS=[
 ('standing','Standing caddy','Sweep Rod Caddy standing, showing its zipper, carry handle and shoulder strap'),
 ('loaded','With rods','Sweep Rod Caddy opened to show sweep rods stored inside'),
 ('front-back','Front and back','Front and rear views of the same Sweep Rod Caddy, lying flat'),
 ('webbing','Webbing','Close-up of the four rows of stitched accessory webbing'),
 ('top-buckle','Top closure','Close-up of the top closure, buckle, zipper and shoulder strap'),
 ('handle','Carry handle','Close-up of the rubber grip carry handle and stitched attachments'),
 ('pocket','Pocket','Open side pocket showing the hook-and-loop flap'),
 ('bottom-wrap','Bottom wrap','Reinforced bottom wrap opened to show its hook-and-loop fastening'),
 ('lining','Interior lining','Open caddy showing the yellow lining inside'),
]
def src(name,prefix='../../'):
 return prefix+'images/sootgear/sweep-caddy-'+name+'.webp'
def gallery():
 buttons=[]
 for i,(name,label,alt) in enumerate(PHOTOS):
  path=src(name)
  buttons.append(f'<button type="button" class="sweep-gallery-thumb" aria-label="{escape(label)}" aria-pressed="{str(i==0).lower()}" data-sweep-image="{path}" data-sweep-alt="{escape(alt)}"><img src="{path}" alt="" loading="lazy" decoding="async"><span>{escape(label)}</span></button>')
 name,label,alt=PHOTOS[0];path=src(name)
 return f'''<div data-pencil-name="pimg" id="sweep-gallery" style="width:560px; flex-shrink:0; min-width:0;" class="hc-fluid" role="group" aria-label="Sweep Rod Caddy product photos">
            <a class="sweep-gallery-main" id="sweep-gallery-open" href="{path}" target="_blank" rel="noopener" aria-label="Open full-size image: {escape(alt)}"><img id="sweep-gallery-photo" src="{path}" alt="{escape(alt)}" fetchpriority="high"></a>
            <div class="sweep-gallery-controls" aria-label="Choose a product photo">{''.join(buttons)}</div>
          </div>'''
STYLE='''<style id="sweep-gallery-css">
#sweep-gallery {box-sizing:border-box;max-width:100%}
.sweep-gallery-main {display:flex;align-items:center;justify-content:center;width:100%;height:clamp(360px,46vw,620px);border-radius:14px;overflow:hidden;background:#fff}
.sweep-gallery-main img {display:block;width:100%;height:100%;object-fit:contain}
.sweep-gallery-controls {display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;margin-top:12px}
.sweep-gallery-thumb {display:flex;flex-direction:column;align-items:center;gap:5px;width:100%;min-width:0;min-height:80px;padding:3px 3px 6px;border:2px solid #625a4d;border-radius:8px;background:#302b25;color:#f5f1ea;font:500 11px/1.15 Inter,system-ui,sans-serif;cursor:pointer;overflow:hidden}
.sweep-gallery-thumb img {display:block;background:#fff;border-radius:4px;width:100%;height:68px;object-fit:contain}
.sweep-gallery-thumb span {text-align:center;white-space:normal}
.sweep-gallery-thumb[aria-pressed="true"] {border-color:#e0a458;box-shadow:0 0 0 1px #e0a458}
.sweep-gallery-thumb:focus-visible,.sweep-gallery-main:focus-visible {outline:3px solid #E0A458;outline-offset:3px}
@media(max-width:900px){.sweep-gallery-main{height:clamp(360px,76vw,530px)}}
@media(max-width:599px){.sweep-gallery-controls{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:360px){.sweep-gallery-controls{grid-template-columns:repeat(3,minmax(0,1fr))}}
</style>'''
SCRIPT='''<script id="sweep-gallery-js">
(function(){
 const gallery=document.getElementById('sweep-gallery');
 if(!gallery)return;
 const photo=document.getElementById('sweep-gallery-photo'),open=document.getElementById('sweep-gallery-open');
 const thumbs=Array.from(gallery.querySelectorAll('.sweep-gallery-thumb'));
 const select=(button)=>{
  const src=button.dataset.sweepImage,alt=button.dataset.sweepAlt;
  photo.src=src;photo.alt=alt;open.href=src;open.setAttribute('aria-label','Open full-size image: '+alt);
  thumbs.forEach(item=>item.setAttribute('aria-pressed',String(item===button)));
 };
 thumbs.forEach((item,i)=>{
  item.addEventListener('click',()=>select(item));
  item.addEventListener('keydown',event=>{
   let next;
   if(event.key==='ArrowRight')next=(i+1)%thumbs.length;
   else if(event.key==='ArrowLeft')next=(i-1+thumbs.length)%thumbs.length;
   else if(event.key==='Home')next=0;
   else if(event.key==='End')next=thumbs.length-1;
   else return;
   event.preventDefault();thumbs[next].focus();select(thumbs[next]);
  });
 });
})();
</script>'''

# Current stock status explicitly approved by the owner.
STOCK='Currently out of stock. Next batch coming soon.'
def stock_status(html):
 return html.replace(STOCK+' · 30-day returns',STOCK+'<br>30-day returns').replace('Ships nationwide in 1–2 business days · 30-day returns · crew pricing on 5+', STOCK+'<br>30-day returns · crew pricing on 5+').replace('Buy Now — $196','Out of stock — $196')

def patch_page():
 original=PAGE.read_text()
 html=re.sub(r'<style id="sweep-gallery-css">.*?</style>\s*','',original,flags=re.S)
 html=re.sub(r'<script id="sweep-gallery-js">.*?</script>\s*','',html,flags=re.S)
 doc=ExportMarkup(html);hero=doc.named('ProdHero')
 img=next(n for n in hero['children'] if n['name']=='pimg')
 html=replace_ranges(html,[(img['start'],img['end'],gallery())])
 html=stock_status(html)
 # Allow the updated availability line to wrap on narrow screens.
 html=re.sub(r'(data-pencil-name="ship"[^>]*white-space:) nowrap',r'\1 normal',html,count=1)
 html=html.replace('</head>',STYLE+'\n</head>').replace('</body>',SCRIPT+'\n</body>')
 if html!=original:PAGE.write_text(html)

def patch_catalog():
 original=CATALOG.read_text();doc=ExportMarkup(original);card=doc.named('Tool-Sweep Rod Caddy')
 img=next(n for n in card['children'] if n['name']=='timg')
 new=f'''<div data-pencil-name="timg" style="background:#fff; background-image:url('{src('standing','../')}'); background-position:center; background-repeat:no-repeat; background-size:contain; box-sizing:border-box; flex-shrink:0; height:230px; width:100%" class="hc-fluid" role="img" aria-label="Sweep Rod Caddy standing"></div>'''
 # The Sweep card alone receives the matching availability label.
 body=original[card['start']:card['end']]
 if 'Buy Now' in body:
  body=body.replace('Buy Now','Out of stock',1)
 body=body[:img['start']-card['start']]+new+body[img['end']-card['start']:]
 html=replace_ranges(original,[(card['start'],card['end'],body)])
 if html!=original:CATALOG.write_text(html)

for name,_,_ in PHOTOS:assert (ROOT/'images/sootgear'/f'sweep-caddy-{name}.webp').is_file(),name
patch_page();patch_catalog()
print(f'Sweep Rod Caddy: updated gallery ({len(PHOTOS)} verified photos) and listing card.')

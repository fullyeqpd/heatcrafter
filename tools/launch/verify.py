import concurrent.futures, hashlib, json, re, subprocess, sys, time
from pathlib import Path
from urllib.parse import urlparse, urljoin
from xml.etree import ElementTree as ET
base=sys.argv[1].rstrip('/')
public=Path(sys.argv[2]) if len(sys.argv)>2 else Path('public-release')
def curl(route):
 proc=subprocess.run(['curl','-sS','--connect-timeout','8','--max-time','18','-w','\n%{http_code}\t%{redirect_url}\t%{content_type}',base+route],capture_output=True)
 if proc.returncode: raise RuntimeError((route,proc.stderr.decode()))
 body,meta=proc.stdout.rsplit(b'\n',1)
 n,loc,ctype=meta.decode().split('\t')
 return body,int(n),loc,ctype
rows=[l.split() for l in (public/'_redirects').read_text().splitlines()]
smap=[urlparse(x.text).path for x in ET.parse(public/'sitemap.xml').findall('.//{*}loc')]
def check(task):
 if isinstance(task,list):
  route,destination,wanted=task
  body,n,loc,ctype=curl(route)
  assert n==int(wanted) and loc==urljoin(base,destination),(route,n,loc,destination)
 else:
  route=task; body,n,loc,ctype=curl(route)
  if route=='/sitemap.xml': assert n==200 and 'xml' in ctype and body==(public/'sitemap.xml').read_bytes(),(route,n,ctype)
  elif route=='/test-unlisted-legacy-path/': assert n==404 and b'HeatCrafter' in body,(route,n)
  else:
   assert n==200 and b'Site under construction.' in body,(route,n)
   destination=b'mailto:Contact@chimneymonkey.com' if route=='/schedule-a-visit/' else b'mailto:info@heatcrafter.com'
   assert destination in body,(route,'contact destination')
   if route=='/contact/': assert b'hc-launch-contact' in body and b'FormSubmit' not in body,route
   if route=='/schedule-a-visit/':
    assert b'id="showroom-visit-form"' in body and b'Contact@chimneymonkey.com' in body and b'contact-forms/27280/feedback' in body,route
    assert b'hc-launch-contact' not in body and b'id="request-visit"' in body,route
 return task
def retry_check(task):
 last=None
 for delay in (0,1,3,6):
  if delay: time.sleep(delay)
  try: return check(task)
  except (AssertionError, RuntimeError) as err: last=err
 raise last
jobs=rows+smap+['/sitemap.xml','/test-unlisted-legacy-path/']
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for future in [ex.submit(retry_check,j) for j in jobs]: future.result()
print(json.dumps(dict(host=base,redirect_rules=len(rows),sitemap_aliases=sum(row[1]=='/sitemap.xml' for row in rows),live_pages=len(smap),xml_exact=True,notfound_404=True),indent=2))

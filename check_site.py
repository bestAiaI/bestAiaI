"""Run python3 check_site.py from repo root before publishing. Does not authorize scripts."""
from pathlib import Path
from html.parser import HTMLParser
import re, hashlib, base64, sys
class Doc(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.ids=set()
        self.scripts=[]
        self.code=None
        self.csp=''
        self.links=[]
        self.path=path
        self.feed=[]
        self.medals=[]
        self.raw=Path(path).read_text(encoding="utf-8")
        self.feed_html()
    def feed_html(self):
        super().feed(self.raw)
        self.close()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            if a['id'] in self.ids: errors.append((self.path,'duplicate',a['id']))
            self.ids.add(a['id'])
        if tag=='meta' and a.get('http-equiv','').lower()=='content-security-policy': self.csp=a['content']
        if tag=='a': self.links.append(a.get('href',''))
        if tag=='script' and a.get('type')!='application/json': self.code=''
    def handle_data(self,t):
        if self.code is not None: self.code+=t
    def handle_endtag(self,tag):
        if tag=='script' and self.code is not None:
            self.scripts.append("'sha256-"+base64.b64encode(hashlib.sha256(self.code.encode()).digest()).decode()+"'")
            self.code=None
errors=[]
docs={p:Doc(p) for p in ['index.html','bestmodel.html','bestsecurity.html']}
for p,d in docs.items():
    policy=re.search(r"script-src ([^;]+)",d.csp)
    if not policy or set(policy[1].split())!=set(d.scripts): errors.append((p,'review changed scripts and update CSP after verification',d.scripts))
    for url in d.links:
        f,_,anchor=url.partition('#')
        target=docs.get(f or p)
        if target and anchor and anchor not in target.ids: errors.append((p,'missing target',url))
bm=docs['bestmodel.html'].raw
home=docs['index.html'].raw
sec=docs['bestsecurity.html'].raw
order=re.findall(r'<strong>([^<]+)</strong>',bm.split('<div class="medals">')[1].split('<details id="pakiety">')[0])[:3]
if len(order)!=3 or order!=re.findall(r'class="bs-head"><span>[^<]+</span><h3>([^<]+)',sec)[:3]:errors.append('Check static provider order')
for name in order:
    if name not in home.split('href="bestmodel.html#narzedzia"')[1].split('</a>')[0]: errors.append(('missing platform',name))
for category in ['creation','engineering','agents','value']:
    winner=bm.split('id="rank-'+category+'"')[1].split('class="place p1"')[1].split('<strong>')[1].split('</strong>')[0]
    if winner not in home.split('href="bestmodel.html#rank-'+category+'"')[1].split('</a>')[0]:errors.append(('stale summary',category))
for category in ['creation','engineering','agents','value','popularity']:
    body=bm.split('id="rank-'+category+'"')[1].split('class="bmlist">')[1].split('</details>')[0]
    top=re.findall(r'<div class="(?:bmline[^"]*|poprow)"[^>]*><span>[123]</span><strong>([^<]+)</strong>.*?<b>([^<]+)</b>',body,re.S)[:3]
    card=home.split('href="bestmodel.html#rank-'+category+'"')[1].split('</a>')[0]
    listed=re.findall(r'<b>([^<]+)</b><small>([^<]+)</small>',card)
    if len(top)!=3 or [(m,v.removesuffix(' pkt')) for m,v in listed]!=top:errors.append(('TOP 3 mismatch',category))
for err in errors:print(err)
if errors:sys.exit(1)
print("OK: CSP, internal sections, podium, providers")

import json,re,requests,sys,bs4,concurrent.futures,hashlib
from pathlib import Path
from urllib.parse import urljoin
B=Path(__file__).resolve().parents[1];A=B/'assets'
items={};ids=[int(i) for i in sys.argv[2:]]
for k in ['keyboard','typing','programming','coins','pizza','calculator']:
 h=bs4.BeautifulSoup((A/(k+'.html')).read_bytes(),'html.parser');
 for a in h.select('a[href*="/free-stock-video/"]'):
  m=re.search(r'-(\d+)/$',a.get('href',''))
  if m:items[int(m[1])]=urljoin('https://mixkit.co/',a['href'])
(A/'clip-links.json').write_text(json.dumps(items,indent=2))
def process(i):
 p=A/f'{i}.html';clip=A/f'{i}.mp4'
 try:
  if not p.exists():
   r=requests.get(items[i],timeout=25);r.raise_for_status();p.write_bytes(r.content)
  ht=bs4.BeautifulSoup(p.read_bytes(),'html.parser');s=ht.get_text(' ',strip=True);j=s.find('Download');print(i,'FREE' if 'Free License' in s and not 'Restricted' in s else 'check',s[j-57:j+114],flush=True)
  if sys.argv[1]=='get' and 'Restricted' not in s and not clip.exists():
   opts=re.findall('https://assets.mixkit.co/videos/'+str(i)+'/[A-Za-z0-9_.-]+.mp4',p.read_text('utf8'));print('linked',i,list(set(opts))[:4]);
   for quality in ['1080','720','360']:
    u=f'https://assets.mixkit.co/videos/{i}/{i}-{quality}.mp4';r=requests.get(u,timeout=60)
    if r.ok and len(r.content)>50000 and b'ftyp' in r.content[:80]:
     print('got',i,quality,len(r.content),flush=True);clip.write_bytes(r.content);(A/f'{i}.meta.json').write_text(json.dumps(dict(title=ht.title.text,source=items[i],media=u,sha256=hashlib.sha256(r.content).hexdigest()),indent=2));break
 except Exception as e:print(i,e,flush=True)
with concurrent.futures.ThreadPoolExecutor(5) as ex:list(ex.map(process,ids))

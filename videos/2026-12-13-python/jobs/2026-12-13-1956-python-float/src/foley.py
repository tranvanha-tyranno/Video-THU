from pathlib import Path
import re,json,hashlib,requests,concurrent.futures
B=Path(__file__).resolve().parents[1];A=B/'assets';D=B/'logs/evidence'
ids=[1993,1939,3183,2533,2542,2541,2531,2537,447,3194,2376,2933,134,1808,1530,2384,2935,1104,3217,3187]
items={}
for k in ['coins','keys','write','slice','paper']:
 s=(D/f'{k}.html').read_text('utf8')
 for i,j in zip(re.findall(r'data-audio-player-item-id-value="(\d+)"',s),re.findall(r'<h2 class="item-grid-card__title">(.*?)</h2>',s,re.S)):
  if int(i) in ids: items[int(i)]=dict(title=j.strip(),url=f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}-preview.mp3',page=k)
def fetch(k):
 try:
  d=A/f'{k}.mp3';item=items[k]
  if not d.exists():
   r=requests.get(item['url'],timeout=20);r.raise_for_status();assert len(r.content)>1000;d.write_bytes(r.content)
  item['sha256']=hashlib.sha256(d.read_bytes()).hexdigest();print(k,d.stat().st_size,flush=True)
 except Exception as e:print(k,e,flush=True)
with concurrent.futures.ThreadPoolExecutor(6) as ex:list(ex.map(fetch,ids))
(A/'foley.json').write_text(json.dumps(items,indent=2))

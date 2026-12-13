from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,requests,bs4
B=Path(__file__).resolve().parents[1];A=B/'assets'
urls={'floating':'https://docs.python.org/3/tutorial/floatingpoint.html','decimal':'https://docs.python.org/3/library/decimal.html','math':'https://docs.python.org/3/library/math.html','typing':'https://mixkit.co/free-stock-video/typing/','coins':'https://mixkit.co/free-stock-video/coins/','programming':'https://mixkit.co/free-stock-video/programming/','pizza':'https://mixkit.co/free-stock-video/pizza/','keyboard':'https://mixkit.co/free-stock-video/keyboard/','calculator':'https://mixkit.co/free-stock-video/calculator/','lic':'https://mixkit.co/license/','counting':'https://www.pexels.com/search/videos/counting%20coins/','pexcode':'https://www.pexels.com/search/videos/coding/','pkeys':'https://www.pexels.com/search/videos/typing/','pexlic':'https://www.pexels.com/license/','key':'https://assets.mixkit.co/active_storage/sfx/1392/1392-preview.mp3','mono':'https://raw.githubusercontent.com/JetBrains/JetBrainsMono/master/fonts/ttf/JetBrainsMono-Bold.ttf','ofl':'https://raw.githubusercontent.com/JetBrains/JetBrainsMono/master/OFL.txt'}
(A/'sources.json').write_text(json.dumps(urls,indent=2))
def fetch(k):
 u=urls[k];p=A/(k+{'key':'.mp3','mono':'.ttf','ofl':'.txt'}.get(k,'.html'))
 try:
  r=requests.get(u,timeout=25);print(k,r.status_code,len(r.content),flush=True)
  if r.ok:p.write_bytes(r.content)
 except Exception as e:print(k,str(e)[:100])
with ThreadPoolExecutor(7) as ex:list(ex.map(fetch,urls))


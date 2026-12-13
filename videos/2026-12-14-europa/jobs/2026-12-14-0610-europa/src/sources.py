from pathlib import Path
import requests,concurrent.futures,json,sys,re,hashlib
from urllib.parse import urlparse
B=Path(__file__).resolve().parents[1]; A=B/'assets';H=B/'logs'
pages={
 'dec9':'https://www.jpl.nasa.gov/news/nasas-europa-clipper-snaps-earth-images-on-way-to-jupiters-icy-moon/',
 'dec1':'https://www.jpl.nasa.gov/news/nasas-europa-clipper-zooming-by-earth-on-way-to-jupiters-icy-moon/',
 'nasa':'https://science.nasa.gov/mission/europa-clipper/',
 'nasa9':'https://www.nasa.gov/missions/europa-clipper/nasas-europa-clipper-snaps-earth-images-on-way-to-jupiters-icy-moon/',
 'nasa_vid':'https://images-api.nasa.gov/search?q=europa%20clipper&media_type=video',
 'nasa_media':'https://www.nasa.gov/nasa-brand-center/images-and-media/',
 'svs':'https://svs.gsfc.nasa.gov/search/?search=europa+clipper',
 'jpl_media':'https://www.jpl.nasa.gov/jpl-image-use-policy/',
 'jpl_videos':'https://www.jpl.nasa.gov/videos/',
 'earth':'https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/',
 'model':'https://science.nasa.gov/resource/europa-clipper-3d-model/',
 'map':'https://www.solarsystemscope.com/textures/download/2k_earth_daymap.jpg',
 'assist':'https://science.nasa.gov/learn/basics-of-space-flight/chapter4-1/',
 'apis':'https://images-api.nasa.gov/search?q=Europa%20Clipper&media_type=video&page=1',
 'nasatv':'https://images.nasa.gov/search?q=europa%20clipper&media=video',
}
def fetch(item):
 k,url=item;fn=H/(k+'.html') if '.' not in k else A/k
 try:
  with requests.get(url,timeout=36,stream=True,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}) as r:
   if not r.ok:
    print(k,r.status_code,r.text[:140]);return
   with fn.open('wb') as f:
    for block in r.iter_content(chunk_size=1024*256):f.write(block)
   print(k,r.status_code,fn.stat().st_size,r.headers.get('Content-Type',''))
   (H/(k+'.url')).write_text(url+chr(10)+str(r.url),'utf-8')
 except Exception as e:print(k,str(e)[:200]);return
if __name__=='__main__':
 items=pages if len(sys.argv)<2 else json.loads((B/'src'/sys.argv[1]).read_text('utf-8-sig'))
 with concurrent.futures.ThreadPoolExecutor(7) as ex:list(ex.map(fetch,items.items()))

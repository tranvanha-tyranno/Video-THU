"""r04 real-world source acquisition and transparent receipts; inspect before use."""
import concurrent.futures,html,json,re,time
from pathlib import Path
import requests,cv2
from PIL import Image,ImageDraw,ImageOps
import bread_film_assets as stock
from vingroup_clarity import ROOT,save,sha
BATCH=ROOT/'videos/2026-11-23-vingroup-75-ty/r04'
stock.BATCH=BATCH
HEAD={'User-Agent':'VideoTHUEditorialResearch/1.0 (local video research)'}
def clean(v):return html.unescape(re.sub('<[^>]+>','',v or ''))
def commons():
 candidates=[];seen=set()
 for term in ['Vinhomes Royal City','Vingroup Times City','Vinhomes Ocean Park','Vinhomes Smart City','VinFast factory','VinFast VF 8','Landmark 81']:
  r=requests.get('https://commons.wikimedia.org/w/api.php',params={'action':'query','format':'json','generator':'search','gsrsearch':term,'gsrnamespace':6,'gsrlimit':6,'prop':'imageinfo','iiprop':'url|extmetadata|size','iiurlwidth':1920},headers=HEAD,timeout=40);r.raise_for_status()
  for page in r.json().get('query',{}).get('pages',{}).values():
   title=page['title'];ii=page.get('imageinfo',[{}])[0];ex=ii.get('extmetadata',{})
   if title in seen or not title.lower().endswith(('.jpg','.jpeg','.png')) or ii.get('width',0)<1100:continue
   seen.add(title);lic=ex.get('LicenseShortName',{}).get('value','')
   if not any(x in lic for x in ['CC BY','CC0','Public domain']):continue
   candidates.append(dict(id=f'c{len(candidates)+1:02}',query=term,title=title,kind='photo',originalURL=ii['url'],downloadURL=ii.get('thumburl',ii['url']),sourceURL=ii['descriptionurl'],license=lic,licenseURL=ex.get('LicenseUrl',{}).get('value',''),creator=clean(ex.get('Artist',{}).get('value','')),description=clean(ex.get('ImageDescription',{}).get('value','')),metadata=ii))
 save(BATCH/'research/commons-candidates.json',candidates)
 def get(c):
  dest=BATCH/'assets/raw'/f"{c['id']}{Path(c['title']).suffix.lower()}";dest.parent.mkdir(parents=True,exist_ok=True)
  try:
   if not dest.exists():
    rr=requests.get(c['downloadURL'],headers=HEAD,timeout=90);rr.raise_for_status();dest.write_bytes(rr.content)
   im=Image.open(dest);im.verify();c.update(file=str(dest.relative_to(BATCH)),sha256=sha(dest),status='downloaded-not-inspected',provenance='Exact provider-delivered bytes; Commons resized thumbnail if downloadURL differs from originalURL, not claimed original camera file.')
   print('PHOTO',c['id'],c['title'],flush=True)
  except Exception as e:c.update(status='failed',error=str(e))
  return c
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:result=list(pool.map(get,candidates))
 save(BATCH/'research/photo-sources.json',result)
 images=[c for c in result if c['status'].startswith('downloaded')]
 for start in range(0,len(images),12):
  sheet=Image.new('RGB',(1600,1035),'#172b47');draw=ImageDraw.Draw(sheet)
  for i,c in enumerate(images[start:start+12]):
   im=ImageOps.contain(Image.open(BATCH/c['file']).convert('RGB'),(400,300));x=i%4*400;y=i//4*345;sheet.paste(im,(x,y));draw.text((x+5,y+304),c['id']+' '+c['query'],fill='white')
  sheet.save(BATCH/f'research/photos-{start//12+1}.jpg')
def footage():
 specs=[(8298010,'a-woman-using-calculator','calculator and report'),(7593891,'close-up-video-of-a-person-using-calculator','hand calculation'),(8298013,'a-person-working-with-documents','organizing reports'),(26773217,'office-work-financial-calculations-and-reporting','calculation and reporting'),(34583554,'signing-financial-documents-on-office-desk','signing document'),(6927297,'a-person-calculating-using-a-smart-phone','phone calculation')]
 specs += [(7577931,'people-shaking-hands','handing over property keys'),(7646276,'man-signing-a-document','signing a document and handing over keys'),(35527308,'aerial-view-of-ho-chi-minh-city-skyline','actual Ho Chi Minh City skyline')]
 specs += [(9057559,'a-person-marking-on-calendar','marking a calendar date'),(7535095,'a-man-using-a-smartphone-while-holding-a-bank-card','using phone and card'),(34942394,'urban-construction-in-vietnam-street-scene','Vietnam construction street')]
 previous=json.loads((BATCH/'research/footage-sources.json').read_text(encoding='utf-8')) if (BATCH/'research/footage-sources.json').exists() else []
 failed={x['id']:x for x in previous if x.get('status')=='download_failed'}
 results=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  def run(s):return failed.get('pexels-'+str(s['pexelsID'])) or stock.acquire(s)
  for r in pool.map(run,[dict(pexelsID=i,pageURL=f'https://www.pexels.com/video/{slug}-{i}/',actualSubject=subject,sourceRole='Illustrative real hand action only, not Vingroup premises/people/transaction or VND amounts.') for i,slug,subject in specs]):results.append(r)
 save(BATCH/'research/footage-sources.json',results)
if __name__=='__main__':
 import sys
 for d in ['assets/raw','research','qa','exports','audio','renders','source-snapshot']:(BATCH/d).mkdir(parents=True,exist_ok=True)
 globals()[sys.argv[1]]()

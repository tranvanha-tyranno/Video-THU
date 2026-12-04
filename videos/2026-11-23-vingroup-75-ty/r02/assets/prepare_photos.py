import json,requests,hashlib,concurrent.futures,re
from pathlib import Path
from urllib.parse import quote
from PIL import Image,ImageOps,ImageDraw
BASE=Path(__file__).resolve().parent
UA={'User-Agent':'VingroupFilmAssetPrep/1.0 (local documentary asset research; contact via Commons)'}
specs=[('vinfast-vfe34','VinFast VFe34.png'),('vinfast-vf8','Vinfast VF8.jpg'),('vingroup-times-city','VinGroup Times City.jpg'),('vinhomes-central-park','Công viên Vinhomes Central Park, Bình Thạnh, Thành phố Hồ Chí Minh 25-05-2024 13.jpg'),('vinhomes-hai-van','Vinhomes Hải Vân Bay.jpg'),('vinfast-factory-vines','NewOne - VinES Dinh Vu Cat Hai.jpg')]
def clean(s):return re.sub('<[^>]+>','',s).strip()
def job(t):
 ident,title=t
 cached=BASE/f'{ident}.json'
 if cached.exists():return json.loads(cached.read_text(encoding='utf8'))
 res=requests.get('https://commons.wikimedia.org/w/api.php',params={'action':'query','format':'json','titles':'File:'+title,'prop':'imageinfo','iiprop':'url|extmetadata|size|sha1','iiurlwidth':1920},headers=UA,timeout=40);res.raise_for_status();data=res.json()
 (BASE/'raw'/f'{ident}.commons-metadata.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
 info=next(iter(data['query']['pages'].values()))['imageinfo'][0];ext=info['extmetadata'];val=lambda k:clean(ext.get(k,{}).get('value',''))
 lic=val('LicenseShortName');licurl=val('LicenseUrl');assert lic.startswith('CC'),lic
 media=info['thumburl'];r=requests.get(media,headers=UA,timeout=120);r.raise_for_status();raw=BASE/'raw'/(ident+Path(title).suffix.lower());raw.write_bytes(r.content)
 im=ImageOps.exif_transpose(Image.open(raw)).convert('RGB');im.thumbnail((1920,1080));dst=BASE/'derivatives'/f'{ident}-fit.jpg';im.save(dst,quality=94)
 page='https://commons.wikimedia.org/wiki/File:'+quote(title.replace(' ','_'))
 out={'id':ident,'kind':'photograph','sourceURL':page,'mediaURL':info['url'],'license':lic,'licenseURL':licurl,'creator':val('Artist'),'attribution':val('Attribution') or val('Artist'),'title':title,'hash':{'algorithm':'sha256','raw':hashlib.sha256(r.content).hexdigest(),'derivative':hashlib.sha256(dst.read_bytes()).hexdigest()},'rawPath':raw.relative_to(BASE).as_posix(),'derivativePath':dst.relative_to(BASE).as_posix(),'actualSubject':val('ImageDescription'),'period':{'value':val('DateTimeOriginal') or val('DateTime'),'basis':'Commons per-file metadata; uploader supplied, not independently dated'},'location':{'value':val('GPSLatitude')+','+val('GPSLongitude'),'basis':'Commons geolocation where supplied; otherwise description only'},'metadataPath':f'raw/{ident}.commons-metadata.json','limits':['Historical photograph; does not establish current operations, financial performance or funding.','Attribution and license link required where license specifies; indicate resize.','CC BY-SA assets retain share-alike obligations for adaptations; parent must carry credits and applicable license.'],'derivative':{'width':im.width,'height':im.height,'transform':'EXIF orientation; proportional fit within 1920x1080, JPEG conversion; no crop or added watermark'},'inspection':{'reviewed':False,'continuousWatching':False,'listened':False}}
 out['originalMediaURL']=info['url'];out['mediaURL']=media;out['downloadedRendition']='Official Commons 1920px thumbnail rendition; exact downloaded bytes retained, not full-resolution original (original server returned HTTP 429).'
 (BASE/f'{ident}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8');print('PHOTO_READY',ident,lic,flush=True)
 return out
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  results=list(pool.map(job,specs))
 sheet=Image.new('RGB',(1200,660),'#202020');draw=ImageDraw.Draw(sheet)
 for i,r in enumerate(results):
  im=Image.open(BASE/r['derivativePath']);im.thumbnail((395,300));x=i%3*400;y=i//3*330;sheet.paste(im,(x+(400-im.width)//2,y+25));draw.text((x+5,y+5),r['id'],fill='white')
 sheet.save(BASE/'derivatives/photos-contact.jpg',quality=92)

import json,hashlib,subprocess,datetime
from pathlib import Path
from PIL import Image,ImageDraw
import imageio_ffmpeg
BASE=Path(__file__).resolve().parent
subjects={
'7735858':'Hands place and count US dollar banknotes on a wooden table; not Vietnamese dong.',
'9991145':'Silhouetted workers guide a suspended steel beam beside a crane and elevated boom lift; visible beam movement.',
'14059249':'Moving low aerial view of unfinished high-rise apartment structures and tower cranes; no identifiable Vingroup branding.',
'8731467':'Two suited men discuss and look down at paperwork; faces dominate and document contents are not readable.',
'5240899':'Shop assistant offers a payment terminal, customer presents a card, assistant handles terminal then lifts a small shopping bag toward customer; complete handoff not visible before end.',
'7646681':'Close view of people holding and pointing at clipboard papers and turning a page; text is not readable as a real financial report.',
'13761469':'Aerial moving view across modern apartment blocks in warm low-angle sunlight; cars, roads and courtyards visible.',
'6450803':'Industrial robots operate around bare car body shells on an assembly line; silver body and welding machinery visible.',
'4468754':'Industrial robots weld and move around bare car body shells; sparks at approximately 2 seconds. Same factory setup as pexels-6450803.',
'14335821':'Aerial moving view over low-rise residential roofs and a tree-filled urban grid; distant city skyline. Not a close view of apartment towers.',
}
photos={
'vinfast-vfe34':('White VinFast VF e34 at an indoor public display, model badge visible.','Hanoi, Royal City mall — Commons uploader description; not independently geolocated.'),
'vinfast-vf8':('Silver VinFast VF 8 viewed through dealership glass, rear and side visible.','Hillsdale Shopping Center dealership, San Mateo, California — per-file description and coordinates.'),
'vingroup-times-city':('Times City apartment towers, pedestrian courtyard, statues and fountains.','Times City, Hanoi — file identification; independent capture location not verified.'),
'vinhomes-central-park':('Vinhomes Central Park apartment towers at night, park and bright ground lights in foreground.','Binh Thanh, Ho Chi Minh City — per-file description and coordinates.'),
'vinhomes-hai-van':('Distant coastal earthworks and road below Hai Van mountains, viewed through foreground foliage.','Hai Van Bay, Da Nang — uploader description and coordinates; project identity source-reported, not proved by visible signage.'),
'vinfast-vf6-hanoi':('Red VinFast VF 6 parked on a Hanoi street; intrinsic photographer/date/website marking at bottom left.','Hoan Kiem, Hanoi — per-file description and coordinates.'),
}
assets=[]
for ident,subject in subjects.items():
 f=BASE/f'pexels-{ident}.json';d=json.loads(f.read_text(encoding='utf8'))
 old=BASE/d['rawPath'];new=BASE/'raw'/old.name
 if old!=new and old.exists():
  assert not new.exists();old.rename(new)
 d['rawPath']=new.relative_to(BASE).as_posix();d['actualSubject']=subject
 d['inspection'].update(reviewed=True,observations=subject+' No visible added stock watermark in sampled frames. Sampling does not verify every intervening frame.')
 if ident in ['6450803','4468754']:d['limits'].append('Not VinFast. These two factory clips depict substantially the same setup; prefer alternatives rather than counting them as distinct locations.')
 if ident=='14059249':d['sourceReportedLocation']='Kyiv, Ukraine — Pexels description only; independent geolocation not performed.'
 if ident=='14335821':d['sourceReportedLocation']='Santa Monica, California — Pexels description only; independent geolocation not performed.'
 f.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8');assets.append(d)
for ident,(subject,location) in photos.items():
 f=BASE/f'{ident}.json';d=json.loads(f.read_text(encoding='utf8'));d['actualSubject']=subject
 d['location']['description']=location
 if d['location']['value']==',':d['location']['value']=None
 d['location']['independentlyVerified']=False
 d['inspection'].update(reviewed=True,method='Opened decoded photo or labeled photo contact sheet; inspected actual pixels',observations=subject)
 d['attributionText']=f"{d['title']} — {d['creator']}; {d['license']} ({d['licenseURL']}); source: {d['sourceURL']}; official Commons thumbnail resized/converted to JPEG."
 if ident=='vinfast-vf6-hanoi':d['limits'].append('Existing photographer/date/website marking is intrinsic to source and retained; no watermark added by this preparation.')
 f.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8');assets.append(d)
sheet=Image.new('RGB',(1200,660),'#202020');draw=ImageDraw.Draw(sheet)
for i,ident in enumerate(photos):
 im=Image.open(BASE/'derivatives'/f'{ident}-fit.jpg');im.thumbnail((395,300));x=i%3*400;y=i//3*330;sheet.paste(im,(x+(400-im.width)//2,y+25));draw.text((x+5,y+5),ident,fill='white')
sheet.save(BASE/'derivatives/photos-contact.jpg',quality=92)
checks=[]
for d in assets:
 for field,hashkey in [('rawPath','raw'),('derivativePath','derivative')]:
  path=BASE/d[field];assert path.is_file();assert hashlib.sha256(path.read_bytes()).hexdigest()==d['hash'][hashkey]
 if d['kind']=='video':
  proc=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',str(BASE/d['derivativePath']),'-f','null','-'],capture_output=True,text=True)
  assert proc.returncode==0 and not proc.stderr.strip(),proc.stderr
  checks.append({'id':d['id'],'fullDerivativeDecode':'passed','hashes':'passed'})
 else:checks.append({'id':d['id'],'imageDecode':'passed','hashes':'passed'})
duration=sum(x['selectedInterval']['derivativeDurationSeconds'] for x in assets if x['kind']=='video')
manifest={'schema':'vingroup-r02-media-assets/1','status':'asset-preparation-complete; parent placement pending','createdDate':'2026-11-23','pathBase':'manifest directory','counts':{'movingClips':len(subjects),'selectedPhotographs':len(photos)},'selectedMovingSeconds':duration,'coveragePlanning':{'filmReferenceDurationSeconds':511.6,'movingAlonePercent':round(duration/511.6*100,2),'illustrativePlan':f'{duration:.1f}s of selected moving footage plus 6 photographs at an illustrative 10s each = {(duration+60)/511.6*100:.1f}% of 511.6s; final placement and appropriate shot lengths belong to parent.','actualTimelineCoverage':'not measured; parent has not placed these assets','limits':'Factory clips overlap in setup; avoid treating them as independent coverage. Raw sources retain unused real motion if additional non-overlapping 6–12s trims are needed.'},'licenseVerification':{'Pexels':'Official https://www.pexels.com/license/ read with web tool on 2026-11-23; free commercial/editorial integration and modification, attribution optional; restrictions retained per asset.','Commons':'Official per-file imageinfo/extmetadata receipts retained in raw/*.commons-metadata.json; per-file CC license, creator and license URL recorded. CC BY-SA requires applicable attribution and share-alike handling.'},'inspectionScope':'Selected intervals reviewed through OpenCV timestamped contact sheets at 1Hz plus final frame; full derivative decode and hashes verified. No claim of continuous watching, listening, verified exact timing or aesthetic/user approval.','acquisition':'Existing project bread_film_assets public-Pexels-CDN downloader; imageio_ffmpeg transcoding; OpenCV contact sheets. No credentials, paid media, competitor video reuse, AI or diagrams.','assets':assets,'supplementalRetained':{'id':'vinfast-factory-vines','selected':False,'reason':'Additional licensed source retained; image is VinES sign, not a factory assembly view; intrinsic camera watermark present. See separate receipt.'},'failedCandidates':[{'sourceURL':'https://www.pexels.com/video/apartment-buildings-in-an-urban-city-4770824/','reason':'No available public CDN candidate among probed dimensions/fps; replaced with other actual apartment/city footage.'}]}
(BASE/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
(BASE/'validation.json').write_text(json.dumps({'checks':checks,'scope':manifest['inspectionScope']},ensure_ascii=False,indent=2),encoding='utf8')
(BASE/'CREDITS.txt').write_text('\n\n'.join(d.get('attributionText',f"{d['id']} — {d['creator']}; {d['license']} ({d['licenseURL']}); {d['sourceURL']}") for d in assets),encoding='utf8')
print(json.dumps({'clips':len(subjects),'photos':len(photos),'movingSeconds':duration,'checks':len(checks),'manifest':str(BASE/'manifest.json')},indent=2))

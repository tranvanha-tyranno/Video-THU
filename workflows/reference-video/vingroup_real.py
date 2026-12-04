"""r04: a footage/photo-led edit. Exact r02 audio remains immutable."""
import argparse,json,shutil,math
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import cv2
from vingroup_clarity import ROOT,OLD,save,sha,ff
from vingroup_real_assets import BATCH
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-real'
def at(s,phrase):
 if not phrase:return s['start']
 pos=s['text'].find(phrase)
 if pos<0:raise ValueError(s['id']+' missing '+phrase)
 return s['wordTimes'][len(s['text'][:pos].split())]

# After inspection, each crop removes source branding without erasing a creator watermark.
# Entire watermarked/irrelevant photographs are excluded, never cleaned for reuse.
PHOTOS={
 'royal-tower':('c01',(.0,.03,1,.66),'Royal City · ảnh tư liệu'),
 'royal-city':('c02',(.0,.02,1,.61),'Royal City · ảnh tư liệu'),
 'times-city':('c04',(.0,.0,1,.72),'Times City · ảnh tư liệu'),
 'ocean-bridge':('c05',(.0,.30,1,.87),'Ocean Park 3 · ảnh tư liệu'),
 'ocean-night':('c06',(.0,.04,1,.86),'Ocean Park 3 · ảnh tư liệu'),
 'ocean-water':('c07',(.0,.02,1,.73),'Ocean Park 3 · ảnh tư liệu'),
 'vf8-side':('c23',(.10,.05,.90,.49),'VinFast VF 8 · ảnh tư liệu phần thân xe'),
 'vf8-window':('c24',(.20,.05,.65,.43),'VinFast VF 8 · ảnh tư liệu phần thân xe'),
 'landmark-dusk':('c28',(.0,.02,1,.95),'Landmark 81 · ảnh tư liệu'),
 'central-river':('c29',(.0,.02,1,.87),'Vinhomes Central Park · ảnh tư liệu'),
 'landmark-night':('c31',(.0,.0,1,.78),'Landmark 81 · ảnh tư liệu'),
}

# A shot names the exact clause it illustrates. Graphics/documents are classified separately.
# Continuous footage intervals are allocated once from each source; photos may return as callbacks.
EDIT={
 'u01':[('', 'central-river','hero'),('chia đều','calc-a','average'),('Nhưng tiền','phone-a','recorded')],
 'u02':[('', 'times-city','asset'),('một nhà máy','factory-work','asset'),('Nhưng tòa nhà','royal-city','due'),('Và có tiền','ocean-water','origin')],
 'u03':[('', 'read-a','host'),('Nội dung mang','royal-tower','scope')],
 'u04':[('', 'royal-city','period'),('Tức là','times-city','group')],
 'u05':[('', 'expense','evidence'),('Chia cho','calc-b','average')],
 'u06':[('', 'calc-c','split'),('Chỉ lấy lãi','royal-tower','interest')],
 'u07':[('', 'calendar-a','timing'),('có ngày','royal-city','timing')],
 'u08':[('', 'paid','evidence'),('Chia cùng','times-city','paid')],
 'u09':[('', 'calendar-b','timing'),('Lãi tháng sáu','phone-c','timing'),('Ví dụ này','ocean-bridge','timing')],
 'u10':[('', 'build-a','capital'),('Tiền vay','ocean-water','capital')],
 'u11':[('', 'read-b','profit'),('Chi phí lãi','results-page','profit')],
 'u12':[('', 'vf8-side','profit-bars'),('Trong khi','vf8-window','profit-bars')],
 'u13':[('', 'support','support'),('Báo cáo giải thích','vf8-side','support')],
 'u14':[('', 'read-c','income'),('Còn đã nhận','calc-d','unknown'),('Nguồn lợi nhuận','central-river','unknown')],
 'u16':[('', 'keys-a','receivable'),('Cú Đèn trả lời','keys-b','receivable'),('Muốn xem','royal-city','receivable')],
 'u17':[('', 'cfo','evidence'),('Nghe rất khác','ocean-night','cfo')],
 'u18':[('', 'read-d','payable'),('Đọc nôm na','royal-tower','payable'),('Bảng này','read-e','payable')],
 'u19':[('', 'build-b','advance'),('Tài khoản','ocean-water','advance'),('công trình vẫn','handover','advance'),('Đây là mô hình','ocean-bridge','advance')],
 'u20':[('', 'central-river','investment'),('Trong đó','royal-city','investment'),('Vậy dòng','ocean-night','investment')],
 'u21':[('', 'contract-a','flows'),('Đồng thời','contract-b','flows'),('Chênh riêng','royal-city','flows')],
 'u22':[('', 'royal-tower','two-sides'),('Vay mới','times-city','two-sides'),('Bảng tổng hợp','ocean-water','two-sides')],
 'u23':[('', 'bridge','bridge')],
 'u24':[('', 'read-f','liability'),('Trong đó','times-city','liability'),('Muốn biết','contract-c','liability')],
 'u25':[('', 'build-c','late'),('Lịch kia','calendar-c','late'),('Một bên','ocean-bridge','late')],
 'u26':[('', 'contract-d','refinance'),('Tái cấp vốn','read-g','refinance'),('Nhưng nếu','ocean-night','refinance')],
 'u28':[('', 'reports','period-compare'),('Phải đọc lại','calc-e','period-compare')],
 'u29':[('', 'saigon-a','recap'),('Những dòng','central-river','recap'),('Con số','landmark-dusk','recap')],
 'u30':[('', 'read-h','questions'),('Hai:','calc-f','questions'),('Ba:','calendar-d','questions'),('Trả lời','landmark-night','questions')],
 'u31':[('', 'saigon-b','closing'),('Bạn có thể','landmark-night','closing'),('Đèn mình','royal-city','closing')],
}

def prepare():
 PUB.mkdir(parents=True,exist_ok=True)
 for d in ['assets/derivatives','qa','audio','exports','renders','source-snapshot']:(BATCH/d).mkdir(parents=True,exist_ok=True)
 src=json.loads((OLD.parent/'r03/timeline.json').read_text(encoding='utf-8'))
 # Fix phrase spelling against the exact preserved script, never change the spoken wording.
 for s in src['scenes']:
  print(s['id'],s['text'],flush=True) if False else None
 photo_sources={a['id']:a for a in json.loads((BATCH/'research/photo-sources.json').read_text(encoding='utf-8'))}
 assets={};crops=[]
 for name,(ident,box,label) in PHOTOS.items():
  a=photo_sources[ident];im=Image.open(BATCH/a['file']).convert('RGB');w,h=im.size;pixels=tuple(round(v*(w if i%2==0 else h)) for i,v in enumerate(box));im=im.crop(pixels);dest=PUB/f'{name}.jpg';im.save(dest,quality=94)
  assets[name]=dict(id=name,kind='photo',file=dest.name,label=label,sourceURL=a['sourceURL'],creator=a['creator'],license=a['license'],licenseURL=a['licenseURL'],sourceSHA256=a['sha256'],sha256=sha(dest),cropPixels=pixels,role='Actual entity context only; not proof of a financial transaction or current project state.')
  crops.append((name,dest))
 # Source action clips: finite, disjoint intervals; no repeated loop/time stretching.
 clips={
  'calc-a':(7593891,0,4.6),'calc-b':(8298010,0,5.8),'calc-c':(8298010,5.8,5.5),'calc-d':(7593891,4.6,6.2),
  'calc-e':(8298010,11.3,5.7),'calc-f':(8298010,17,6.6),
  'read-a':(8298013,0,5),'read-b':(8298013,5,4),'read-c':(8298013,9,3),'read-d':(8298013,12,3),'read-e':(8298013,15,3),'read-f':(8298013,18,3),'read-g':(8298013,21,3),'read-h':(8298013,24,3),
  'keys-a':(7577931,0,5),'keys-b':(7577931,5,5),'handover':(7646276,4.3,4.4),
  'contract-a':(7646276,0,2),'contract-b':(7646276,2,2.3),
  'contract-c':(8298013,0,0), # separately allocated below using inspected older hands/clipboard source
  'contract-d':(8298013,0,0),
  'calendar-a':(9057559,0,3),'calendar-b':(9057559,3,2.6),'calendar-c':(9057559,5.6,2.9),'calendar-d':(9057559,8.5,2.9),
  'phone-a':(6927297,0,2),'phone-c':(6927297,2,2.2),
 }
 # Old raw clips are reused only for the exact visible action, with explicit illustration labels.
 oldassets={a['id']:a for a in json.loads((OLD/'assets/manifest.json').read_text(encoding='utf-8'))['assets']}
 for name,ident,start,dur in [('factory-work',6450803,4,4.2),('build-a',9991145,12,6),('build-b',9991145,18,1.9),('build-c',14059249,0,5),('contract-c',7646681,0,5),('contract-d',7646681,5,3.3),('saigon-a',3450024,0,5),('saigon-b',3450024,5,5.6)]:
  a=oldassets['pexels-'+str(ident)];source=OLD/'assets'/a['rawPath'];dest=PUB/f'{name}.mp4'
  # Specific source crops from earlier actual inspections, no creator watermark removal.
  crop='crop=1000:600:120:30,' if ident==9991145 else 'crop=1100:520:90:15,' if ident==3450024 else 'crop=1000:380:0:340,' if ident==6450803 else 'crop=1280:620:0:0,' if ident==14059249 else ''
  ff('-ss',str(start),'-i',source,'-t',str(dur),'-an','-vf',crop+'scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,fps=30','-c:v','libx264','-preset','fast','-crf','19',dest)
  assets[name]=dict(id=name,kind='video',file=dest.name,label='TP.HCM · tư liệu quay thật' if ident==3450024 else 'Hành động minh họa · không phải giao dịch/cơ sở Vingroup',sourceURL=a['sourceURL'],creator=a['creator'],license=a['license'],licenseURL=a['licenseURL'],rawSHA256=a['hash']['raw'],sha256=sha(dest),sourceStart=start,sourceEnd=start+dur,duration=dur,provenance='Retained r02 raw footage, new disjoint selected intervals; source audio excluded.')
 vids={a['id']:a for a in json.loads((BATCH/'research/footage-sources.json').read_text(encoding='utf-8'))}
 for name,(ident,start,dur) in clips.items():
  if dur==0:continue
  a=vids['pexels-'+str(ident)];dest=PUB/f'{name}.mp4'
  # Phone/card numbers and tiny calculator manufacturer labels are excluded from framing.
  cap=cv2.VideoCapture(str(BATCH/a['file']));w,h=int(cap.get(3)),int(cap.get(4));cap.release()
  crop=''
  if ident==7535095:crop=f'crop={round(w*.42)//2*2}:{round(h*.8)//2*2}:{round(w*.58)//2*2}:{round(h*.05)//2*2},'
  if ident==7593891:crop=f'crop={round(w*.414)//2*2}:{round(h*.556)//2*2}:{round(w*.13)//2*2}:{round(h*.347)//2*2},'
  if ident==8298010:crop=f'crop={round(w*.77)//2*2}:{round(h*.60)//2*2}:{round(w*.23)//2*2}:0,'
  if ident==8298013:crop=f'crop={round(w*.594)//2*2}:{round(h*.5)//2*2}:0:{round(h*.486)//2*2},'
  ff('-ss',str(start),'-i',BATCH/a['file'],'-t',str(dur),'-an','-vf',crop+'scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,fps=30','-c:v','libx264','-preset','fast','-crf','19',dest)
  assets[name]=dict(id=name,kind='video',file=dest.name,label='Thao tác minh họa · không phải giao dịch Vingroup',sourceURL=a['pageURL'],creator=a.get('creator','See retained Pexels source page'),license='Pexels License',licenseURL=a['licenseURL'],rawSHA256=a['sha256'],sha256=sha(dest),sourceStart=start,sourceEnd=start+dur,duration=dur,transform=crop,provenance='Downloaded real moving video, original bytes retained; no loop or generated motion.')
 for a in assets.values():
  if a['kind']=='video':
   cap=cv2.VideoCapture(str(PUB/a['file']));n=int(cap.get(7));fps=cap.get(5);cap.release()
   assert fps==30 and abs(n/30-a['duration'])<.05,(a['id'],n,fps,a['duration'])
 for name in ['expense','paid','cfo','support','results-page','cash-page']:
  shutil.copy2(ROOT/f'workflows/reference-video/cinematic/public/vingroup-clarity/{name}.png',PUB/f'{name}.png')
  assets[name]=dict(id=name,kind='document',file=name+'.png',label='BCTC hợp nhất soát xét · 6T2025 · đơn vị gốc: triệu VND')
 assets['reports']=dict(id='reports',kind='document',file='results-page.png',label='Đối chiếu kỳ 6T2025 và quý III/2026')
 assets['bridge']=dict(id='bridge',kind='graphic',file='',label='Cầu tiền và tương đương tiền · 6T2025 · tỷ VND')
 # The final shot lengths follow literal speech. Long spans receive another distinct real-world photo.
 shots=[]
 for s in src['scenes']:
  entries=EDIT[s['id']];starts=[round(at(s,p)*30) for p,_,_ in entries];end=round((s['start']+s['duration'])*30)
  for i,((phrase,asset,overlay),start) in enumerate(zip(entries,starts)):
   stop=starts[i+1] if i+1<len(starts) else end
   if stop<=start:raise ValueError((s['id'],phrase,start,stop))
   a=assets[asset];limit=round(a.get('duration',999)*30)
   # Never freeze/loop a short clip to fill a spoken interval. Return to a relevant photo.
   parts=[(asset,start,min(stop,start+limit))]
   if stop>start+limit:
    fallback='times-city' if overlay in ['receivable','advance','late','liability'] else 'central-river' if overlay in ['closing','recap','cfo','investment'] else 'vf8-side' if overlay in ['support','income','unknown','profit-bars'] else 'royal-city'
    parts.append((fallback,start+limit,stop))
   for aid,begin,finish in parts:
    if finish-begin<1:continue
    # A long photo is an edit opportunity, not a ten-second fixed composition.
    spans=[(begin,finish,aid)]
    if finish-begin>210 and assets[aid]['kind']=='photo':
     mid=begin+(finish-begin)//2;alt=('vf8-window' if aid!='vf8-window' else 'vf8-side') if overlay in ['support','income','unknown','profit-bars','profit'] else 'royal-tower' if aid!='royal-tower' else 'times-city';spans=[(begin,mid,aid),(mid,finish,alt)]
    for b,e,k in spans:shots.append(dict(id=f"{s['id']}-{len(shots):03}",scene=s['id'],startFrame=b,endFrame=e,asset=k,overlay=overlay,phrase=phrase or s['text'].split('.')[0],role=assets[k]['label']))
 # Cover source documents only briefly; the source row becomes an inset over real footage/photo.
 for shot in list(shots):
  if assets[shot['asset']]['kind']=='document' and shot['endFrame']-shot['startFrame']>120:
   stop=shot['endFrame'];shot['endFrame']=shot['startFrame']+120
   fallback='vf8-side' if shot['overlay'] in ['support','income','profit'] else 'central-river' if shot['overlay']=='evidence' and shot['scene']=='u17' else 'royal-city'
   shots.append(dict(**{**shot,'id':shot['id']+'-return','startFrame':shot['endFrame'],'endFrame':stop,'asset':fallback,'role':assets[fallback]['label']}))
 shots.sort(key=lambda x:x['startFrame']);assert shots[0]['startFrame']==0 and shots[-1]['endFrame']==src['durationFrames']
 assert all(a['endFrame']==b['startFrame'] for a,b in zip(shots,shots[1:])),[(a['id'],b['id']) for a,b in zip(shots,shots[1:]) if a['endFrame']!=b['startFrame']]
 src.update(revision='r04',assets=assets,shots=shots)
 save(BATCH/'timeline.json',src);save(PUB/'timeline.json',src);save(BATCH/'assets/manifest.json',assets)
 counts={kind:sum((s['endFrame']-s['startFrame'])/30 for s in shots if assets[s['asset']]['kind']==kind) for kind in ['video','photo','document','graphic']}
 save(BATCH/'qa/media-coverage-plan.json',dict(seconds=counts,total=src['durationFrames']/30,realWorldPercent=(counts['video']+counts['photo'])/(src['durationFrames']/30)*100,note='Base visual classification. Real photos/videos occupy full world canvas; brief overlays may cover part. Documents/graphics are excluded from real-world coverage. Actual export samples must verify.'))
 for p in (ROOT/'workflows/reference-video/cinematic/public/vingroup-clarity').glob('*.ttf'):shutil.copy2(p,PUB/p.name)
 shutil.copy2(ROOT/'workflows/reference-video/cinematic/public/vingroup-clarity/owl.png',PUB/'owl.png')
 for name in ['final-mix.wav','narration.wav']:shutil.copy2(OLD/'audio'/name,BATCH/'audio'/name)
 shutil.copy2(BATCH/'audio/final-mix.wav',PUB/'final-mix.wav')
 save(BATCH/'audio/preserved-take.json',dict(sourceBatch=str(OLD),mixSHA256=sha(BATCH/'audio/final-mix.wav'),newTTSCalls=0,timeStretch=False,frames=13206))
 # Export derivative crop proof before rendering.
 for j in range(0,len(crops),6):
  sh=Image.new('RGB',(1600,700),'#172b47');d=ImageDraw.Draw(sh)
  for i,(name,p) in enumerate(crops[j:j+6]):
   im=ImageOps.fit(Image.open(p),(530,300));x=i%3*535;y=i//3*350;sh.paste(im,(x,y));d.text((x+6,y+307),name,fill='white')
  sh.save(BATCH/f'qa/crops-{j//6+1}.jpg')
 print('PREPARED',len(shots),'shots',counts,flush=True)
def mux():
 for name,label in [('main','16x9'),('square','1x1')]:
  ff('-i',BATCH/f'renders/{name}-picture-full.mp4','-i',BATCH/'audio/final-mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-t','440.2','-movflags','+faststart',BATCH/f'exports/Vingroup-r04-tu-lieu-that-{label}.mp4')
  print('MUX',name,flush=True)
if __name__=='__main__':
 import sys
 globals()[sys.argv[1]]()

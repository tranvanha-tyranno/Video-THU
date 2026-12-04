from pathlib import Path
import hashlib,json,shutil,sys,subprocess
import cv2,numpy as np
from samsung_sound import decode,write,ff,FF
ROOT=Path(__file__).resolve().parents[2]
FILM=ROOT/'videos/2026-11-24-samsung-kiem-tien'; B=FILM/'r07-atlas'; OLD=FILM/'r06-stable-edit'; A=FILM/'r02-energy'
P=B/'public'; VID=B/'exports/Samsung-r07-16x9.mp4'
def read(p):return json.loads(p.read_text('utf-8-sig'))
def put(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prep():
 for d in [P/'pages',P/'owl',P/'media',P/'fonts',B/'qa',B/'renders',B/'exports',B/'audio']:d.mkdir(parents=True,exist_ok=True)
 old=OLD/'render-public';plan=read(OLD/'timeline.json')
 for k,v in plan['fullEvidence'].items():shutil.copy2(old/'stable-evidence'/f'{k}.png',P/'pages')
 for folder in ['owl','fonts']:shutil.copytree(old/'samsung-energy'/folder,P/folder,dirs_exist_ok=True)
 windows=[(369,426,'phone',10),(874,941,'laundry',9),(1008,1100,'pc-build',1),(1550,1633,'inspection',5),(1812,1932,'phone',14),(2060,2150,'room',1),(2150,2221,'cpu',2.5),(2221,2312,'cables',2),(2502,2590,'room',11),(2867,2965,'room',18),(2990,3074,'inspection',8),(4314,4414,'inspection',9.6),(4636,4712,'inspection',2),(4887,4973,'pc-build',5),(4973,5008,'cpu',6.2),(6167,6258,'phone',18),(6320,6413,'room',24)]
 assert sum(z-a for a,z,_,__ in windows)==1422
 for asset in {w[2] for w in windows}:shutil.copy2(old/'stable-media'/(asset+'.mp4'),P/'media')
 plan['liveWindows']=[dict(fromFrame=a,toFrame=z,asset=k,sourceOffset=o,layout='full') for a,z,k,o in windows]
 photo=FILM/'assets/originals/samsung-phone-2.jpg';assert sha(photo)==plan['assets']['samsung-camera']['sourceSHA256']
 im=cv2.imread(str(photo));h,w=im.shape[:2];mask=np.zeros((h,w),np.uint8);rect=[round(x*s) for x,s in zip([201,298,235,312],[w/400,h/500,w/400,h/500])];x,y,xx,yy=rect;mask[y:yy,x:xx]=255
 im=cv2.inpaint(im,mask,max(3,w//500),cv2.INPAINT_TELEA)
 cv2.imwrite(str(P/'phone-full.jpg'),cv2.resize(im,(960,round(960*h/w)),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,95])
 put(B/'photo-treatment.json',dict(original=str(photo),srcSHA256=sha(photo),crop=None,wordmarkOnly=rect,displaySHA256=sha(P/'phone-full.jpg')))
 put(B/'timeline.json',plan)
def sound():
 plan=read(B/'timeline.json');manifest=read(A/'assets/sfx-manifest.json');prev=read(A/'audio/sound-cues.json')
 schedule=[(34,'crate','bar reaches first mark'),(188,'page','annual report'),(279,'paper','quarter report'),(426,'door','store door opens'),(838,'crate','phone settles'),(864,'key','payment settles'),(1257,'page','chip results'),(1633,'paper','mobile results'),(2374,'machine','first arrival'),(2464,'machine','second arrival'),(2672,'crate','first layer'),(2692,'crate','second layer'),(2712,'crate','third layer'),(3238,'crate','tray one'),(3255,'crate','tray two'),(3272,'crate','tray three'),(3301,'paper','unfilled order'),(3430,'k2','price indication'),(3826,'paper','same cost new proceeds'),(3915,'k2','remaining value doubled'),(4093,'rustle','cost allocation moves'),(4162,'paper','cost allocation stops'),(4547,'machine','station fitted'),(4770,'k2','test accepted'),(5029,'crate','part seats'),(5030,'key','verification'),(5053,'k2','acceptance'),(5090,'crate','tray arrives'),(5265,'crate','first restock'),(5317,'crate','last restock'),(5360,'paper','first withdrawal'),(5396,'rustle','last withdrawal'),(5624,'page','new quarter'),(5673,'page','new report'),(5993,'k1','orders'),(6047,'key','prices'),(6088,'k2','deliveries'),(6502,'door','open store'),(7001,'k0','desk lamp on')]
 n=7103*1600;voice=decode(A/'audio/voice-normalized.wav')[:n];music=decode(A/'audio/music-bed.wav')[:n];fx=np.zeros_like(voice);records=[]
 for f,k,act in schedule:
  spec=manifest[k];src=A/spec['path'];info=next((v for v in prev if v['asset']==k),{});trim=info.get('sourceTrimSeconds',.02);a=decode(src)[round(trim*48000):round((trim+(.48 if k in ('door','machine','page') else .29))*48000)].copy()
  rms=np.sqrt((a*a).mean());a*=min(.033/max(rms,.0001),.14/max(abs(a).max(),.0001));a[:48]*=np.linspace(0,1,48)[:,None];a[-480:]*=np.linspace(1,0,480)[:,None];fx[f*1600:f*1600+len(a)]+=a
  cap=next((c['text'] for c in plan['captions'] if c['startMs']<=f/30*1000<c['endMs']),None)
  records.append(dict(frame=f,action=act,phrase=cap,file=str(src),license=spec['license'],source=spec['source_url'],sourceTrim=trim,duration=len(a)/48000,peak=float(abs(a).max())))
 write(B/'audio/mix-raw.wav',voice+music+fx);ff('-i',B/'audio/mix-raw.wav','-af','loudnorm=I=-16:TP=-5:LRA=8','-ar','48000',B/'audio/mix.wav');put(B/'audio/cues.json',records)
def mux():ff('-i',B/'renders/picture.mp4','-i',B/'audio/mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',VID)
if __name__=='__main__':globals()[sys.argv[1]]()

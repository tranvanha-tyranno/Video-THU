"""r04 real media review evidence, full decode/audio/mascot checks and immutable delivery."""
import json,re,shutil,subprocess,time
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw,ImageOps
from vingroup_real import ROOT,OLD,BATCH,PUB,save,sha,ff
def sheets(items,prefix,cols=4,rows=3):
 for k in range(0,len(items),cols*rows):
  im=Image.new('RGB',(cols*400,rows*255),'#14263d');d=ImageDraw.Draw(im)
  for i,(label,path) in enumerate(items[k:k+cols*rows]):
   a=ImageOps.contain(Image.open(path).convert('RGB'),(400,225));x=i%cols*400;y=i//cols*255;im.paste(a,(x,y));d.text((x+5,y+230),label,fill='white')
  im.save(BATCH/f'qa/{prefix}-{k//(cols*rows)+1}.jpg',quality=90)
def sources():
 p=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));items=[];records=[]
 out=BATCH/'qa/source-frames';out.mkdir(exist_ok=True)
 used={s['asset'] for s in p['shots']}
 for a in p['assets'].values():
  if a['kind']!='video' or a['id'] not in used:continue
  c=cv2.VideoCapture(str(PUB/a['file']));n=int(c.get(7));fps=c.get(5);assert fps==30 and abs(n/30-a['duration'])<.05
  frames=sorted(set(list(range(0,n,30))+[n-1]))
  for frame in frames:
   c.set(cv2.CAP_PROP_POS_FRAMES,frame);ok,b=c.read();assert ok,(a['id'],frame)
   dest=out/f"{a['id']}-{frame:04}.jpg";cv2.imwrite(str(dest),b);items.append((f"{a['id']} {frame/30:.2f}s",dest))
  c.release();records.append(dict(id=a['id'],samples=frames,frames=n,sha256=sha(PUB/a['file'])))
 sheets(items,'source-actions');save(BATCH/'qa/source-inspection.json',dict(status='sample evidence generated; actual visual inspection recorded separately',files=records,scope='Every1s plus final frame of each complete selected derivative, not continuous AV listening.'))
def review(file,prefix,planfile=None):
 plan=json.loads((planfile or BATCH/'timeline.json').read_text(encoding='utf-8'));c=cv2.VideoCapture(str(file));out=BATCH/f'qa/{prefix}-frames';out.mkdir(exist_ok=True);items=[]
 for s in plan['shots']:
  frame=round((s['startFrame']+s['endFrame']-1)/2);c.set(cv2.CAP_PROP_POS_FRAMES,frame);ok,a=c.read();assert ok,(s['id'],frame)
  dest=out/(s['id']+'.jpg');cv2.imwrite(str(dest),a);items.append((f"{s['id']} {plan['assets'][s['asset']]['kind']} {s['asset']}",dest))
 for name,frame in [('first',0),('last',plan['durationFrames']-1)]:
  c.set(cv2.CAP_PROP_POS_FRAMES,frame);ok,a=c.read();assert ok;cv2.imwrite(str(out/(name+'.jpg')),a)
 c.release();sheets(items,prefix)
def draft():review(BATCH/'renders/main-draft.mp4','draft-shots',BATCH/'qa/draft-initial-timeline.json')
def verify():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));expected=plan['durationFrames'];results=[];exe=imageio_ffmpeg.get_ffmpeg_exe()
 for p in (BATCH/'exports').glob('*.mp4'):
  tick=time.perf_counter();c=cv2.VideoCapture(str(p));w,h=int(c.get(3)),int(c.get(4));assert c.get(5)==30;c.release()
  r=ff('-v','error','-i',p,'-map','0:v:0','-map','0:a:0','-progress','pipe:1','-f','null','-');frames=[int(x) for x in re.findall(rb'frame=\s*(\d+)',r.stdout)];assert frames[-1]==expected
  (BATCH/f'qa/decode-{w}.txt').write_bytes(r.stdout)
  r=ff('-i',p,'-vn','-af','loudnorm=I=-16:TP=-4:LRA=9:print_format=json','-f','null','-');m=re.search(r'\{\s*"input_i".*?\}',r.stderr.decode('utf-8',errors='replace'),re.S);assert m
  loud=json.loads(m.group());assert -17<float(loud['input_i'])<-15 and float(loud['input_tp'])<=-4
  x,y,cw,ch=(55,758,190,261) if w==1920 else (31,662,107,147)
  source=cv2.imread(str(PUB/'owl.png'),cv2.IMREAD_UNCHANGED);scale=min(cw/source.shape[1],ch/source.shape[0]);sw,sh=round(source.shape[1]*scale),round(source.shape[0]*scale);alpha=np.zeros((ch,cw),np.uint8);small=cv2.resize(source,(sw,sh));left,top=(cw-sw)//2,(ch-sh)//2;alpha[top:top+sh,left:left+sw]=small[:,:,3];alpha=cv2.resize(alpha,(100,138));mask=cv2.erode((alpha>250).astype(np.uint8),np.ones((3,3),np.uint8));ys,xs=np.where(mask);sel=np.linspace(0,len(xs)-1,150).astype(int);ys,xs=ys[sel],xs[sel]
  proc=subprocess.Popen([exe,'-v','error','-i',str(p),'-an','-vf',f'crop={cw}:{ch}:{x}:{y},scale=100:138','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  scores=[];ref=None
  while True:
   raw=proc.stdout.read(100*138*3)
   if len(raw)!=100*138*3:break
   a=np.frombuffer(raw,np.uint8).reshape(138,100,3)
   if ref is None:ref=a[ys,xs].astype(np.int16);cv2.imwrite(str(BATCH/f'qa/mascot-first-{w}.png'),a)
   scores.append(float(np.mean(np.max(np.abs(a[ys,xs].astype(np.int16)-ref),axis=1)<65)))
  assert proc.wait()==0 and len(scores)==expected and min(scores)>.8,(w,len(scores),min(scores))
  review(p,f'export-{w}')
  results.append(dict(file=p.name,sha256=sha(p),width=w,height=h,fps=30,frames=expected,duration=expected/30,loudness=loud,mascotFrames=len(scores),mascotMinimumAgreement=min(scores),wallSeconds=time.perf_counter()-tick))
  print('VERIFIED',p.name,expected,loud['input_i'],flush=True)
 save(BATCH/'qa/final-verification.json',results)
def archive():
 snap=BATCH/'source-snapshot';snap.mkdir(exist_ok=True)
 files=[ROOT/'workflows/reference-video'/n for n in ['vingroup_real.py','vingroup_real_assets.py','vingroup_real_qa.py','OVA_PROJECT_PROMPT.md']]
 files+=list((ROOT/'workflows/reference-video/cinematic/src/vingroup-real').glob('*.tsx'))
 files +=[ROOT/'workflows/reference-video/cinematic/src/vingroup-real-entry.tsx',ROOT/'workflows/reference-video/cinematic/scripts/render-vingroup-real.mjs',BATCH/'README.md',BATCH/'TREATMENT.md',BATCH/'ASSET-CREDITS.md',BATCH/'qa/FINAL-QA.md',BATCH/'timeline.json',BATCH/'assets/manifest.json']
 for p in files:shutil.copy2(p,snap/p.name)
 save(snap/'hashes.json',[dict(file=p.name,sha256=sha(p)) for p in files])
 copies=[]
 for p in (BATCH/'exports').glob('*.mp4'):
  dest=Path('C:/Users/tyranno/Documents/output')/p.name
  if dest.exists() and sha(dest)!=sha(p):raise RuntimeError('Keep existing different delivery: '+str(dest))
  shutil.copy2(p,dest);assert sha(p)==sha(dest);copies.append(dict(file=str(dest),sha256=sha(dest)))
 save(BATCH/'qa/delivery.json',copies);print('DELIVERED',len(copies),flush=True)
if __name__=='__main__':
 import sys
 globals()[sys.argv[1]]()

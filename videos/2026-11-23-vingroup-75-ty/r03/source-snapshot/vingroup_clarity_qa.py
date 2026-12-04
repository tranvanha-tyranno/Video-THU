"""Actual r03 output checks and retained visual evidence; no subjective listening claim."""
import argparse,json,re,shutil,subprocess,time
from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw
import imageio_ffmpeg
from vingroup_clarity import ROOT,OLD,BATCH,PUB,save,sha,ff

def samples():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'))
 p=BATCH/'renders/main-draft.mp4';cap=cv2.VideoCapture(str(p));out=BATCH/'qa/draft';out.mkdir(exist_ok=True)
 records=[]
 for s in plan['scenes']:
  for phase in [.12,.4,.72,.94]:
   n=round((s['start']+s['duration']*phase)*30);cap.set(cv2.CAP_PROP_POS_FRAMES,n);ok,frame=cap.read();assert ok
   dest=out/f"{s['id']}-{phase:.2f}.jpg";cv2.imwrite(str(dest),frame);records.append(dict(id=s['id'],phase=phase,frame=n,file=str(dest.relative_to(BATCH))))
 cap.release()
 for k in range(0,len(plan['scenes']),6):
  ss=plan['scenes'][k:k+6];sheet=Image.new('RGB',(1600,len(ss)*250),'#f6f1e5');draw=ImageDraw.Draw(sheet)
  for j,s in enumerate(ss):
   for i,phase in enumerate([.12,.4,.72,.94]):
    im=Image.open(out/f"{s['id']}-{phase:.2f}.jpg");im.thumbnail((400,225));sheet.paste(im,(i*400,j*250));draw.text((i*400+8,j*250+229),f"{s['id']} {phase:.0%}",fill='#172b47')
  sheet.save(BATCH/f'qa/draft-sequence-{k//6+1}.jpg')
 save(BATCH/'qa/draft-samples.json',records)

def verify():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));expected=plan['durationFrames'];reports=[];exe=imageio_ffmpeg.get_ffmpeg_exe()
 for p in (BATCH/'exports').glob('*.mp4'):
  tick=time.perf_counter();cap=cv2.VideoCapture(str(p));w,h=int(cap.get(3)),int(cap.get(4));fps=cap.get(5)
  assert fps==30 and (w,h) in [(1920,1080),(1080,1080)]
  # Native full-stream decode also validates the final audio stream.
  r=ff('-v','error','-i',p,'-map','0:v:0','-map','0:a:0','-progress','pipe:1','-f','null','-')
  frames=[int(x) for x in re.findall(rb'frame=\s*(\d+)',r.stdout)];assert frames[-1]==expected
  (BATCH/f'qa/decode-{w}.txt').write_bytes(r.stdout)
  r=ff('-i',p,'-vn','-af','loudnorm=I=-16:TP=-4:LRA=9:print_format=json','-f','null','-')
  match=re.search(r'\{\s*"input_i".*?\}',r.stderr.decode('utf-8',errors='replace'),re.S);assert match
  loud=json.loads(match.group());assert -17<=float(loud['input_i'])<=-15 and float(loud['input_tp'])<=-4
  # The first actual mascot region is validated visually against the supplied owl;
  # eroded opaque-pixel sampling checks its continuity on EVERY decoded frame.
  x,y,cw,ch=(60,600,200,275) if w==1920 else (34,574,112,155)
  source=cv2.imread(str(PUB/'owl.png'),cv2.IMREAD_UNCHANGED);scale=min(cw/source.shape[1],ch/source.shape[0]);sw,sh=round(source.shape[1]*scale),round(source.shape[0]*scale)
  alpha=np.zeros((ch,cw),np.uint8);small=cv2.resize(source,(sw,sh));left,top=(cw-sw)//2,(ch-sh)//2;alpha[top:top+sh,left:left+sw]=small[:,:,3]
  alpha=cv2.resize(alpha,(100,138));mask=cv2.erode((alpha>250).astype(np.uint8),np.ones((3,3),np.uint8));ys,xs=np.where(mask);sel=np.linspace(0,len(xs)-1,150).astype(int);ys,xs=ys[sel],xs[sel]
  proc=subprocess.Popen([exe,'-v','error','-i',str(p),'-an','-vf',f'crop={cw}:{ch}:{x}:{y},scale=100:138','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  scores=[];reference=None
  while True:
   raw=proc.stdout.read(100*138*3)
   if len(raw)!=100*138*3:break
   a=np.frombuffer(raw,np.uint8).reshape(138,100,3)
   if reference is None:reference=a[ys,xs].astype(np.int16);cv2.imwrite(str(BATCH/f'qa/mascot-first-{w}.png'),a)
   score=float(np.mean(np.max(np.abs(a[ys,xs].astype(np.int16)-reference),axis=1)<65));scores.append(score)
  assert proc.wait()==0 and len(scores)==expected
  assert min(scores)>.8,(w,min(scores))
  out=BATCH/f'qa/export-{w}';out.mkdir(exist_ok=True)
  sample=[]
  for s in plan['scenes']:
   at=round((s['start']+s['duration']*.72)*30);cap.set(cv2.CAP_PROP_POS_FRAMES,at);ok,a=cap.read();assert ok
   dest=out/f"{s['id']}.jpg";cv2.imwrite(str(dest),a);sample.append(dest)
  for name,at in [('first',0),('last',expected-1)]:
   cap.set(cv2.CAP_PROP_POS_FRAMES,at);ok,a=cap.read();assert ok;cv2.imwrite(str(out/(name+'.jpg')),a)
  seams=[]
  for s in plan['scenes'][1:]:
   for delta in [-1,5,13]:
    at=round(s['start']*30)+delta;cap.set(cv2.CAP_PROP_POS_FRAMES,at);ok,a=cap.read();assert ok
    dest=out/f"seam-{s['id']}-{delta}.jpg";cv2.imwrite(str(dest),a);seams.append((s['id'],delta,dest))
  for k in range(0,len(seams),21):
   chunk=seams[k:k+21];sheet=Image.new('RGB',(1440,2100),'#f6f1e5');draw=ImageDraw.Draw(sheet)
   for i,(sid,delta,sp) in enumerate(chunk):
    im=Image.open(sp);im.thumbnail((480,270));xx=i%3*480;yy=i//3*300;sheet.paste(im,(xx,yy));draw.text((xx+8,yy+274),f'{sid} {delta:+}f',fill='#172b47')
   sheet.save(BATCH/f'qa/final-seams-{w}-{k//21+1}.jpg')
  cap.release()
  for k in range(0,len(sample),12):
   sheet=Image.new('RGB',(1440,960),'#f6f1e5');draw=ImageDraw.Draw(sheet)
   for i,sp in enumerate(sample[k:k+12]):
    im=Image.open(sp);im.thumbnail((360,270));xx=i%4*360;yy=i//4*320;sheet.paste(im,(xx,yy));draw.text((xx+8,yy+280),sp.stem,fill='#172b47')
   sheet.save(BATCH/f'qa/export-contact-{w}-{k//12+1}.jpg')
  reports.append(dict(file=str(p.relative_to(BATCH)),sha256=sha(p),width=w,height=h,fps=fps,decodedFrames=expected,durationSeconds=expected/30,loudness=loud,mascotMinOpaqueAgreement=min(scores),mascotFramesChecked=len(scores),wallSeconds=time.perf_counter()-tick,scope='Native full decode, measured MP4 loudness, every-frame mascot-region consistency, sampled visual review; not continuous AV listening or user approval.'))
  print('VERIFIED',p.name,expected,'frames',loud['input_i'],'LUFS',flush=True)
 save(BATCH/'qa/final-verification.json',reports)

def archive():
 snap=BATCH/'source-snapshot';snap.mkdir(exist_ok=True)
 paths=[ROOT/'workflows/reference-video'/x for x in ['vingroup_clarity.py','vingroup_clarity_qa.py','OVA_PROJECT_PROMPT.md']]
 paths+=list((ROOT/'workflows/reference-video/cinematic/src/vingroup-clarity').glob('*.tsx'))
 paths+=[ROOT/'workflows/reference-video/cinematic/src/vingroup-clarity-entry.tsx',ROOT/'workflows/reference-video/cinematic/scripts/render-vingroup-clarity.mjs',BATCH/'timeline.json',BATCH/'TREATMENT.md',BATCH/'README.md',BATCH/'ASSET-CREDITS.md']
 paths+=[BATCH/'qa/FINAL-QA.md',BATCH/'audio/preserved-take.json',BATCH/'audio/sound-cues-preserved.json']
 for p in paths:shutil.copy2(p,snap/p.name)
 save(snap/'hashes.json',[dict(file=p.name,sha256=sha(p)) for p in paths])
 save(snap/'public-assets.json',[dict(file=str(p.relative_to(PUB)),sha256=sha(p)) for p in PUB.rglob('*') if p.is_file()])
 copies=[]
 for p in (BATCH/'exports').glob('*.mp4'):
  dest=Path('C:/Users/tyranno/Documents/output')/p.name
  if dest.exists() and sha(dest)!=sha(p):raise RuntimeError('Preserve existing delivery before overwrite: '+str(dest))
  shutil.copy2(p,dest);assert sha(dest)==sha(p);copies.append(dict(file=str(dest),sha256=sha(dest)))
 save(BATCH/'qa/delivery.json',copies)
 print('DELIVERED',len(copies),flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('phase',choices=['samples','verify','archive']);args=p.parse_args();globals()[args.phase]()

"""Deliver the isolated r02, preserving the rejected r01 and its receipts."""
import argparse,json,shutil,hashlib,subprocess,re
from pathlib import Path
import cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
import samsung_delivery as old
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'videos/2026-11-24-samsung-kiem-tien';B=BASE/'r02-energy';PUB=ROOT/'workflows/reference-video/cinematic/public/samsung-energy';VIDEO=B/'exports/Samsung-r02-16x9.mp4'
old.B=B;old.PUB=PUB;old.VIDEO=VIDEO
save=old.save;sha=old.sha;FF=old.FF

def mux():
 p=json.loads((B/'timeline.json').read_text(encoding='utf-8'));picture=B/'renders/Samsung-energy-picture-16x9.mp4'
 if (B/'qa/bounded-repair.json').exists():
  receipt=json.loads((B/'qa/bounded-repair.json').read_text(encoding='utf-8'));assert receipt['originalSHA256']==sha(picture);picture=Path(receipt['final'])
 r=subprocess.run([FF,'-hide_banner','-y','-i',str(picture),'-i',str(B/'audio/final-mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(p['durationFrames']/30),'-movflags','+faststart',str(VIDEO)],capture_output=True,text=True,encoding='utf-8',errors='replace');(B/'qa/mux.log').write_text(r.stderr,encoding='utf-8');r.check_returncode();print('MUXED',VIDEO,flush=True)

def sheet(items,path,cols=4,w=480):
 h=round(w*9/16);out=Image.new('RGB',(cols*w,((len(items)+cols-1)//cols)*(h+29)),'#112039');d=ImageDraw.Draw(out);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
 for i,(file,label) in enumerate(items):
  x=i%cols*w;y=i//cols*(h+29);out.paste(Image.open(file).resize((w,h)),(x,y));d.text((x+6,y+h+4),label,font=font,fill='white')
 out.save(path,quality=94)

def encoded_qa():
 p=json.loads((B/'timeline.json').read_text(encoding='utf-8'));cap=cv2.VideoCapture(str(VIDEO));w,h,fps,n=int(cap.get(3)),int(cap.get(4)),cap.get(5),int(cap.get(7));assert (w,h)==(1920,1080) and abs(fps-30)<.01 and n==p['durationFrames'],(w,h,fps,n)
 templates={}
 for scene in p['scenes']:
  for pc in scene['poseCues']:
   name=pc['pose']
   if name in templates:continue
   src=cv2.imread(str(PUB/'owl'/(name+'.png')),cv2.IMREAD_UNCHANGED);ih,iw=src.shape[:2];scale=min(255/iw,300/ih);rw,rh=round(iw*scale),round(ih*scale);im=cv2.resize(src,(rw,rh),interpolation=cv2.INTER_LINEAR);x=45+round((255-rw)/2);y=750+round((300-rh)/2)
   alpha=cv2.erode((im[:,:,3]>240).astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool);mask=alpha&(np.max(im[:,:,:3],axis=2)>160)&(np.sum(im[:,:,:3].astype(np.int32),axis=2)>250);ys,xs=np.where(mask);ys,xs=ys[::4],xs[::4];templates[name]=(x,y,ys,xs,im[ys,xs,:3].astype(np.float32))
 idx=0;sceneIndex=0;errors=[];motion=[];previous=None;firstLast={0,n-1};selected=set(firstLast)
 for s in p['scenes']:
  for f in [.05,.3,.6,.9]:selected.add(min(n-1,round((s['start']+f*s['duration'])*30)))
 for s in p['scenes'][1:]:
  boundary=round(s['start']*30);selected.update([boundary-1,boundary,boundary+7])
 framesDir=B/'qa/final-frames';framesDir.mkdir(exist_ok=True)
 while True:
  ok,f=cap.read()
  if not ok:break
  now=idx/30
  while sceneIndex+1<len(p['scenes']) and idx>=round(p['scenes'][sceneIndex+1]['start']*30):sceneIndex+=1
  s=p['scenes'][sceneIndex];local=(idx-round(s['start']*30))/30;pc=next((q for q in reversed(s['poseCues']) if local>=q['time']),s['poseCues'][0]);x,y,ys,xs,expected=templates[pc['pose']];actual=f[y+ys,x+xs,:].astype(np.float32);errors.append(float(np.mean(np.abs(actual-expected))))
  if idx in selected:cv2.imwrite(str(framesDir/f'{idx:06}.jpg'),f,[cv2.IMWRITE_JPEG_QUALITY,92])
  if idx%30==0:
   small=cv2.resize(f,(192,108));diff=None if previous is None else float(np.mean(np.abs(small.astype(np.float32)-previous.astype(np.float32))));motion.append(dict(second=idx/30,meanDifference=diff));previous=small
  idx+=1
  if idx%3000==0:print('QA FRAMES',idx,'/',n,flush=True)
 cap.release();assert idx==n
 r=subprocess.run([FF,'-hide_banner','-i',str(VIDEO),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace');(B/'qa/audio-loudness.log').write_text(r.stderr,encoding='utf-8');r.check_returncode()
 summary=r.stderr[r.stderr.rfind('Summary:'):];loud=float(re.findall(r'I:\s*(-?[0-9.]+) LUFS',summary)[-1]);peak=float(re.findall(r'Peak:\s*(-?[0-9.]+) dBFS',summary)[-1]);assert -17<=loud<=-15 and peak<=-4,(loud,peak)
 # Decode both streams completely, treating bitstream corruption as failure.
 r=subprocess.run([FF,'-v','error','-xerror','-i',str(VIDEO),'-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace');(B/'qa/full-decode.log').write_text(r.stderr,encoding='utf-8');r.check_returncode()
 result=dict(file=str(VIDEO),sha256=sha(VIDEO),width=w,height=h,fps=fps,frames=n,duration=n/fps,fullDecode=True,integratedLUFS=loud,truePeakDBTP=peak,owlPerFrame=dict(framesChecked=len(errors),brightOpaquePixelMeanErrorMax=max(errors),p99=float(np.percentile(errors,99)),framesOver28=sum(e>28 for e in errors),method='Compare bright opaque interior pixels from the expected pose; not full image/aesthetic review.'),savedReviewFrames=len(selected),reviewLimits=['ASR alignment and sampled frames are not continuous AV listening.','Source interval/logo visual review is sampled, not exhaustive per-pixel semantic clearance.','No user aesthetic or subjective voice similarity approval.'])
 save(B/'qa/final-qa.json',result);save(B/'qa/motion-1hz.json',motion)
 if max(errors)>28:raise RuntimeError('Owl pixel correspondence needs review: '+str(max(errors)))
 print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)

def qa():
 encoded_qa();p=json.loads((B/'timeline.json').read_text(encoding='utf-8'));shots=json.loads((B/'shot-list.json').read_text(encoding='utf-8'));n=p['durationFrames'];cap=cv2.VideoCapture(str(VIDEO));selected={0,n-1};events=[]
 for q in shots:
  a=q['fromFrame'];selected.update([max(0,a-1),a,min(n-1,a+6),min(n-1,a+round(q['durationFrames']*.55))])
 for c in json.loads((B/'audio/sound-cues.json').read_text(encoding='utf-8')):
  for off in [-3,0,3]:selected.add(min(n-1,max(0,c['frame']+off)))
 d=B/'qa/shot-frames';d.mkdir(exist_ok=True)
 for f in sorted(selected):
  cap.set(cv2.CAP_PROP_POS_FRAMES,f);ok,im=cap.read();assert ok,(f,'read');cv2.imwrite(str(d/f'{f:06}.jpg'),im,[cv2.IMWRITE_JPEG_QUALITY,92])
 cap.release()
 for part in range(3):
  items=[]
  for s in p['scenes'][part*6:(part+1)*6]:
   for frac in [.3,.7]:
    f=round((s['start']+s['duration']*frac)*30);file=B/'qa/final-frames'/f'{f:06}.jpg'
    if not file.exists():
     cap=cv2.VideoCapture(str(VIDEO));cap.set(cv2.CAP_PROP_POS_FRAMES,f);ok,im=cap.read();cap.release();assert ok;cv2.imwrite(str(file),im)
    items.append((file,f'{s["id"]} {f/30:.2f}s'))
  if items:sheet(items,B/'qa'/f'final-overview-{part+1}.jpg')
 for part in range(4):
  items=[]
  for q in shots[part*22:(part+1)*22]:
   f=min(n-1,q['fromFrame']+round(q['durationFrames']*.55));items.append((d/f'{f:06}.jpg',f'{q["scene"]} {q["view"]} {f/30:.1f}s'))
  if items:sheet(items,B/'qa'/f'shot-overview-{part+1}.jpg')
 # Mono check on actual AAC export.
 r=subprocess.run([FF,'-hide_banner','-i',str(VIDEO),'-af','pan=mono|c0=0.5*c0+0.5*c1,ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace');r.check_returncode();(B/'qa/mono-loudness.log').write_text(r.stderr,encoding='utf-8');summary=r.stderr[r.stderr.rfind('Summary:'):]
 detail=dict(shots=len(shots),maxPlannedShotSeconds=max(q['duration'] for q in shots),selectedFrames=len(selected),monoIntegratedLUFS=float(re.findall(r'I:\s*(-?[0-9.]+) LUFS',summary)[-1]),monoTruePeakDBTP=float(re.findall(r'Peak:\s*(-?[0-9.]+) dBFS',summary)[-1]),reviewLimits='A shot-clock count is not perceived pace; saved samples are not all independently viewed or continuous AV listening.')
 save(B/'qa/shot-audio-qa.json',detail);print(json.dumps(detail,ensure_ascii=False,indent=2),flush=True)

def pack():
 q=json.loads((B/'qa/final-qa.json').read_text(encoding='utf-8'));assert q['sha256']==sha(VIDEO) and q['fullDecode'] and q['owlPerFrame']['framesOver28']==0
 for source,name in [(B/'script.txt','Kich-ban.txt'),(BASE/'research/SOURCES.md','NGUON.md')]:shutil.copy2(source,B/'exports'/name)
 for p in (BASE/'exports').glob('thumbnail*.jpg'):shutil.copy2(p,B/'exports'/p.name)
 shutil.copy2(B/'qa/FINAL-QA.md',B/'exports/FINAL-QA.md')
 plan=json.loads((B/'timeline.json').read_text(encoding='utf-8'));chapters=[]
 for i in [0,3,5,7,8,10,12,14]:
  s=plan['scenes'][i];t=round(s['start']);chapters.append(f'{t//60:02}:{t%60:02} {s["title"]}')
 seo=(BASE/'exports/SEO.txt').read_text(encoding='utf-8');a=seo.index('NỘI DUNG\n');z=seo.index('\n\nNGUỒN',a);seo=seo[:a]+'NỘI DUNG\n'+'\n'.join(chapters)+seo[z:];a=seo.index('Recorded effects:');z=seo.index('\n▶ Xem trước',a);seo=seo[:a]+(B/'audio/CREDITS.txt').read_text(encoding='utf-8')+seo[z:];(B/'exports/SEO.txt').write_text(seo,encoding='utf-8')
 snapshot=B/'source-snapshot';snapshot.mkdir(exist_ok=True)
 sources=[ROOT/'workflows/reference-video'/f for f in ['samsung_energy.py','samsung_energy_content.py','samsung_energy_sound.py','samsung_energy_delivery.py','samsung_energy_patch.py','samsung_production.py','samsung_delivery.py','samsung_sound.py']]
 sources+=list((ROOT/'workflows/reference-video/cinematic/src/samsung-energy').glob('*.tsx'))+[ROOT/'workflows/reference-video/cinematic/src/samsung-energy-entry.tsx',ROOT/'workflows/reference-video/cinematic/scripts/render-samsung-energy.mjs',B/'timeline.json',B/'shot-list.json']
 for src in sources:
  dest=snapshot/src.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
 output=Path('C:/Users/tyranno/Documents/output/Samsung-kiem-tien-r02');output.mkdir(parents=True,exist_ok=True);records=[]
 for src in (B/'exports').iterdir():
  if not src.is_file():continue
  dest=output/src.name
  if dest.exists() and sha(dest)!=sha(src):raise RuntimeError('Preserve existing delivery '+str(dest))
  shutil.copy2(src,dest);assert sha(dest)==sha(src);records.append(dict(file=src.name,bytes=src.stat().st_size,sha256=sha(src)))
 save(B/'qa/delivery-receipt.json',dict(output=str(output),files=records,status='r02 for user review; r01 rejected and retained; no publish/aesthetic approval'))
 print('DELIVERED',output,flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['mux','qa','pack']);globals()[ap.parse_args().stage]()

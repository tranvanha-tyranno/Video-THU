"""Actual-source/export checks for r06, with bounded evidence claims."""
import json,sys,subprocess,hashlib,math
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[2];B=ROOT/'videos/2026-11-23-vingroup-75-ty/r06-hybrid-full';Q=B/'qa';Q.mkdir(exist_ok=True)
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-real';FF=imageio_ffmpeg.get_ffmpeg_exe()
PLAN=json.loads((B/'timeline.json').read_text(encoding='utf8'))
def save(name,data):(Q/name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
def sheets(items,prefix,columns=3,rows=4,w=480,h=270):
 for offset in range(0,len(items),columns*rows):
  group=items[offset:offset+columns*rows];out=Image.new('RGB',(columns*w,rows*(h+25)),'#17283d');d=ImageDraw.Draw(out)
  for i,(label,im) in enumerate(group):
   im=im.copy();im.thumbnail((w,h));x=i%columns*w;y=i//columns*(h+25);out.paste(im,(x,y));d.text((x+8,y+h+4),label,fill='white')
  out.save(Q/f'{prefix}-{offset//(columns*rows)+1:02}.jpg',quality=91)
def sources():
 a=json.loads((B/'asset-manifest.json').read_text(encoding='utf8'));video=[];photo=[];rows=[]
 for key,asset in a.items():
  f=PUB/asset['file']
  if asset['kind']=='video':
   cap=cv2.VideoCapture(str(f));count=round(cap.get(cv2.CAP_PROP_FRAME_COUNT));fps=cap.get(cv2.CAP_PROP_FPS)
   for frame in sorted(set([0,count//2,max(0,count-1)])):
    cap.set(cv2.CAP_PROP_POS_FRAMES,frame);ok,bgr=cap.read();assert ok,(f,frame);video.append((f'{key} {frame/fps:.3f}s',Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))))
   cap.release();rows.append({'asset':key,'decodedMetadataFrames':count,'fps':fps,'sourceDuration':count/fps,'scope':'Three actual frames inspected via sheets, not a continuous playback claim'})
  elif asset['kind']=='photo':photo.append((key,Image.open(f).convert('RGB')))
 sheets(video,'source-video');sheets(photo,'source-photo',2,3,720,405);save('source-checks.json',rows);print('SOURCES',len(video),'video samples;',len(photo),'photos',flush=True)
def proof():
 items=[]
 for f in sorted((B/'renders').glob('main-proof-*.mp4')):
  cap=cv2.VideoCapture(str(f));n=0
  while True:
   ok,bgr=cap.read()
   if not ok:break
   if n%15==0:items.append((f'{f.stem} {n/30:.2f}s',Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))))
   n+=1
  cap.release()
 sheets(items,'proof-motion');print('PROOF SAMPLES',len(items),flush=True)
def ease(p):
 if p<=0:return 0
 if p>=1:return 1
 lo=0.;hi=1.
 for _ in range(18):
  t=(lo+hi)/2;x=3*(1-t)**2*t*.22+3*(1-t)*t*t*.36+t**3
  if x<p:lo=t
  else:hi=t
 return 1-(1-(lo+hi)/2)**3
def bounds(s,time):
 l=time-s['start'];d=s['duration'];host=ease(l/.55)*(1-ease((l-d+.55)/.55)) if s['id']=='u03' else ease((l-5)/.6) if s['id']=='u31' else 0
 return 35+host*300,720-host*370,205+host*155,282+host*213
def pcm(p):return np.frombuffer(subprocess.check_output([FF,'-v','error','-i',str(p),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4')
def verify(key):
 filename='Vingroup-hybrid-16x9.mp4' if key=='main' else 'Vingroup-hybrid-1x1.mp4';path=B/'exports'/filename;assert path.exists(),path
 native=cv2.VideoCapture(str(path));width=native.get(cv2.CAP_PROP_FRAME_WIDTH);height=native.get(cv2.CAP_PROP_FRAME_HEIGHT);fps=native.get(cv2.CAP_PROP_FPS);native.release()
 W,H=(320,180) if key=='main' else (320,320)
 process=subprocess.Popen([FF,'-v','error','-threads','2','-i',str(path),'-an','-vf',f'scale={W}:{H}','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 sceneFrames={round((s['start']+s['duration']*p)*30):(s['id']+f' {p:.2f}') for s in PLAN['scenes'] for p in [.05,.42,.72,.95]}
 seamFrames={round(s['start']*30)+o:f"{s['id']} seam{o:+d}" for s in PLAN['scenes'][1:] for o in [-1,0,7]}
 wanted={**sceneFrames,**seamFrames,0:'FIRST',13205:'LAST'};images={};frames=0;owlErrors=[];means=[];stds=[];sceneIndex=0
 owl=Image.open(PUB/'owl.png').convert('RGBA');cache={}
 while True:
  raw=process.stdout.read(W*H*3)
  if len(raw)!=W*H*3:break
  a=np.frombuffer(raw,np.uint8).reshape(H,W,3);time=frames/30
  while sceneIndex<len(PLAN['scenes'])-1 and time>=PLAN['scenes'][sceneIndex]['start']+PLAN['scenes'][sceneIndex]['duration']:sceneIndex+=1
  s=PLAN['scenes'][sceneIndex];x,y,w,h=bounds(s,time);scale=1/6
  # object-fit:contain, including transparent source border.
  factor=min(w/owl.width,h/owl.height);iw=owl.width*factor;ih=owl.height*factor;x+=(w-iw)/2;y+=(h-ih)/2
  if key=='square':
   bx,by,bw,bh=bounds(s,time);y=min(by,650)+(bh-ih)/2
  x=round(x*scale);y=round(y*scale+(190*W/1080 if key=='square' else 0));w=max(1,round(iw*scale));h=max(1,round(ih*scale))
  k=(w,h)
  if k not in cache:
   t=np.array(owl.resize(k,Image.Resampling.LANCZOS));mask=(t[:,:,3]>253).astype(np.uint8);mask=cv2.erode(mask,np.ones((3,3),np.uint8))>0;cache[k]=(t[:,:,:3],mask)
  template,mask=cache[k];crop=a[y:y+h,x:x+w];
  if crop.shape==template.shape and mask.any():owlErrors.append(float(np.abs(crop.astype(float)-template)[mask].mean()))
  else:raise AssertionError(('owl bounds',frames,x,y,w,h))
  gray=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY);means.append(float(gray.mean()));stds.append(float(gray.std()))
  if frames in wanted:images[frames]=Image.fromarray(a.copy())
  frames+=1
  if frames%3000==0:print(key,'decoded',frames,flush=True)
 assert process.wait()==0,process.stderr.read().decode();assert frames==13206,frames;assert fps==30,fps
 # Sample native output at selected frames after full decode; contact sheets show real export pixels.
 cap=cv2.VideoCapture(str(path));sceneItems=[];seamItems=[]
 for frame,label in sorted(wanted.items()):
  cap.set(cv2.CAP_PROP_POS_FRAMES,frame);ok,bgr=cap.read();assert ok,(frame,path);im=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))
  if frame in sceneFrames or frame in [0,13205]:sceneItems.append((label+f' {frame/30:.3f}s',im))
  if frame in seamFrames:seamItems.append((label,im))
 cap.release();sheets(sceneItems,key+'-export');sheets(seamItems,key+'-seams')
 audio=pcm(path);source=pcm(PUB/'final-mix.wav');n=min(len(audio),len(source));corr=float(np.corrcoef(audio[:n],source[:n])[0,1]);assert corr>.98,corr
 loud=subprocess.run([FF,'-hide_banner','-i',str(path),'-af','loudnorm=I=-16:TP=-4:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,encoding='utf8',errors='replace');(Q/f'{key}-loudness.txt').write_text(loud.stderr,encoding='utf8')
 result={'file':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'decodedFrames':frames,'fps':fps,'width':width,'height':height,'durationSeconds':frames/fps,'audioCorrelationToExactSourceMix':corr,'sourceMixSHA256':hashlib.sha256((PUB/'final-mix.wav').read_bytes()).hexdigest(),'mascotOpaqueInnerRGBErrorMedian':float(np.median(owlErrors)),'mascotOpaqueInnerRGBErrorP99':float(np.percentile(owlErrors,99)),'mascotOpaqueInnerRGBErrorMax':max(owlErrors),'mascotScope':'Every decoded frame vs transformed canonical PNG at low resolution; compression/resampling residual, not automatic aesthetic/logo certification','minimumFrameMeanLuma':min(means),'minimumFrameLumaStd':min(stds),'sceneSampleFrames':len(sceneItems),'seamSampleFrames':len(seamItems),'scope':'Full decode/audio/mascot measurements; human viewing of saved sheets recorded separately; no continuous AV listening or automatic user approval claimed'}
 save(key+'-verification.json',result);print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='sources':sources()
 elif mode=='proofs':proof()
 else:verify(mode)

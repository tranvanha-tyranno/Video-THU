"""Actual r07 export verification, source/cue evidence and bounded review receipts."""
import json,subprocess,hashlib,sys,re,shutil
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[2];B=ROOT/'videos/2026-11-23-vingroup-75-ty/r07-directed';Q=B/'qa';Q.mkdir(exist_ok=True)
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-directed';FF=imageio_ffmpeg.get_ffmpeg_exe();PLAN=json.loads((B/'timeline.json').read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def run(*args):return subprocess.run([FF,'-hide_banner','-y',*map(str,args)],capture_output=True,check=True)
def export(key):
 picture=B/'renders'/f'{key}-picture-full.mp4';dest=B/'exports'/('Vingroup-r07-16x9.mp4' if key=='main' else 'Vingroup-r07-1x1.mp4')
 run('-i',picture,'-i',B/'audio/final-mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-t',PLAN['durationFrames']/30,'-video_track_timescale','90000','-movflags','+faststart',dest);print('EXPORTED',key,dest.stat().st_size,flush=True)
def sheet(items,name,cols=3,w=480,h=270):
 for offset in range(0,len(items),12):
  group=items[offset:offset+12];out=Image.new('RGB',(cols*w,((len(group)+cols-1)//cols)*(h+25)),'#dedfd8');d=ImageDraw.Draw(out)
  for i,(label,im) in enumerate(group):
   im=im.copy();im.thumbnail((w,h));x=i%cols*w;y=i//cols*(h+25);out.paste(im,(x,y+25));d.text((x+5,y+5),label,fill='#15283c')
  out.save(Q/f'{name}-{offset//12+1:02}.jpg',quality=93)
def source():
 assets=json.loads((B/'assets/media-manifest.json').read_text(encoding='utf-8'));items=[];rows=[]
 for key,a in assets.items():
  p=PUB/'media'/a['file'];assert sha(p)==a['sha256'],key
  if a['kind']=='video':
   v=cv2.VideoCapture(str(p));fps=v.get(cv2.CAP_PROP_FPS);count=int(v.get(cv2.CAP_PROP_FRAME_COUNT))
   for f in [0,count//2,count-1]:
    v.set(cv2.CAP_PROP_POS_FRAMES,f);ok,im=v.read();assert ok;items.append((key+' '+str(f),Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))))
   v.release();rows.append(dict(id=key,file=a['file'],sha256=sha(p),frames=count,fps=fps,scope='Actual action clip; first/middle/last images retained; not proof of named company transaction.'))
  else:items.append((key,Image.open(p).convert('RGB')));rows.append(dict(id=key,file=a['file'],sha256=sha(p)))
 sheet(items,'sources',2,800,450);save(Q/'source-hashes.json',rows);print('SOURCE HASHES',len(rows),flush=True)
def pcm(p):return np.frombuffer(run('-v','error','-i',p,'-vn','-ac','1','-ar','16000','-f','f32le','-').stdout,np.float32)
def verify(key):
 p=B/'exports'/('Vingroup-r07-16x9.mp4' if key=='main' else 'Vingroup-r07-1x1.mp4');meta=cv2.VideoCapture(str(p));width=round(meta.get(cv2.CAP_PROP_FRAME_WIDTH));height=round(meta.get(cv2.CAP_PROP_FRAME_HEIGHT));fps=meta.get(cv2.CAP_PROP_FPS);meta.release();assert fps==30
 W,H=(320,180) if key=='main' else (320,320);process=subprocess.Popen([FF,'-v','error','-threads','2','-i',str(p),'-an','-vf',f'scale={W}:{H}','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 samples={round((s['start']+s['duration']*f)*30):s['id']+f' {f:.2f}' for s in PLAN['scenes'] for f in [.08,.45,.8,.97]};samples.update({0:'FIRST',PLAN['durationFrames']-1:'LAST'});seams={round(s['start']*30)+off:s['id']+f' seam{off:+d}' for s in PLAN['scenes'][1:] for off in [-1,0,7]}
 n=0;idx=0;error=[];means=[];std=[];templates={};poseCounts={};selection=[]
 while True:
  raw=process.stdout.read(W*H*3)
  if len(raw)!=W*H*3:break
  a=np.frombuffer(raw,np.uint8).reshape(H,W,3);time=n/30
  while idx<len(PLAN['scenes'])-1 and time>=PLAN['scenes'][idx]['start']+PLAN['scenes'][idx]['duration']-1e-7:idx+=1
  s=PLAN['scenes'][idx];t=time-s['start'];pose=next((x for x in reversed(s['poses']) if t>=x['time']),s['poses'][0]);name=pose['pose'];poseCounts[name]=poseCounts.get(name,0)+1
  if name not in templates:
   im=Image.open(PUB/'owl'/(name+'.png')).convert('RGBA');factor=min(252/im.width,292/im.height)/6;iw=max(1,round(im.width*factor));ih=max(1,round(im.height*factor));data=np.array(im.resize((iw,ih),Image.Resampling.LANCZOS));mask=cv2.erode((data[:,:,3]>253).astype(np.uint8),np.ones((3,3),np.uint8))>0;templates[name]=(data[:,:,:3],mask,im.width*factor,im.height*factor)
  template,mask,fw,fh=templates[name];z=max(0,min(1,(t-pose['time'])/.15));motion=(1-z*z*(3-2*z))*7
  x=round(42/6+(252/6-fw)/2);y=round((746+motion)/6+(292/6-fh)/2+(190*W/1080 if key=='square' else 0));hh,ww=template.shape[:2];crop=a[y:y+hh,x:x+ww]
  if mask.any() and crop.shape==template.shape:error.append(float(np.abs(crop.astype(float)-template)[mask].mean()))
  gray=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY);means.append(float(gray.mean()));std.append(float(gray.std()))
  if n in samples or n in seams:selection.append((n,samples.get(n,seams.get(n))))
  n+=1
  if n%3000==0:print('DECODE',key,n,flush=True)
 assert process.wait()==0,process.stderr.read().decode();assert n==PLAN['durationFrames'],n;assert len(error)==n;assert np.median(error)<35,float(np.median(error));assert min(std)>3
 v=cv2.VideoCapture(str(p));items=[];seamItems=[]
 for f,label in selection:
  v.set(cv2.CAP_PROP_POS_FRAMES,f);ok,a=v.read();assert ok;(seamItems if f in seams else items).append((label+f' @{f/30:.3f}s',Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))))
 v.release();sheet(items,key+'-export',3,480,270 if key=='main' else 480);sheet(seamItems,key+'-seams',3,480,270 if key=='main' else 480)
 a=pcm(p);b=pcm(B/'audio/final-mix.wav');length=min(len(a),len(b));corr=float(np.corrcoef(a[:length],b[:length])[0,1]);assert corr>.99,corr
 loud={}
 for mode in ['stereo','mono']:
  args=['-i',str(p)]+(['-ac','1'] if mode=='mono' else [])+['-af','loudnorm=I=-16:TP=-4:LRA=9:print_format=json','-f','null','-'];r=run(*args);text=r.stderr.decode('utf-8',errors='replace');(Q/f'{key}-{mode}-loudness.txt').write_text(text,encoding='utf-8');data=json.loads(text[text.rfind('{'):text.rfind('}')+1]);loud[mode]=data
  assert float(data['input_tp'])<-4,(key,mode,data);assert -17<float(data['input_i'])<-15,(key,mode,data)
 result=dict(file=str(p),sha256=sha(p),decodedFrames=n,fps=fps,width=width,height=height,durationSeconds=n/fps,mascotFramesChecked=len(error),mascotPoseFrameCounts=poseCounts,mascotInnerRGBErrorMedian=float(np.median(error)),mascotInnerRGBErrorP99=float(np.percentile(error,99)),audioCorrelationToFinalMix=corr,mixSHA256=sha(B/'audio/final-mix.wav'),loudness=loud,minMeanLuma=min(means),minLumaStd=min(std),scope='Full decode, every-frame mascot identity/pose diagnostics at downsampled resolution, sampled native crops/seams and measured sound. These do not establish aesthetic approval, no-logo certification, listening or continuous AV playback.',userApproval='pending')
 save(Q/f'{key}-verification.json',result);print('VERIFIED',key,n,'frames',round(corr,5),loud['stereo']['input_i'],loud['stereo']['input_tp'],flush=True)
def sound():
 import matplotlib
 matplotlib.use('Agg');import matplotlib.pyplot as plt
 cues=json.loads((B/'audio/sound-cues.json').read_text(encoding='utf-8'));p=B/'exports/Vingroup-r07-16x9.mp4';a=pcm(p);v=cv2.VideoCapture(str(p));items=[]
 for c in cues:
  t=c['time'];fig,ax=plt.subplots(figsize=(9,2));lo=max(0,t-.5);hi=min(len(a)/16000,t+.9);start=round(lo*16000);end=round(hi*16000);ax.plot(np.arange(start,end)/16000,a[start:end],lw=.5,color='#254861');ax.axvline(t,color='#bc5d4a');ax.set_title(f"Cue {c['id']:02} | {c['scene']} | {c['kind']} @ {t:.3f}s");ax.set_ylim(-.65,.65);fig.tight_layout();fig.savefig(Q/f"cue-{c['id']:02}-wave.png");plt.close(fig)
  for delta in [-2/30,3/30]:
   v.set(cv2.CAP_PROP_POS_MSEC,max(0,t+delta)*1000);ok,bgr=v.read();assert ok;items.append((f"Cue {c['id']:02} {c['kind']} {t+delta:.3f}s",Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))))
 v.release();sheet(items,'sound-cue-frames');risks=[c for c in cues if (c['scene'],c['phrase']) in [('s01','Nhưng khoan'),('s07','Đến tháng Bảy'),('s15','Vật tư đã tới'),('s20','về chậm'),('s23','ba điều')]];save(Q/'five-sound-checks.json',risks)
 def stamp(t):return f'{int(t)//60:02}:{t%60:05.2f}'
 lines=['# Sound pass r07','', '33 actual-file cues aligned to estimated word starts; whole cuts stay with speech, not forced to music beats. No beat-grid lock claimed. Music is ducked from actual voice energy. No synthesized tones.', '', 'Use case: local masters for online educational/social video. CC0 SFX and previously selected Mixkit Free music sources checked 24/11/2026. See CREDITS.txt and audio/*manifest.json. Original-quality Kenney ZIP fetch returned non-ZIP response; retained diagnostics, used explicitly labeled bundled OGG previews. No claim of original FLAC/WAV.', '', 'Measured stereo/mono on exported MP4: see qa/main-verification.json and square-verification.json. Waveforms and before/after frames retained for every cue. No direct listening or continuous AV claim.', '', 'Five spots to check with headphones:']
 lines += [f"- {stamp(c['time'])}: {c['description']} ({c['scene']})." for c in risks];(B/'SOUND.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print('SOUND EVIDENCE',len(cues),flush=True)
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='sources':source()
 elif mode=='sound':sound()
 elif mode=='export':export(sys.argv[2])
 else:verify(mode)

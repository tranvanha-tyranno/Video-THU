"""r08 action-region diagnostics and actual horizontal master QA."""
import sys,json,subprocess,hashlib,shutil,math
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'videos/2026-11-23-vingroup-75-ty';B=BASE/'r08-action-film';Q=B/'qa';Q.mkdir(exist_ok=True);PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-action-film';FF=imageio_ffmpeg.get_ffmpeg_exe();PLAN=json.loads((B/'timeline.json').read_text(encoding='utf-8'))
def save(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(*args):return subprocess.run([FF,'-hide_banner','-y',*map(str,args)],capture_output=True,check=True)
def sheet(items,name,cols=3,w=480,h=270):
 for off in range(0,len(items),12):
  group=items[off:off+12];out=Image.new('RGB',(cols*w,((len(group)+cols-1)//cols)*(h+25)),'#d8d9d2');d=ImageDraw.Draw(out)
  for i,(label,im) in enumerate(group):
   im=im.copy();im.thumbnail((w,h));x=i%cols*w;y=i//cols*(h+25);out.paste(im,(x,y+25));d.text((x+5,y+5),label,fill='#14283d')
  out.save(Q/f'{name}-{off//12+1:02}.jpg',quality=93)
def spans(times,flags):
 out=[];begin=None
 for i,flag in enumerate(flags+[False]):
  if flag and begin is None:begin=i
  if not flag and begin is not None:
   end=min(i,len(times)-1)
   if times[end]-times[begin]>=.75:out.append(dict(start=times[begin],end=times[end],duration=times[end]-times[begin]))
   begin=None
 return out
def proofs():
 results=[]
 for f in sorted((B/'renders').glob('proof-*.mp4')):
  v=cv2.VideoCapture(str(f));fps=v.get(cv2.CAP_PROP_FPS);n=0;previous=None;diff=[];times=[];items=[]
  while True:
   ok,a=v.read()
   if not ok:break
   if n%3==0:
    # Main action region only. Excludes owl, subtitles and persistent headers.
    small=cv2.resize(a,(480,270));region=small[70:218,80:455].astype(np.float32)
    if previous is not None:diff.append(float(np.abs(region-previous).mean()));times.append(n/fps)
    previous=region
   if n%15==0 or n==0:items.append((f.stem+f' {n/fps:.2f}s',Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))))
   n+=1
  v.release();sheet(items,'dense-'+f.stem,4,400,225);near=spans(times,[x<.07 for x in diff]);results.append(dict(proof=f.name,frames=n,duration=n/fps,meanActionRegionDiff=float(np.mean(diff)),nearFrozenCandidates=near,scope='MAD over main subject excludes owl/captions. No aesthetic acceptance inferred; inspect candidate spans and semantic changes in dense frames.'))
 save(Q/'proof-motion-diagnostics.json',results);print('PROOF DIAGNOSTICS',len(results),[(r['proof'],r['nearFrozenCandidates']) for r in results],flush=True)
def export():
 p=B/'exports/Vingroup-r08-16x9.mp4';run('-i',B/'renders/picture-full.mp4','-i',B/'audio/final-mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-t',PLAN['durationFrames']/30,'-video_track_timescale','90000','-movflags','+faststart',p);print('EXPORTED',p.stat().st_size,flush=True)
def splice():
 # Two late cash-continuity corrections: retain full after-inflow account state,
 # rather than refilling it when the camera revisits it without another receipt.
 # Preserve the complete pre-correction picture and all audio byte-for-byte.
 original=B/'renders/picture-before-cash-continuity.mp4';target=B/'renders/picture-full.mp4'
 if not original.exists():shutil.copy2(target,original)
 folder=B/'renders/cash-continuity-parts';folder.mkdir(exist_ok=True);parts=[];cursor=0;records=[]
 selected=[s for s in PLAN['scenes'] if s['id'] in ['s15','s18']]
 for s in selected+[None]:
  first=round(s['start']*30) if s else PLAN['durationFrames']
  if first>cursor:
   out=folder/f'keep-{cursor}-{first}.mp4'
   if not out.exists():run('-v','error','-i',original,'-vf',f'trim=start_frame={cursor}:end_frame={first},setpts=PTS-STARTPTS,scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-r','30','-video_track_timescale','90000',out)
   parts.append(out)
  if s:
   patch=B/'renders'/('repair-'+s['id']+'.mp4');assert patch.exists();last=first+round(s['duration']*30);out=folder/('patch-'+s['id']+'.mp4');run('-v','error','-i',patch,'-map','0:v:0','-vf','scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-r','30','-video_track_timescale','90000',out);parts.append(out);records.append(dict(scene=s['id'],startFrame=first,endFrameExclusive=last,patchSHA256=sha(patch),correction='After-inflow cash remains full when revisited; no second receipt/payment is implied.'));cursor=last
 listing=folder/'concat.txt';listing.write_text('\n'.join("file '"+p.resolve().as_posix()+"'" for p in parts)+'\n',encoding='utf-8')
 run('-v','error','-f','concat','-safe','0','-i',listing,'-an','-c:v','copy','-video_track_timescale','90000','-movflags','+faststart',target)
 save(Q/'cash-continuity-repair.json',dict(originalSHA256=sha(original),finalPictureSHA256=sha(target),selected=records,mixSHA256=sha(B/'audio/final-mix.wav'),narrationChanged=False,timingChanged=False,scope='Only selected scenes rendered again from changed source; retained intervals reencoded at same30fps/1080p. Compression residual means encoded images are not claimed pixel-identical. Full final decode/audio verification still required.'));print('CASH CONTINUITY REPAIRED',len(records),flush=True)
def pcm(p):return np.frombuffer(run('-v','error','-i',p,'-vn','-ac','1','-ar','16000','-f','f32le','-').stdout,np.float32)
def verify():
 p=B/'exports/Vingroup-r08-16x9.mp4';v=cv2.VideoCapture(str(p));W0,H0=round(v.get(cv2.CAP_PROP_FRAME_WIDTH)),round(v.get(cv2.CAP_PROP_FRAME_HEIGHT));fps=v.get(cv2.CAP_PROP_FPS);v.release();assert (W0,H0,fps)==(1920,1080,30)
 W,H=480,270;process=subprocess.Popen([FF,'-v','error','-threads','2','-i',str(p),'-an','-vf',f'scale={W}:{H}','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 shots=[dict(s=s,shot=sh) for s in PLAN['scenes'] for sh in s['shots']];frames={round((a['s']['start']+a['shot']['start']+a['shot']['duration']*f)*30):(a['shot']['id']+' '+a['shot']['mode']+f' {f:.2f}') for a in shots for f in [.16,.65,.94]};frames.update({0:'FIRST',PLAN['durationFrames']-1:'LAST'})
 n=0;idx=0;errors=[];means=[];std=[];times=[];deltas=[];prev=None;templates={};poseCounts={};samples=[]
 while True:
  raw=process.stdout.read(W*H*3)
  if len(raw)!=W*H*3:break
  a=np.frombuffer(raw,np.uint8).reshape(H,W,3);time=n/30
  while idx<len(PLAN['scenes'])-1 and time>=PLAN['scenes'][idx]['start']+PLAN['scenes'][idx]['duration']-1e-7:idx+=1
  s=PLAN['scenes'][idx];t=time-s['start'];pose=next((x for x in reversed(s['poses']) if t>=x['time']),s['poses'][0]);name=pose['pose'];poseCounts[name]=poseCounts.get(name,0)+1
  if name not in templates:
   im=Image.open(PUB/'owl'/(name+'.png')).convert('RGBA');factor=min(240/im.width,255/im.height)/4;fw,fh=im.width*factor,im.height*factor;im=np.array(im.resize((max(1,round(fw)),max(1,round(fh))),Image.Resampling.LANCZOS));mask=cv2.erode((im[:,:,3]>253).astype(np.uint8),np.ones((3,3),np.uint8))>0;templates[name]=(im[:,:,:3],mask,fw,fh)
  template,mask,fw,fh=templates[name];z=max(0,min(1,(t-pose['time'])/.14));motion=(1-z*z*(3-2*z))*6;x=round(38/4+(240/4-fw)/2);y=round((795+motion)/4+(255/4-fh)/2);h,w=template.shape[:2];crop=a[y:y+h,x:x+w]
  assert crop.shape==template.shape;errors.append(float(np.abs(crop.astype(float)-template)[mask].mean()))
  gray=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY);means.append(float(gray.mean()));std.append(float(gray.std()))
  if n%3==0:
   region=a[70:218,80:455].astype(np.float32)
   if prev is not None:deltas.append(float(np.abs(region-prev).mean()));times.append(time)
   prev=region
  if n in frames:samples.append((n,frames[n]))
  n+=1
  if n%3000==0:print('DECODED',n,flush=True)
 assert process.wait()==0,process.stderr.read().decode();assert n==PLAN['durationFrames'];assert len(errors)==n;assert np.median(errors)<35;assert min(std)>3
 cap=cv2.VideoCapture(str(p));images=[]
 for f,label in samples:
  cap.set(cv2.CAP_PROP_POS_FRAMES,f);ok,a=cap.read();assert ok;images.append((label+f' @{f/30:.3f}',Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))))
 cap.release();sheet(images,'export-shots')
 a=pcm(p);b=pcm(B/'audio/final-mix.wav');length=min(len(a),len(b));corr=float(np.corrcoef(a[:length],b[:length])[0,1]);assert corr>.99
 loud={}
 for mode in ['stereo','mono']:
  args=['-i',str(p)]+(['-ac','1'] if mode=='mono' else [])+['-af','loudnorm=I=-16:TP=-4:LRA=9:print_format=json','-f','null','-'];r=run(*args);text=r.stderr.decode('utf-8',errors='replace');(Q/f'{mode}-loudness.txt').write_text(text,encoding='utf-8');data=json.loads(text[text.rfind('{'):text.rfind('}')+1]);assert float(data['input_tp'])<-4;assert -17<float(data['input_i'])<-15;loud[mode]=data
 frozen=spans(times,[x<.07 for x in deltas]);res=dict(file=str(p),sha256=sha(p),durationSeconds=n/fps,decodedFrames=n,width=W0,height=H0,fps=fps,aspect='16:9 only',mascotFramesChecked=len(errors),mascotPoseFrames=poseCounts,mascotRGBErrorMedian=float(np.median(errors)),mascotRGBErrorP99=float(np.percentile(errors,99)),audioCorrelationToExactMix=corr,mixSHA256=sha(B/'audio/final-mix.wav'),r07MixSHA256=sha(BASE/'r07-directed/audio/final-mix.wav'),loudness=loud,nearFrozenCandidates=frozen,minimumLumaStd=min(std),scope='Full decode/audio/mascot diagnostics and native sampled shot frames. Action-region motion deltas do not establish semantic quality or aesthetic/user approval; every long suspect hold requires actual review.',userApproval='pending')
 assert res['mixSHA256']==res['r07MixSHA256'];save(Q/'verification.json',res);print('VERIFIED',n,'frames',round(corr,6),'loudness',loud['stereo']['input_i'],loud['stereo']['input_tp'],'motionCandidates',len(frozen),flush=True)
if __name__=='__main__':{'proofs':proofs,'splice':splice,'export':export,'verify':verify}[sys.argv[1]]()

"""Inspect actual proof exports, separate measurements from editorial observations."""
import json,subprocess,hashlib,sys
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[2]
B=ROOT/'videos/2026-11-23-vingroup-75-ty/r05-hybrid-study'
Q=B/'qa';Q.mkdir(exist_ok=True)
FF=imageio_ffmpeg.get_ffmpeg_exe()
def pcm(path,start=None,duration=None):
 args=[FF,'-v','error']
 if start is not None:args+=['-ss',str(start)]
 args+=['-i',str(path)]
 if duration is not None:args+=['-t',str(duration)]
 args+=['-vn','-ac','1','-ar','16000','-f','f32le','-']
 return np.frombuffer(subprocess.check_output(args),dtype='<f4')
def run():
 mode=sys.argv[1] if len(sys.argv)>1 else 'main'
 path=B/'renders'/f'{mode}-hybrid-study.mp4'
 assert path.exists(),path
 plan=json.loads((ROOT/'videos/2026-11-23-vingroup-75-ty/r04/timeline.json').read_text(encoding='utf8'))
 selected=[s for s in plan['scenes'] if s['id'] in ['u09','u19','u25']]
 lengths=[round(s['duration']*30) for s in selected];expected=sum(lengths)
 cap=cv2.VideoCapture(str(path));frames=0;items=[];diffs=[];owl=[];prev=None;reference=None
 fps=cap.get(cv2.CAP_PROP_FPS);width=cap.get(cv2.CAP_PROP_FRAME_WIDTH);height=cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
 while True:
  ok,bgr=cap.read()
  if not ok:break
  small=cv2.resize(bgr,(480,270));body=small[50:235,75:475]
  if prev is not None:diffs.append(float(np.abs(body.astype(float)-prev).mean()))
  prev=body
  if mode=='main':
   crop=small[196:231,15:40].astype(float)
   if reference is None:reference=crop.copy()
   owl.append(float(np.abs(crop-reference).mean()))
  if frames%8==0 or frames in [lengths[0]-1,lengths[0],sum(lengths[:2])-1,sum(lengths[:2]),expected-1]:
   im=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB));im.thumbnail((480,270));items.append((frames,im))
  frames+=1
 cap.release();assert frames==expected,(frames,expected);assert fps==30,fps
 for offset in range(0,len(items),12):
  group=items[offset:offset+12];sheet=Image.new('RGB',(1440,1160),'#142133');draw=ImageDraw.Draw(sheet)
  for i,(f,im) in enumerate(group):
   x=i%3*480;y=i//3*290;sheet.paste(im,(x,y));draw.text((x+10,y+272),f'{f/30:.3f}s / frame{f}',fill='white')
  sheet.save(Q/f'{mode}-motion-{offset//12+1:02}.jpg',quality=90)
 raw=ROOT/'videos/2026-11-23-vingroup-75-ty/r02/audio/final-mix.wav'
 public=ROOT/'workflows/reference-video/cinematic/public/vingroup-real/final-mix.wav'
 digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 assert digest(raw)==digest(public)
 target=pcm(path);ref=np.concatenate([pcm(raw,round(s['start']*30)/30,n/30) for s,n in zip(selected,lengths)])
 n=min(len(target),len(ref));a=target[:n];r=ref[:n]
 corr=float(np.corrcoef(a,r)[0,1]);assert corr>.98,corr
 result={'file':str(path),'sha256':digest(path),'decodedFrames':frames,'expectedFrames':expected,'fps':fps,'width':width,'height':height,'durationSeconds':frames/fps,'selectedIntervals':[{ 'scene':s['id'],'sourceStartFrame':round(s['start']*30),'lengthFrames':n} for s,n in zip(selected,lengths)],'exactSourceMixSHA256':digest(raw),'decodedAACVersusExactSelectedSourceCorrelation':corr,'owlInnerRegionMeanAbsoluteChangeMax':max(owl) if owl else None,'owlScope':'Every decoded frame, fixed inner mascot ROI against first frame; continuity evidence, not logo detection','bodyMADMedian':float(np.median(diffs)),'bodyMADP95':float(np.percentile(diffs,95)),'sampledMotionFrames':len(items),'warning':'Pixel metrics, source hash and audio correlation do not establish aesthetic approval or listening. Motion samples must actually be inspected; source-film assets were not used in output.'}
 (Q/f'{mode}-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':run()

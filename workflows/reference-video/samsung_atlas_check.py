import sys,subprocess,json,re,shutil
from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw
from samsung_atlas import B,OLD,ROOT,A,VID,P,FF,ff,read,put,sha
PROBE=ROOT/'workflows/reference-video/cinematic/node_modules/@remotion/compositor-win32-x64-msvc/ffprobe.exe'
def sheet(path,frames,out,col=4,width=328):
 cap=cv2.VideoCapture(str(path));h=round(width*9/16);img=Image.new('RGB',(width*col,(h+18)*((len(frames)+col-1)//col)), '#163030');d=ImageDraw.Draw(img)
 for i,n in enumerate(frames):
  cap.set(cv2.CAP_PROP_POS_FRAMES,n);ok,bgr=cap.read();assert ok,(path,n)
  x=i%col*width;y=i//col*(h+18);img.paste(Image.fromarray(cv2.cvtColor(cv2.resize(bgr,(width,h),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)),(x,y));d.text((x+5,y+h),f'{n/30:.2f}s  /  f{n}',fill='white')
 cap.release();img.save(out,quality=88)
def proofs():
 for a,z in [(171,339),(2312,2501),(4985,5160),(6960,7102)]:
  src=B/f'renders/proof-{a}.mp4';out=B/f'qa/av-{a}.mp4'
  ff('-i',src,'-ss',f'{a/30:.9f}','-i',B/'audio/mix.wav','-map','0:v:0','-map','1:a:0','-t',f'{(z-a+1)/30:.9f}','-c:v','copy','-c:a','aac',out)
  sheet(out,list(range(0,z-a+1,15)),B/f'qa/proof-sheet-{a}.jpg',4,280)
def qa():
 plan=read(B/'timeline.json');q=B/'qa'
 r=json.loads(subprocess.check_output([str(PROBE),'-v','error','-show_streams','-show_format','-of','json',str(VID)]));v,a=r['streams'];assert(v['width'],v['height'],v['r_frame_rate'],v['nb_frames'])==(1920,1080,'30/1','7103') and a['codec_name']=='aac'
 pts=json.loads(subprocess.check_output([str(PROBE),'-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(VID)]))
 pts=np.array([float(x['best_effort_timestamp_time']) for x in pts['frames']]);err=float(np.max(abs(np.diff(pts)-1/30)));assert len(pts)==7103 and err<.000002
 result=subprocess.run([FF,'-hide_banner','-nostats','-xerror','-i',str(VID),'-map','0:v:0','-map','0:a:0','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-'],capture_output=True,text=True,check=True)
 loud=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',result.stderr)[-1]);assert -17<=float(loud['input_i'])<=-15 and float(loud['input_tp'])<=-4
 for i in range(4):
  frames=list(range(i*60*30,min(7103,(i+1)*60*30),90))
  sheet(VID,frames,q/f'master-{i+1}.jpg')
 for first,last in [(2312,2502),(3190,3320),(4699,4887),(5008,5217),(6800,7103)]:sheet(VID,list(range(first,last,15)),q/f'action-{first}.jpg',4,266)
 put(q/'checks.json',dict(frames=len(pts),width=v['width'],height=v['height'],fps=v['r_frame_rate'],duration=r['format']['duration'],audio=a['codec_name'],loudness=loud['input_i'],peak=loud['input_tp'],maxCadenceError=err,fullDecode=True,sha256=sha(VID),liveFrames=sum(w['toFrame']-w['fromFrame'] for w in plan['liveWindows']),photo=read(B/'photo-treatment.json'),captionCount=len(plan['captions']),voiceSourceSHA256=sha(A/'audio/voice-normalized.wav')))
def pack():
 d=Path.home()/'Documents/output/Samsung-kiem-tien-r07';d.mkdir(parents=True,exist_ok=True)
 for src in [VID,OLD/'exports/Samsung-16x9.srt',OLD/'exports/NGUON.md',B/'qa/checks.json',B/'qa/REVIEW.md']:
  dst=d/src.name
  if dst.exists():assert sha(dst)==sha(src)
  else:shutil.copy2(src,dst)
  assert sha(src)==sha(dst)
 put(B/'qa/delivery.json',{p.name:sha(p) for p in d.iterdir() if p.is_file()});print(d/VID.name)
def mascot():
 # Reuse the calibrated sprite-interior check for exactly the same output geometry.
 import samsung_energy_delivery as check
 check.B=B;check.PUB=P;check.VIDEO=VID;check.encoded_qa()
def sources():
 plan=read(B/'timeline.json');master=cv2.VideoCapture(str(VID));foot=[];reports=[]
 def fetch(c,n):
  c.set(cv2.CAP_PROP_POS_FRAMES,n);ok,im=c.read();assert ok,n
  return im
 def mae(im,other):
  return float(np.mean(cv2.absdiff(cv2.resize(im,(200,108),interpolation=cv2.INTER_AREA),cv2.resize(other,(200,108),interpolation=cv2.INTER_AREA))))
 for win in plan['liveWindows']:
  a,z=win['fromFrame'],win['toFrame'];src=cv2.VideoCapture(str(P/'media'/(win['asset']+'.mp4')));start=round(win['sourceOffset']*30)
  assert start+z-a<=int(src.get(cv2.CAP_PROP_FRAME_COUNT)),win
  errors=[]
  for n in [a,(a+z)//2,z-1]:
   x=fetch(master,n)[220:746,350:1700];y=fetch(src,start+n-a)[220:746,350:1700];errors.append(mae(x,y))
  src.release();foot.append(dict(asset=win['asset'],start=a,end=z,comparisonMAE=errors))
 for k,e in plan['fullEvidence'].items():
  im=cv2.imread(str(P/'pages'/(k+'.png')));errors=[]
  for n in [e['fromFrame'],(e['fromFrame']+e['toFrame'])//2,e['toFrame']-1]:
   t=max(0,min(1,(n-e['fromFrame']-12)/52));w=1415+27*t*t*(3-2*t);h=w*9/16;x=1880-w;y=510-h/2
   assert 0<x<1880 and 0<y and y+h<930
   crop=fetch(master,n)[round(y):round(y+h),round(x):1880];errors.append(mae(im,crop))
  reports.append(dict(page=k,fullPageMAE=errors))
 master.release();put(B/'qa/source-checks.json',dict(footage=foot,documents=reports))
 assert max(max(v['comparisonMAE']) for v in foot)<8,foot
 assert max(max(v['fullPageMAE']) for v in reports)<6,reports
if __name__=='__main__':globals()[sys.argv[1]]()

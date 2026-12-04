from pathlib import Path
import json, subprocess as sp, re, hashlib
import numpy as np
import cv2, imageio_ffmpeg
from PIL import Image, ImageOps, ImageDraw
B=Path(__file__).resolve().parent;Q=B/'qa';F=imageio_ffmpeg.get_ffmpeg_exe();V=B/'Hoa-Phat-OVA-09m45.mp4'
tl=json.loads((B/'timeline.json').read_text('utf8'));photos=json.loads((B/'photos-final.json').read_text('utf8'));N=sum(s['frames'] for s in tl)
def audio(path):
 a=sp.run([F,'-hide_banner','-nostats','-i',str(path),'-vn','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-'],check=True,capture_output=True).stderr.decode('utf8','replace')
 return json.loads(re.search(r'\{\s*"input_i".*?\}',a,re.S)[0]),[l.strip() for l in a.splitlines() if 'Duration:' in l or 'Stream #0:' in l][:3]
def strip(label,frames,target=V):
 cap=cv2.VideoCapture(str(target));assert cap.isOpened(),target;w,h=248,139;img=Image.new('RGB',(4*252,((len(frames)+3)//4)*160),'#172b3b');draw=ImageDraw.Draw(img)
 for i,(f,title) in enumerate(frames):
  cap.set(cv2.CAP_PROP_POS_FRAMES,f);ok,a=cap.read();assert ok,(target,f)
  q=Image.fromarray(cv2.cvtColor(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB));x=i%4*252;y=i//4*160;img.paste(q,(x,y));draw.text((x+2,y+h),f'{f}  {title}',fill='white')
 cap.release();img.save(Q/(label+'.jpg'),quality=94)
def check():
 ref=[];exp=np.zeros(N,dtype='int16')
 for i,s in enumerate(photos):
  v=Image.new('RGB',(1920,1080),'#112639');q=ImageOps.contain(Image.open(B/'public/long'/(s['id']+'.jpg')).convert('RGB'),(1920,987));v.paste(q,((1920-q.width)//2,(987-q.height)//2))
  ref.append(np.array(v.crop((620,230,1560,790)).resize((36,22),Image.Resampling.BOX),dtype='float32'));exp[s['startFrame']:s['endFrameExclusive']]=i+1
 ref=np.array(ref);arr=[];distances=[]
 p=sp.Popen([F,'-hide_banner','-loglevel','error','-i',str(V),'-an','-vf','crop=940:560:620:230,scale=36:22:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 for raw in iter(lambda:p.stdout.read(36*22*3),b''):
  d=np.abs(ref-np.frombuffer(raw,np.uint8).reshape(22,36,3)).mean(axis=(1,2,3));idx=d.argmin();arr.append(idx+1 if d[idx]<9 else 0);distances.append(float(d[idx]))
 assert p.wait()==0 and len(arr)==N
 arr=np.array(arr);wrong=np.flatnonzero(exp!=arr);aud,meta=audio(V)
 report=dict(frames=len(arr),fps=30,seconds=N/30,photos=int((arr>0).sum()),percentage=float((arr>0).mean()*100),photoMismatches=wrong[:60].tolist(),maxPhotoMAE=max(np.array(distances)[exp>0]),minNonPhotoMAE=min(np.array(distances)[exp==0]),audio=aud,streams=meta,sha256=hashlib.sha256(V.read_bytes()).hexdigest())
 (Q/'verified.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),'utf8');print(report,flush=True)
 assert len(wrong)==0 and N==17550 and report['photos']==3510 and '1920x1080' in str(meta) and '30 fps' in str(meta)
 assert -17.1<float(aud['input_i'])<-14.9 and float(aud['input_tp'])<=-4
 master=cv2.VideoCapture(str(V));cuterr=[]
 listing=[('opening',0,1945)]+[(s['id'],s['fromFrame'],s['frames']) for s in tl if s['fromFrame']>=1945]
 for name,st,num in listing:
  src=cv2.VideoCapture(str(B/'parts'/(name+'.mp4')))
  for k in [0,num//2,num-1]:
   master.set(cv2.CAP_PROP_POS_FRAMES,st+k);src.set(cv2.CAP_PROP_POS_FRAMES,k);ok,img=master.read();ok2,org=src.read();assert ok and ok2
   if cv2.norm(img,org,cv2.NORM_INF)>4:cuterr.append([name,k])
  src.release()
 master.release();(Q/'cut-compare.json').write_text(json.dumps({'samples':len(listing)*3,'mismatches':cuterr}),encoding='utf8');assert not cuterr,cuterr
 strip('whole-a',[(s['fromFrame']+s['frames']//2,s['id']) for s in tl[:21]])
 strip('whole-b',[(s['fromFrame']+s['frames']//2,s['id']) for s in tl[21:]])
 strip('action-check',[(f,str(f)) for f in [0,35,381,405,499,540,5265,5293,7062,7080,7110,7139,7180,7528,7551,7579,8756,8770,8794,12640,12669,12705,17478,17549]])
if __name__=='__main__':check()


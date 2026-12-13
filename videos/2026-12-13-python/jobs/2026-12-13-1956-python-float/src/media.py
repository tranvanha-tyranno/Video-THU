from pathlib import Path
import cv2,numpy as np,hashlib,json,shutil
from PIL import Image
B=Path(__file__).resolve().parents[1];R=B.parents[3];P=B/'.renders/public';A=B/'assets';T=P/'real';T.mkdir(exist_ok=True,parents=True);cv2.setNumThreads(3)
logo=Image.open(R/'workflows/reference-video/brand/technology/logo.png').convert('RGBA');logo.crop(logo.getbbox()).save(P/'v.png');shutil.copy2(A/'mono.ttf',P/'mono.ttf');shutil.copy2(R/'videos/2026-11-25-hoa-phat/r09-ova/public/fonts/BeVietnamPro-Bold.ttf',P/'bold.ttf')
# One distinct original frame per output frame, 24 -> 30 fps. No optical interpolation.
shots=[(90,262,41646,30),(483,653,1666,19),(813,918,41652,79),(2641,2734,1781,147),(3077,3257,18263,66)]
rows=[];samples=[]
for start,end,k,offset in shots:
 src=A/f'{k}.mp4';meta=json.loads((A/f'{k}.meta.json').read_text('utf8'));assert hashlib.sha256(src.read_bytes()).hexdigest()==meta['sha256'];cap=cv2.VideoCapture(str(src));cap.set(cv2.CAP_PROP_POS_FRAMES,offset);fps=cap.get(5);prev=None
 for i in range(start,end):
  ok,fr=cap.read();assert ok
  im=cv2.resize(fr,(1080,608),interpolation=cv2.INTER_AREA);small=cv2.resize(im,(288,162));motion=float(cv2.absdiff(small,prev).mean()) if prev is not None else None;prev=small
  if i in [start,start+(end-start)//3,start+2*(end-start)//3,end-1]:
   visual=small.copy();cv2.putText(visual,str(i),(8,150),0,.63,(50,230,255),1,cv2.LINE_AA);samples.append(visual)
  cv2.imwrite(str(T/f'{i}.jpg'),im,[1,96]);rows.append(dict(frame=i,asset=k,src=offset+i-start,seconds=round((offset+i-start)/fps,6),fps=fps,motion=motion))
 cap.release();print(k,start,end,flush=True)
assert len(rows)==720 and len(set(q['frame'] for q in rows))==720
(B/'src/footage.json').write_text(json.dumps(rows,indent=1),'utf8');cv2.imwrite(str(B/'frames/sources.jpg'),np.vstack([np.hstack(samples[i:i+4])for i in range(0,len(samples),4)]),[1,94]);print('min motion',min(q['motion'] for q in rows if q['motion'] is not None))

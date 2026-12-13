from pathlib import Path
import cv2,json,shutil,sys
from PIL import Image
import numpy as np
B=Path(__file__).resolve().parents[1];R=B.parents[3];A=B/'assets';P=B/'.renders'/'public';P.mkdir(parents=True,exist_ok=True)
T=P/'real';T.mkdir(exist_ok=True)
img=Image.open(R/'workflows/reference-video/brand/technology/logo.png').convert('RGBA');img.crop(img.getbbox()).save(P/'v.png')
shutil.copy(R/'videos/2026-11-25-hoa-phat/r09-ova/public/fonts/BeVietnamPro-Bold.ttf',P/'bold.ttf')
shutil.copy(A/'beta.mp4',P/'beta.mp4')
Image.open(A/'lab.jpg').convert('RGB').resize((1080,720),Image.Resampling.LANCZOS).save(P/'lab.jpg',quality=98)
cap=cv2.VideoCapture(str(A/'beta.mp4')); ok,im=cap.read();cv2.imwrite(str(P/'before.png'),im);cap.set(1,239); ok,im=cap.read();cv2.imwrite(str(P/'after.png'),im);cap.release()
if 'static' in sys.argv:quit()
cap=cv2.VideoCapture(str(A/'install.webm'));fps=cap.get(5);rows=[];prev=None
for x,y,sec in [(447,599,178.4),(599,687,485.4),(687,807,505.8)]:
 start=round(sec*fps);cap.set(1,start);print(start,cap.get(1),flush=True)
 for i in range(x,y):
  ok,im=cap.read();assert ok
  im=cv2.resize(im,(1080,570),interpolation=cv2.INTER_AREA);small=cv2.resize(im,(240,126));err=float(cv2.absdiff(small,prev).mean()) if prev is not None else None
  if err is not None and (err>8 or err==0):print(i,round(err,2))
  prev=small;cv2.imwrite(str(T/f'{i}.jpg'),im,[1,96]);rows.append(dict(frame=i,src=start+i-x,sec=round((start+i-x)/fps,5),change=err))
cap.release();assert len(rows)==360
(B/'src/footage.json').write_text(json.dumps(rows,indent=1),'utf8');print('ready',len(rows))


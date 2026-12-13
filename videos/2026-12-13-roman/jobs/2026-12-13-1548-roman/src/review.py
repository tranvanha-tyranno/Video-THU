from pathlib import Path
import cv2,numpy as np,sys,json
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parents[1];p=Path(sys.argv[1]).resolve();D=B/'frames'/p.stem;D.mkdir(exist_ok=True)
cap=cv2.VideoCapture(str(p));print(p,cap.get(3),cap.get(4),cap.get(7),flush=True);cv2.setNumThreads(2)
sets={'hook':[0,31,50,63,97,155,184,249,275,310,333,384], 'live':[424,447,489,530,560,589,618,660,688,722,764,800], 'optic':[823,855,885,916,945,978,1008,1037,1067,1080,1103,1133], 'beta':[1140,1166,1210,1255,1282,1329,1372,1410,1442,1480,1553,1591], 'out':[1625,1650,1680,1704,1720,1744,1762,1799]}
S={f:None for v in sets.values() for f in v};actual=0;changes=[];logos=[];prev=None
for i in range(1800):
 ok,im=cap.read();assert ok,i
 if i==12 and im.shape[1]==1080:cv2.imwrite(str(B/'exports/Roman-cover.jpg'),im,[1,97])
 if i in S:S[i]=cv2.resize(im,(280,560),interpolation=cv2.INTER_AREA)
 sm=cv2.resize(im,(360,720),interpolation=cv2.INTER_AREA);logo=sm[75:109,27:58,:];
 if prev is None:ref=logo.copy()
 logos.append(round(float(cv2.matchTemplate(logo,ref,cv2.TM_CCOEFF_NORMED)[0,0]),4))
 if prev is not None: changes.append(round(float(cv2.absdiff(sm,prev).mean()),4))
 prev=sm
 if 447<=i<807:
  rs=cv2.resize(cv2.imread(str(B/f'.renders/public/real/{i}.jpg')),(360,190),interpolation=cv2.INTER_AREA);roi=rs[60:110,48:289];fr=sm[320:385,42:294];v=cv2.matchTemplate(fr,roi,cv2.TM_CCOEFF_NORMED).max()
  if v>.89:actual+=1
  elif i%20==0:print(i,v)
cap.release()
for key,items in sets.items():
 a=[]
 for f in items:
  img=S[f];cv2.putText(img,str(f),(7,28),0,.68,(55,220,255),1,cv2.LINE_AA);a.append(img)
 sheet=np.vstack([np.hstack(a[i:i+4]) for i in range(0,len(a),4)]);cv2.imwrite(str(D/(key+'.jpg')),sheet,[1,93])
result={'frames':len(logos),'logo_min':min(logos),'live_frame_matches':actual,'cuts':[(int(i)+1,changes[i]) for i in np.argsort(changes)[-20:][::-1]],'max_static_run':max(map(len,''.join('x' if v<.015 else ' ' for v in changes).split()),default=0),'sampled_frames':sets};print(result);(D/'review.json').write_text(json.dumps(result,indent=2))


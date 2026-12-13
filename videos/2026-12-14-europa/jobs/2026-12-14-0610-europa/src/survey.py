from pathlib import Path
import numpy as np, cv2,sys,math,json
B=Path(__file__).resolve().parents[1];A=B/'assets';F=B/'frames'; cv2.setNumThreads(2)
for key in sys.argv[1:] or [29,14,7]:
 v=cv2.VideoCapture(str(A/f'reel{key}.mp4'));ft=v.get(5);n=int(v.get(7));print(key,'fps',ft,n,n/ft,'size',v.get(3),v.get(4));k=max(1,round(n/54/ft));lst=[]
 for j in range(0,math.floor(n/ft),k):
  v.set(0,j*1000);ok,im=v.read()
  if not ok:break
  im=cv2.resize(im,(240,135),interpolation=cv2.INTER_AREA);cv2.rectangle(im,(0,109),(47,135),(0,0,0),-1);cv2.putText(im,str(j),(2,130),0,.52,(125,250,255),1,16);lst.append(im)
 v.release()
 if len(lst):
  while len(lst)%5:lst.append(np.zeros_like(lst[0]))
  cv2.imwrite(str(F/f'scan{key}.jpg'),np.vstack([np.hstack(lst[i:i+5]) for i in range(0,len(lst),5)]),[1,90]);print('ok',key,len(lst))

import cv2, numpy as np,sys,json
from pathlib import Path
B=Path(__file__).resolve().parents[1]; A=B/'assets';V=cv2.VideoCapture(str(A/'install.webm'));F=B/'frames';cv2.setNumThreads(3)
if 'scan' in sys.argv:
 for a in [[20,24,27,30,33,36,125,134,137,140,144,148],[171,177,182,185,190,194,201,205,213,220,237,242],[481,485,490,494,502,506,510,514,519,523,529,535]]:
  lst=[]
  for t in a:
   V.set(1,round(t*V.get(5)));_,im=V.read();im=cv2.resize(im,(360,190),interpolation=cv2.INTER_AREA);cv2.putText(im,str(t),(10,175),0,.57,(0,210,255),1,16);lst.append(im)
  cv2.imwrite(str(F/('real%d.jpg'%a[0])),np.vstack([np.hstack(lst[j:j+3]) for j in range(0,12,3)]));print(a[0],flush=True)


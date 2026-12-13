from pathlib import Path
import cv2, numpy as np, sys
B=Path(__file__).resolve().parents[1]
for name in sys.argv[1:]:
 p=B/'assets'/name; v=cv2.VideoCapture(str(p));print(p.name,[v.get(k) for k in [3,4,5,7]],flush=True);n=int(v.get(7));r=v.get(5);w,h=288,round(288*v.get(4)/v.get(3));lst=[]
 for ix in range(24):
  num=int(n*(ix+.18)/24);v.set(1,num);ret,im=v.read()
  if ret:
   im=cv2.resize(im,(w,h),interpolation=3);cv2.putText(im,'%5.2f'%(num/r),(8,h-10),0,.52,(0,230,255),1,16);lst.append(im)
 if len(lst)>=24: cv2.imwrite(str(B/'frames'/(p.name+'.jpg')),np.vstack([np.hstack(lst[i:i+4]) for i in range(0,24,4)]))
 v.release()

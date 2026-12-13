import cv2,numpy as np,sys
from pathlib import Path
B=Path(__file__).resolve().parents[1];cv2.setNumThreads(3);lst=[]
for p in sorted((B/'assets').glob('*.mp4')):
 cap=cv2.VideoCapture(str(p));n=int(cap.get(7));fps=cap.get(5);w,h=int(cap.get(3)),int(cap.get(4));print(p.name,n,fps,n/fps,w,h,flush=True)
 for k in range(4):
  idx=int(n*[.1,.33,.59,.84][k]);cap.set(1,idx);ret,im=cap.read();assert ret
  im=cv2.resize(im,(300,169),interpolation=cv2.INTER_AREA);cv2.putText(im,p.stem+' %5.2f'%(idx/fps),(6,159),0,.48,(50,231,255),1,16);lst.append(im)
 cap.release()
cv2.imwrite(str(B/'frames/choices.jpg'),np.vstack([np.hstack(lst[j:j+4]) for j in range(0,len(lst),4)]),[1,92])

from pathlib import Path
import cv2,numpy as np,json,shutil,hashlib
from PIL import Image
B=Path(__file__).resolve().parent;pub=B/'public';P=pub/'long';P.mkdir(parents=True,exist_ok=True)
prev=B.parent/'r02/public'
for n in ['motion/intro.jpg','hpg-r01/issuer.png','hpg-r01/market.png','vingroup-upgrade/media/document-closeup-7646681-12s.mp4','samsung-energy/fonts/BeVietnamPro-Bold.ttf']:
 target=pub/n;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(prev/n,target)
shutil.copytree(prev/'samsung-energy/owl',pub/'samsung-energy/owl',dirs_exist_ok=True)
# Pixel locations in the inspected QA thumbnails, never applied to the originals.
boxes={
'P01':[(589,364,623,387),(50,316,68,344)],
'P02':[(628,150,710,168),(821,98,857,117),(164,403,193,413),(601,401,631,414)],
'P06':[(211,298,305,322)],
'P07':[(352,130,476,152)],
'P08':[(628,79,644,90),(395,91,409,102)],
'P09':[(0,9,195,52),(610,14,814,62),(121,242,136,254),(250,236,265,248),(461,231,474,238),(573,224,590,238),(711,225,728,241)],
'P10':[(424,36,581,57),(468,343,487,371)],
'P11':[(558,98,717,137)],
'P12':[(325,119,367,138)]}
# Small expressions printed on the visible helmets; keep the person and helmet in place.
boxes['P04']=[(x-6,y-4,x+6,y+3) for x,y in [(52,432),(184,368),(252,320),(306,274),(396,253),(459,274),(514,222),(451,212),(535,174),(561,184),(628,195),(576,157),(673,157),(687,141),(824,155),(774,91),(722,79),(696,77),(669,126),(630,66),(440,43),(591,44),(474,18),(181,28),(285,28)]]
boxes['P05']=[(x-5,y-3,x+5,y+3) for x,y in [(354,258),(276,229),(229,212),(189,214),(163,215),(137,210),(114,209),(92,215),(51,211)]]
receipt=[]
for f in sorted((B/'originals').glob('*')):
 im=np.array(Image.open(f).convert('RGB'));h,w=im.shape[:2];bw,bh=Image.open(B/'qa'/(f.stem+'.jpg')).size
 mask=np.zeros((h,w),np.uint8)
 for x,y,r,b in boxes.get(f.stem,[]):cv2.rectangle(mask,(round(x*w/bw),round(y*h/bh)),(round(r*w/bw),round(b*h/bh)),255,-1)
 if mask.any():im=cv2.inpaint(im,mask,4,cv2.INPAINT_TELEA)
 out=Image.fromarray(im);out.thumbnail((2300,1600));out.save(P/(f.stem+'.jpg'),quality=94)
 receipt.append(dict(id=f.stem,originalSHA256=hashlib.sha256(f.read_bytes()).hexdigest(),displaySize=out.size,referenceSize=[bw,bh],identityRegions=boxes.get(f.stem,[])))
(B/'qa/photo-treatments.json').write_text(json.dumps(receipt,indent=2),encoding='utf8')


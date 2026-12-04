"""Full-frame temporal measurements and dense visual research of supplied OVA6."""
import cv2,json,hashlib,subprocess,sys
import numpy as np,imageio_ffmpeg
from pathlib import Path
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[2]
OLD=ROOT/'docs/video-references/2026-11-23-ova6-nail'
OUT=ROOT/'docs/video-references/2026-11-24-ova6-motion'
SOURCE=OLD/'source/reference.mp4'
FF=imageio_ffmpeg.get_ffmpeg_exe()
def save(name,data):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
def scan():
 OUT.mkdir(parents=True,exist_ok=True)
 old=json.loads((OLD/'source/receipt.json').read_text(encoding='utf-8'));digest=hashlib.sha256(SOURCE.read_bytes()).hexdigest();assert digest==old['sha256']
 original=Path(old['original']);assert hashlib.sha256(original.read_bytes()).hexdigest()==digest
 proc=subprocess.Popen([FF,'-v','error','-i',str(SOURCE),'-an','-vf','scale=192:108','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 previous=None;rows=[];last_hist=None;frame=0
 while True:
  raw=proc.stdout.read(192*108*3)
  if len(raw)!=192*108*3:break
  a=np.frombuffer(raw,np.uint8).reshape(108,192,3)[10:88,5:187].copy();gray=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY)
  hist=cv2.calcHist([cv2.cvtColor(a,cv2.COLOR_RGB2HSV)],[0,1],None,[24,16],[0,180,0,256]);cv2.normalize(hist,hist)
  if previous is None:mad=changed=distance=0
  else:
   dif=np.mean(np.abs(a.astype(np.float32)-previous.astype(np.float32)),axis=2);mad=float(np.mean(dif));changed=float(np.mean(dif>20));distance=float(cv2.compareHist(last_hist,hist,cv2.HISTCMP_BHATTACHARYYA))
  rows.append(dict(frame=frame,time=round(frame/30,5),bodyMAD=round(mad,4),bodyChangedFraction=round(changed,5),histogramDistance=round(distance,5),meanLuma=round(float(gray.mean()),3)))
  previous=a;last_hist=hist;frame+=1
 assert proc.wait()==0
 candidates=[]
 for i,r in enumerate(rows):
  if r['bodyMAD']>18 and r['bodyChangedFraction']>.32 and r['histogramDistance']>.23 and (not candidates or i-candidates[-1]['frame']>12):candidates.append(r)
 save('frame-analysis.json',dict(sourceSHA256=digest,decodedFrames=frame,fps=30,bodyCrop='192x108 downscale, x5..186 y10..87; excludes most captions/corner marks',frames=rows,candidateTransitions=candidates,warning='Every decoded frame measured; candidate cuts are heuristic, including wipes/fades. Semantic/art/motion observations require viewed frames; no listening claim.'))
 print('SCANNED',frame,'frames;',len(candidates),'candidate transitions',flush=True)
def details():
 OUT.mkdir(parents=True,exist_ok=True)
 # Every selected window has actual frames at250ms intervals, including endpoints.
 windows=[('opening-mix',10,33),('network',117,143),('host-switch',150,165),('price-example',184,213),('ecosystem',229,255),('competition',331,374),('cost-time',367,386),('remittance',426,442),('covid-change',443,480),('questions-callback',493,541)]
 cap=cv2.VideoCapture(str(SOURCE));dest=OUT/'frames';dest.mkdir(exist_ok=True);records=[]
 for label,start,end in windows:
  items=[]
  for n in range(round(start*30),round(end*30)+1,8):
   cap.set(cv2.CAP_PROP_POS_FRAMES,n);ok,bgr=cap.read();assert ok
   p=dest/f'{label}-{n:05}.jpg';im=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB));im.thumbnail((960,540));im.save(p,quality=91);items.append((n,p))
  for k in range(0,len(items),24):
   sheet=Image.new('RGB',(1920,4*300),'#172b47');draw=ImageDraw.Draw(sheet)
   for j,(n,p) in enumerate(items[k:k+24]):
    im=Image.open(p).resize((320,180));x=j%6*320;y=j//6*300;sheet.paste(im,(x,y));draw.text((x+6,y+187),f'{n/30:.3f}s / frame {n}',fill='white')
   folder=OUT/'sheets';folder.mkdir(exist_ok=True);path=folder/f'{label}-{k//24+1:02}.jpg';sheet.save(path,quality=93)
   records.append(dict(window=label,start=start,end=end,sheet=str(path.relative_to(OUT)),frames=[n for n,_ in items[k:k+24]]))
 cap.release();save('dense-windows.json',dict(stepFrames=8,samplingHz=3.75,windows=windows,sheets=records,note='Exact decoded-frame seeks, dense selected windows; not continuous audiovisual viewing/listening.'))
 print('DENSE',sum(len(r['frames']) for r in records),'samples',len(records),'sheets',flush=True)
def landmarks():
 d=json.loads((OUT/'frame-analysis.json').read_text(encoding='utf-8'));cap=cv2.VideoCapture(str(SOURCE));records=[];out=OUT/'transitions';out.mkdir(exist_ok=True)
 for i,r in enumerate(d['candidateTransitions']):
  sheet=Image.new('RGB',(1600,330),'#172b47');draw=ImageDraw.Draw(sheet)
  for j,off in enumerate([-6,-1,3,12]):
   n=max(0,r['frame']+off);cap.set(cv2.CAP_PROP_POS_FRAMES,n);ok,bgr=cap.read();assert ok
   im=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)).resize((400,225));sheet.paste(im,(j*400,0));draw.text((j*400+5,235),f'{n/30:.3f}s / {off:+}f',fill='white')
  path=out/f'{i+1:03}-{r["frame"]:05}.jpg';sheet.save(path,quality=92);records.append(dict(**r,sheet=str(path.relative_to(OUT))))
 cap.release();save('transition-samples.json',records)
 print('TRANSITION_SHEETS',len(records),flush=True)
if __name__=='__main__':globals()[sys.argv[1]]()

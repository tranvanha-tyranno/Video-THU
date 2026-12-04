from pathlib import Path
import json, hashlib
import cv2
from PIL import Image, ImageDraw
B=Path(__file__).resolve().parent; Q=B/'qa'
def proof(name,frames,n):
 cap=cv2.VideoCapture(str(B/(name+'.mp4')));assert cap.isOpened() and int(cap.get(cv2.CAP_PROP_FRAME_COUNT))==n and cap.get(cv2.CAP_PROP_FPS)==30
 assert tuple(int(cap.get(k)) for k in (cv2.CAP_PROP_FRAME_WIDTH,cv2.CAP_PROP_FRAME_HEIGHT))==(1920,1080)
 sheet=Image.new('RGB',(1008,159*((len(frames)+3)//4)),'#152438');pen=ImageDraw.Draw(sheet)
 for i,f in enumerate(frames):
  cap.set(cv2.CAP_PROP_POS_FRAMES,f);ok,a=cap.read();assert ok
  x=i%4*252;y=i//4*159;sheet.paste(Image.fromarray(cv2.cvtColor(cv2.resize(a,(248,139),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)),(x,y));pen.text((x+4,y+140),str(f),fill='white')
 sheet.save(Q/(name+'-final.jpg'),quality=94);cap.release()
proof('MoDau',[0,9,23,44,116,203,255,318,354,383,402,424,467,494,512,603,809,1071,1148,1301,1409,1480,1518,1779],1945)
proof('GiaoThep',[30,76,90,102,109,117,127,137,149,159,196,220,254,280,306,338,376,415,479,569],656)
for n in ['MoDau','GiaoThep']:
 p=B/(n+'.mp4');print(p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())


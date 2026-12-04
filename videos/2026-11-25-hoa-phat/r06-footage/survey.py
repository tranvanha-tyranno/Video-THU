import cv2,sys
from pathlib import Path
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parent;Q=B/'qa';Q.mkdir(exist_ok=True);p=cv2.VideoCapture(str(B/'originals/dungquat.mp4'));fps=p.get(5);duration=p.get(7)/fps;print(fps,duration)
for pg,s in enumerate(range(0,int(duration),110)):
 times=list(range(s,min(s+110,int(duration)),5))
 sheet=Image.new('RGB',(1000,128*((len(times)+4)//5)));d=ImageDraw.Draw(sheet)
 for i,t in enumerate(times):
  p.set(0+cv2.CAP_PROP_POS_MSEC,t*1000);ok,a=p.read()
  if not ok:continue
  x=i%5*200;y=i//5*128;sheet.paste(Image.fromarray(cv2.cvtColor(cv2.resize(a,(196,110)),cv2.COLOR_BGR2RGB)),(x,y));d.text((x,y+111),str(t),fill='white')
 sheet.save(Q/f'source-{pg}.jpg',quality=91)


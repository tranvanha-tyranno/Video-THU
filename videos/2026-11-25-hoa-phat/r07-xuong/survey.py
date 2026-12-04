import sys,subprocess as sp,cv2
import imageio_ffmpeg
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
B=Path(__file__).resolve().parent;Q=B/'qa';Q.mkdir(exist_ok=True)
for p in (B/'originals').glob('*.mp4'):
 if (Q/(p.stem+'-0.jpg')).exists():continue
 c=cv2.VideoCapture(str(p));fps=c.get(5);dur=c.get(7)/fps;c.release();step=max(3,int(dur/65));print(p.name,dur,step)
 raw=sp.check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-i',str(p),'-vf',f'fps=1/{step},scale=180:101','-pix_fmt','rgb24','-f','rawvideo','-'])
 arr=np.frombuffer(raw,'uint8').reshape(-1,101,180,3)
 for k in range(0,len(arr),35):
  v=arr[k:k+35];img=Image.new('RGB',(920,122*((len(v)+4)//5)));d=ImageDraw.Draw(img)
  for i,a in enumerate(v):
   x=i%5*184;y=i//5*122;img.paste(Image.fromarray(a),(x,y));d.text((x,y+101),str((k+i+.5)*step))
  img.save(Q/(p.stem+'-'+str(k)+'.jpg'))


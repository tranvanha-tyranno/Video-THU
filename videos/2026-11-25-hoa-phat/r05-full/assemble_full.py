from pathlib import Path
import json, subprocess as sp, sys, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from scipy.io import wavfile
import imageio_ffmpeg
B=Path(__file__).resolve().parent; OLD=B.parent/'r03-long'; PROOF=B.parent/'r04-ova'; F=imageio_ffmpeg.get_ffmpeg_exe()
tl=json.loads((B/'timeline.json').read_text('utf8')); out=B/'parts'
def ff(*args):sp.run([F,'-y','-hide_banner','-loglevel','error',*map(str,args)],check=True)
enc=['-c:v','libx264','-preset','veryfast','-crf','18','-vf','scale=out_range=full:out_color_matrix=bt601','-pix_fmt','yuvj420p','-color_range','pc','-colorspace','bt470bg','-threads','4','-video_track_timescale','90000']
def formal(src,name):ff('-i',src,'-map','0:v','-an','-c:v','copy','-video_track_timescale','90000',out/(name+'.mp4'))
labels={'P03':'Thép cuộn · Bản tin 9 tháng 2026','P04':'Nhà máy cán QSP · Dung Quất, 2024','P05':'Dây chuyền cán nóng · Dung Quất, 2024','P06':'Dây chuyền HRC · Tư liệu công bố năm 2021','P07':'Thép cuộn HRC · Tư liệu công bố năm 2021','P08':'Nhà đầu tư thăm nhà máy · Dung Quất, 2024','P09':'Dấu mốc sản lượng HRC · Tháng 12/2021','P10':'Cuộc gặp nhà đầu tư · Tháng 3/2024','P11':'Biểu tượng cuộn HRC đầu tiên · Dung Quất, 2024','P12':'Chuyến thăm của nhà đầu tư · Tháng 3/2024'}
def assets():
 formal(PROOF/'MoDau-picture.mp4','opening');formal(PROOF/'GiaoThep-picture.mp4','sale')
 for s in tl:
  if s['id'] not in labels:continue
  sid=s['id'];assert s['frames']==s['photoFrames'];canvas=Image.new('RGB',(1920,1080),'#112639')
  im=ImageOps.contain(Image.open(B/'public/long'/(sid+'.jpg')).convert('RGB'),(1920,987),Image.Resampling.LANCZOS);canvas.paste(im,((1920-im.width)//2,(987-im.height)//2))
  owl=ImageOps.contain(Image.open(B/'public/samsung-energy/owl/11-point-right.png').convert('RGBA'),(112,112));canvas.paste(owl,(72-owl.width//2,1061-owl.height),owl)
  ImageDraw.Draw(canvas).text((970,1030),labels[sid]+' · Ảnh: Hòa Phát',font=ImageFont.truetype(str(B/'public/fonts/BeVietnamPro-Bold.ttf'),29),fill='#fff3d8',anchor='mm')
  pic=B/'qa'/(sid+'.png');canvas.save(pic);ff('-loop','1','-framerate','30','-i',pic,'-frames:v',s['frames'],*enc,out/(sid+'.mp4'))
 s=next(s for s in tl if s['id']=='read')
 ff('-ss',f"{s['fromFrame']/30:.9f}",'-i',OLD/'picture.mp4','-map','0:v','-an','-frames:v',s['frames'],*enc,out/'read.mp4')
def mix():
 # Reuse original isolated reads and the short-cut sound edits, without stretching a syllable.
 rate,old=wavfile.read(OLD/'mix-source.wav');assert rate==48000 and len(old)==17550*1600
 for name,f,n in [('MoDau',0,1945),('GiaoThep',7426,656)]:
  r,a=wavfile.read(PROOF/(name+'-mix.wav'));assert r==rate and len(a)==n*1600
  old[f*1600:(f+n)*1600]=a
 rng=np.random.default_rng(601);cues=[]
 def sound(s,fr,kind,amp,dur):
  at=(s['fromFrame']+fr)*1600;t=np.arange(int(rate*dur))/rate
  if kind=='steel':v=sum(a*np.sin(2*np.pi*hz*t)*np.exp(-d*t) for a,hz,d in [(1,244,17),(.27,781,12),(.17,1110,22)])
  elif kind=='press':v=(np.sin(t*2*np.pi*83)+.25*np.sin(t*2*np.pi*167)+.19*rng.normal(size=len(t)))*np.sin(np.pi*t/dur)**2
  elif kind=='paper':v=rng.normal(0,.6,len(t))*np.sin(np.pi*t/dur)**2
  else:v=(np.sin(t*2*np.pi*146)+.36*np.sin(t*2*np.pi*343)+.2*rng.normal(size=len(t)))*np.exp(-21*t)
  old[at:at+len(t)]+=amp*v*np.minimum(1,t/.007)*np.minimum(1,(t[-1]-t)/.012)
  cues.append(dict(frame=s['fromFrame']+fr,scene=s['id'],action=kind,gain=amp,duration=dur,trigger=next(q['text'] for q in reversed(s['parts']) if q['fromFrame']<=fr),source='local original synthesis'))
 beats={'base':[(270,'paper'),(424,'tap')],'scope':[(108,'paper'),(207,'paper'),(330,'steel')],'flow':[(43,'press'),(116,'steel'),(440,'steel')],'inventory':[(99,'paper'),(397,'press'),(473,'steel'),(510,'paper')],'cost':[(344,'tap')],'volume':[(169,'steel'),(289,'paper'),(356,'steel')],'order':[(66,'paper'),(184,'tap'),(563,'paper')],'one':[(233,'tap'),(384,'tap')],'path':[(112,'tap'),(220,'tap')],'discount':[(182,'paper'),(299,'tap')],'rate':[(129,'tap'),(395,'tap')],'analyst':[(341,'paper')],'end':[(172,'paper'),(462,'paper')],'bye':[(124,'tap')]}
 for s in tl:
  for f,k in beats.get(s['id'],[]):sound(s,f,k,.032 if k=='press' else .045,.73 if k=='press' else .27)
 (B/'qa/sound-cues.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2),'utf8')
 wavfile.write(B/'mix.wav',rate,old)
 ff('-i',B/'mix.wav','-af','loudnorm=I=-16:TP=-4.9:LRA=8,aresample=48000,volume=1.35dB,alimiter=limit=0.566:level=false:latency=true','-c:a','aac','-b:a','192k',B/'audio.m4a')
def finish():
 listing=[('opening',1945)]+[(s['id'],s['frames']) for s in tl if s['fromFrame']>=1945]
 assert sum(n for _,n in listing)==17550
 import cv2
 for name,n in listing:
  cap=cv2.VideoCapture(str(out/(name+'.mp4')));assert cap.isOpened() and int(cap.get(cv2.CAP_PROP_FRAME_COUNT))==n,(name,n);cap.release()
 remux=B/'normalized';remux.mkdir(exist_ok=True)
 for name,n in listing:ff('-i',out/(name+'.mp4'),'-map','0:v','-an','-c:v','copy','-video_track_timescale','90000',remux/(name+'.mp4'))
 text='ffconcat version 1.0\n'+''.join("file 'normalized/"+name+".mp4'\nduration "+f'{n/30:.9f}'+'\n' for name,n in listing)
 (B/'parts.ffconcat').write_text(text,'utf8')
 # Normalize stream clocks before joining; verify decoded source frames at all cuts.
 ff('-f','concat','-safe','0','-i',B/'parts.ffconcat','-i',B/'audio.m4a','-map','0:v','-map','1:a','-c:v','copy','-video_track_timescale','90000','-c:a','copy','-movflags','+faststart',B/'Hoa-Phat-OVA-09m45.mp4')
if __name__=='__main__':{'assets':assets,'mix':mix,'finish':finish}[sys.argv[1]]()


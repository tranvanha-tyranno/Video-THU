import json,subprocess as sp,sys,math,hashlib
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from PIL import Image,ImageDraw,ImageFont,ImageOps
import imageio_ffmpeg
B=Path(__file__).resolve().parent;O=B.parent/'r05-full';R=B.parent/'r03-long';F=imageio_ffmpeg.get_ffmpeg_exe();P=B/'parts';P.mkdir(exist_ok=True);Q=B/'qa'
tl=json.loads((O/'timeline.json').read_text('utf8'));smap={s['id']:s for s in tl};shots=json.loads((B/'cutlist.json').read_text('utf8'))
def ff(*xs):sp.run([F,'-hide_banner','-loglevel','error','-y',*map(str,xs)],check=True)
def js(n,o):(B/n).write_text(json.dumps(o,ensure_ascii=False,indent=2),'utf8')
def timecode(t):
 m=round(t/48);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
def mix():
 sr,a=wavfile.read(O/'mix.wav');assert a.dtype==np.float32 and sr==48000
 takes=json.loads((B/'takes.json').read_text('utf8'));subs=[];receipt=[]
 for s in tl:
  sid=s['id'];base=s['fromFrame']*1600
  if sid in takes:blocks=[(0,s['frames']*1600,takes[sid])]
  else:
   blocks=[]
   for i,q in enumerate(s['parts']):
    start=q['fromFrame']*1600;end=(s['parts'][i+1]['fromFrame'] if i+1<len(s['parts']) else s['frames'])*1600
    if sid+'.'+str(i) in takes:blocks.append((start,end,takes[sid+'.'+str(i)]))
    else:subs.append((base+start,base+start+q['n']*1600,q['text']))
  for st,et,lines in blocks:
   budget=et-st;clips=[]
   for l in lines:
    rate,w=wavfile.read(B/'takes'/l['file']);assert rate==sr
    clips.append(w.astype('float32')/(32768 if w.dtype==np.int16 else 1))
   remaining=budget-sum(map(len,clips));assert remaining>=0,(sid,remaining)
   gaps=len(lines)+1;lead=min(2700,remaining//gaps);tail=min(15500,(remaining-lead)//max(1,gaps-1));gap=(remaining-lead-tail)//max(1,len(lines)-1)
   if len(lines)==1:lead=min(7200,remaining//3)
   t=np.arange(budget)/sr
   bed=np.zeros(budget,'float32')
   for n in range(0,math.ceil(budget/sr/1.85)):
    j=int(n*sr*1.85);z=t[:min(2*sr,budget-j)];key=[146.83,220,261.63,196][n%4]
    bed[j:j+len(z)]+=.012*np.exp(-2.65*z)*(1-np.exp(-38*z))*np.sin(2*np.pi*key*z)
   bed*=np.minimum(1,t/.08)*np.minimum(1,(t[-1]-t)/.08)
   a[base+st:base+et]=bed;at=base+st+lead
   for q,w in zip(lines,clips):
    a[at:at+len(w)]+=w;subs.append((at,at+len(w),q['text']));receipt.append(dict(scene=sid,start=at,end=at+len(w),text=q['text'],file=q['file']));at+=len(w)+gap
 subs.sort();(B/'Hoa-Phat-canh-quay-that.srt').write_text('\n'.join(f'{i+1}\n{timecode(s)} --> {timecode(e)}\n{t}\n' for i,(s,e,t) in enumerate(subs)),'utf8')
 (B/'loi-dan.txt').write_text('\n'.join(t for _,__,t in subs),'utf8');js('qa/new-voice.json',receipt)
 wavfile.write(B/'mix.wav',sr,a);ff('-i',B/'mix.wav','-af','loudnorm=I=-16:TP=-4.8:LRA=8,aresample=48000,volume=1.5dB,alimiter=limit=0.563:level=false:latency=true','-c:a','aac','-b:a','192k',B/'audio.m4a')
enc=['-c:v','libx264','-preset','veryfast','-crf','18','-threads','4','-pix_fmt','yuvj420p','-colorspace','bt470bg','-color_range','pc','-video_track_timescale','90000']
def cat(files,dest):
 lst=dest.with_suffix('.ffconcat');lst.write_text('ffconcat version 1.0\n'+''.join("file '"+p.resolve().as_posix()+"'\nduration "+f'{n/30:.9f}'+'\n' for p,n in files),'utf8')
 ff('-f','concat','-safe','0','-i',lst,'-map','0:v:0','-c:v','copy','-video_track_timescale','90000',dest)
titles={'P03':('Thép cuộn cán nóng','Tiêu thụ tăng'),'P04':('Khấu hao','Chia cho mỗi tấn'),'P05':('Thêm sản lượng','Bớt chi phí mỗi tấn?'),'P06':('Giá mua đầu vào','Có độ trễ'),'P07':('Mức lãi hôm nay','Có giữ được lâu?'),'P08':('Cùng giá bán','Giá vốn đổi'),'P10':('Lãi tăng','Giá đã tính trước?'),'P11':('Cùng mức lãi','Khác giá sẵn trả')}
def plate(id,vertical):
 img=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(img);bg='#13283b';font=lambda size,head=False:ImageFont.truetype(str(O/'public/fonts'/('Baloo2-ExtraBold.ttf' if head else 'BeVietnamPro-Bold.ttf')),size)
 if vertical:
  d.rectangle((0,0,1919,1079),fill=bg);d.rectangle((255,0,862,1079),fill=(0,0,0,0));d.line((939,469,1070,469),fill='#f5c663',width=6)
  t1,t2=titles[id];d.text((938,401),t1,font=font(65,True),fill='#fce3a0',anchor='ls');d.text((939,595),t2,font=font(70,True),fill='#f9f1df',anchor='ls')
  d.text((941,969),'Xưởng cán QSP · Hòa Phát Dung Quất',font=font(32),fill='#e2e9e8',anchor='ls')
 else:
  d.rectangle((0,945,1919,1079),fill=bg);d.text((965,1009),'Thép Hòa Phát Dung Quất',font=font(33),fill='#fff0d4',anchor='mm')
 owl=ImageOps.contain(Image.open(O/'public/samsung-energy/owl/11-point-right.png').convert('RGBA'),(116,116));img.alpha_composite(owl,(38,952));file=Q/(id+('-v' if vertical else '-w')+'.png');img.save(file);return file
def media():
 for id,ls in shots.items():
  assert sum(c[2] for c in ls)==smap[id]['frames'],id
  files=[]
  for j,(source,t,n) in enumerate(ls):
   vert=source=='qsp';org=B/'originals'/('qsp-full.mp4' if vert else 'dungquat.mp4');file=P/(id+'-'+str(j)+'.mp4');bg=plate(id,vert)
   # Preserve the vertical visit in full. Horizontal selection omits the imported corporate captions in the lower margin.
   vf='scale=608:1080,pad=1920:1080:255:0:color=0x13283b' if vert else 'crop=1920:944:0:0,pad=1920:1080:0:0:color=0x13283b'
   filt='[0:v]fps=30,'+vf+',setsar=1[v];[v][1:v]overlay=0:0,scale=out_range=full:out_color_matrix=bt601[out]'
   ff('-ss',t,'-i',org,'-i',bg,'-filter_complex_threads','2','-filter_complex',filt,'-map','[out]','-an','-frames:v',n,*enc,file);files.append((file,n))
  cat(files,P/(id+'.mp4'));print(id,flush=True)
def finish():
 listing=[]
 for s in tl:
  id=s['id'];n=s['frames'];src=P/(id+'.mp4')
  if id in ('ident','hook','host'):
   ff('-ss',f"{s['fromFrame']/30:.9f}",'-i',O/'parts/opening.mp4','-map','0:v','-an','-frames:v',n,*enc,src)
  if not src.exists():src=O/'normalized'/(id+'.mp4')
  assert src.exists(),id
  if src.parent==P and (id.endswith('-after') or id=='read'):
   norm=P/(id+'-clock.mp4');ff('-i',src,'-map','0:v','-c','copy','-video_track_timescale','90000',norm);src=norm
  listing.append((src,n))
 cat(listing,B/'picture.mp4');ff('-i',B/'picture.mp4','-i',B/'audio.m4a','-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',B/'Hoa-Phat-canh-quay-that.mp4')
if __name__=='__main__':{'mix':mix,'media':media,'finish':finish}[sys.argv[1]]()


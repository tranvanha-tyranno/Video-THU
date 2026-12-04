import sys,subprocess as sp, json,math,hashlib,re
from pathlib import Path
import numpy as np,cv2
import imageio_ffmpeg
from PIL import Image,ImageOps
from scipy.io import wavfile
B=Path(__file__).resolve().parent;A=B.parent/'r06-footage';O=B.parent/'r05-full';Q=B/'qa';P=B/'parts';P.mkdir(exist_ok=True);F=imageio_ffmpeg.get_ffmpeg_exe()
tl=json.loads((O/'timeline.json').read_text('utf8'));slots={s['id']:s for s in tl};shots=json.loads((B/'shots.json').read_text('utf8'))
source={k:B/'originals'/(i+'.mp4') for k,i in [('hrc','9AkVxjDu1zU'),('six','NBAhZmsKqOQ'),('coke','EPMO5qnh4B4'),('repair','FNOFebNStPI')]};source['ad']=A/'originals/dungquat.mp4'
def ff(*args):sp.run([F,'-loglevel','error','-y',*map(str,args)],check=True)
def write(p,data):p.write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf8')
enc=['-c:v','libx264','-preset','veryfast','-crf','18','-threads','4','-pix_fmt','yuvj420p','-colorspace','bt470bg','-color_range','pc','-video_track_timescale','90000']
def cat(ls,dest):
 p=dest.with_suffix('.ffconcat');p.write_text('ffconcat version 1.0\n'+''.join("file '"+str(v.resolve().as_posix())+"'\nduration "+f'{n/30:.9f}'+'\n' for v,n in ls),'utf8');ff('-f','concat','-safe','0','-i',p,'-map','0:v','-c','copy','-video_track_timescale',90000,dest)
def filters(k):
 return {'ad':'crop=1664:936:128:0','repair':'crop=1312:738:280:125','coke':'crop=1728:972:96:100'}.get(k,'null')
def media():
 ow=Image.open(O/'public/samsung-energy/owl/11-point-right.png').convert('RGBA');ow.thumbnail((120,120));ow.save(Q/'owl.png')
 count=0
 for key,clips in shots.items():
  items=[];n=slots[key]['frames'];m=sum(x[2] for x in clips);assert m==(272 if key=='flow' else n),(key,m,n);count+=m
  if len(sys.argv)>2 and key not in sys.argv[2:]:continue
  for i,(k,t,nf) in enumerate(clips):
   p=P/(key+'_'+str(i)+'.mp4');vf='[0:v]fps=30,'+filters(k)+',scale=1920:1080,setsar=1[v];[v][1:v]overlay=27:H-h-22,scale=out_range=full:out_color_matrix=bt601[o]'
   ff('-ss',t,'-i',source[k],'-i',Q/'owl.png','-filter_complex_threads',2,'-filter_complex',vf,'-map','[o]','-an','-frames:v',nf,*enc,p);items.append((p,nf))
  if key=='flow':
   p=P/'flow-animation.mp4';ff('-ss',f'{m/30:.9f}','-i',O/'normalized/flow.mp4','-an','-frames:v',n-m,*enc,p);items.append((p,n-m))
  cat(items,P/(key+'.mp4'));print(key,m,flush=True)
 assert count==3510,count
def clock(s):
 ms=round(s/48);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03},{ms%1000:03}' if False else f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
def mix():
 sr,a=wavfile.read(A/'mix.wav');assert a.dtype=='float32' and sr==48000
 tc=[];data=json.loads((B/'takes.json').read_text('utf8'))
 def stamp(t):
  h,m,s,ms=map(int,re.split('[:,]',t));return ((h*3600+m*60+s)*1000+ms)*48
 old=(A/'Hoa-Phat-canh-quay-that.srt').read_text('utf8').strip().split('\n\n')
 for block in old:
  i,line,*txt=block.splitlines();u,v=map(stamp,line.split(' --> '))
  if not any(slots[k]['fromFrame']*1600-20<=u<(slots[k]['fromFrame']+slots[k]['frames'])*1600-20 for k in data):tc.append((u,v,' '.join(txt)))
 rc=[]
 for k,ls in data.items():
  st=slots[k]['fromFrame']*1600;n=slots[k]['frames']*1600;ws=[wavfile.read(B/'takes'/q['file'])[1].astype('float32')/32768 for q in ls];spare=n-sum(map(len,ws));assert spare>=0,(k,spare);gap=min(13000,spare//(len(ws)+1));lead=min(10500,max(gap,(spare-gap*(len(ws)-1))//3));pos=lead
  t=np.arange(n)/sr;bed=np.zeros(n,'float32')
  for j in range(math.ceil(n/sr/1.85)):
   off=int(j*1.85*sr);z=t[:min(sr*2,n-off)];bed[off:off+len(z)]+=.013*np.sin(z*2*np.pi*[146.83,220,261.63,196][j%4])*np.exp(-2.65*z)*(1-np.exp(-38*z))
  a[st:st+n]=bed*np.minimum(1,(t[-1]-t)/.1)
  for l,w in zip(ls,ws):
   a[st+pos:st+pos+len(w)]+=w;tc.append((st+pos,st+pos+len(w),l['text']));rc.append([k,(st+pos)/sr,(st+pos+len(w))/sr,l['text']]);pos+=len(w)+gap
 tc.sort();(B/'Hoa-Phat-HRC.srt').write_text('\n'.join(f'{j+1}\n{clock(s)} --> {clock(v)}\n{t}\n' for j,(s,v,t) in enumerate(tc)),'utf8');write(Q/'vo.json',rc);wavfile.write(B/'mix.wav',sr,a)
 ff('-i',B/'mix.wav','-af','loudnorm=I=-16:TP=-4.8:LRA=8,aresample=48000,volume=1.5dB,alimiter=limit=0.563:level=false:latency=true','-c:a','aac','-b:a','192k',B/'audio.m4a')
def finish():
 prior=[Path(line[6:-1]) for line in (A/'picture.ffconcat').read_text('utf8').splitlines() if line.startswith("file '")]
 assert len(prior)==len(tl);ls=[]
 for s,p in zip(tl,prior):
  id=s['id'];n=s['frames']
  if id in shots or id in ['P10','P11','P12']:
   p=P/(id+'.mp4')
   if id in ['P10','P11','P12']:
    norm=P/(id+'-normalized.mp4');ff('-i',p,'-map','0:v','-c','copy','-video_track_timescale',90000,norm);p=norm
  c=cv2.VideoCapture(str(p));assert c.isOpened() and int(c.get(7))==n,(id,p,n);c.release();ls.append((p,n))
 cat(ls,B/'picture.mp4');ff('-i',B/'picture.mp4','-i',B/'audio.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',B/'Hoa-Phat-HRC.mp4')
if __name__=='__main__':{'media':media,'mix':mix,'finish':finish}[sys.argv[1]]()


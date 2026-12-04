from pathlib import Path
import json, subprocess as sp, sys, re
import imageio_ffmpeg
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
B=Path(__file__).resolve().parent
O=B.parent/'r03-long'; SR=48000; FRAME=1600; F=imageio_ffmpeg.get_ffmpeg_exe()
tl=json.loads((O/'timeline.json').read_text('utf8'))
def run(*args):return sp.run([F,'-hide_banner','-nostdin','-y',*map(str,args)],capture_output=True,encoding='utf8',errors='replace',check=True)
def tc(fr):
 m=round(fr*1000/30);return f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}'
def build(name,start,count,cues):
 wav=np.zeros(count*FRAME,np.float32);ss=[];manifest=[];rng=np.random.default_rng(5307)
 for s in tl:
  for q in s['parts']:
   t=s['fromFrame']+q['fromFrame']-start
   if 0<=t<count:
    sr,voice=wavfile.read(O/'takes'/q['file']);assert sr==SR
    wav[t*FRAME:t*FRAME+len(voice)]+=voice.astype(np.float32)/32768
    ss.append(f"{len(ss)+1}\n{tc(t)} --> {tc(t+q['n'])}\n{q['text']}\n")
 (B/(name+'.srt')).write_text('\n'.join(ss),'utf8')
 for i,when in enumerate(np.arange(.35,count/30,1.85)):
  j=round(when*SR);t=np.arange(min(2*SR,len(wav)-j))/SR
  hz=[146.83,220,261.63,196,164.81,246.94,293.66,196][i%8]
  wav[j:j+len(t)]+=.014*(1-np.exp(-38*t))*np.exp(-2.65*t)*(np.sin(2*np.pi*hz*t)+.24*np.sin(4*np.pi*hz*t))
 for at,kind,dur,gain in cues:
  ix=int(at)*FRAME;t=np.arange(min(round(SR*dur),len(wav)-ix))/SR
  noise=rng.normal(0,1,len(t));edge=np.minimum(1,t/.008)*np.minimum(1,(t[-1]-t)/.012)
  if kind in ('pencil','paper'):
   z=sosfilt(butter(2,[1250,6200],btype='bandpass',fs=SR,output='sos'),noise)
   z*=np.sin(np.pi*t/dur)**.65*(.57+.43*np.sin(t*(37 if kind=='pencil' else 71))**2)
  elif kind=='hoist':
   z=(np.sin(2*np.pi*91*t)+.31*np.sin(2*np.pi*147*t)+.18*noise)*np.sin(np.pi*t/dur)**.5
  elif kind=='wood':
   z=(np.sin(t*2*np.pi*112)+.46*np.sin(t*2*np.pi*262)+.26*noise)*np.exp(-18*t)
  else:
   notes=(523,784,1046) if kind=='lamp' else (293,708,1409)
   z=sum(a*np.exp(-t*d)*np.sin(2*np.pi*n*t) for n,a,d in zip(notes,(.72,.36,.15),(7,11,19)))
  wav[ix:ix+len(t)]+=gain*edge*z
  spoken=next((q['text'] for s in reversed(tl) for q in reversed(s['parts']) if s['fromFrame']+q['fromFrame']<=at+start),'')
  manifest.append(dict(frame=int(at),kind=kind,duration=dur,gain=gain,trigger=spoken,source='original synthesized local'))
 wav[-3200:]*=np.linspace(1,0,3200)
 wavfile.write(B/(name+'-mix.wav'),SR,wav)
 (B/'qa'/(name+'-cues.json')).write_text(json.dumps(manifest,ensure_ascii=False,indent=2),'utf8')
def finish(name,n):
 path=B/(name+'.mp4');data=run('-i',B/(name+'-picture.mp4'),'-i',B/(name+'-mix.wav'),'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-4.9:LRA=8,aresample=48000,volume=1.6dB,alimiter=limit=0.572:level=false:latency=true','-ar',48000,'-c:a','aac','-b:a','192k','-movflags','+faststart',path)
 log=run('-i',path,'-map','0:v','-map','0:a','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-').stderr
 record=json.loads(re.search(r'\{\s*"input_i".*?\}',log,re.S)[0]);assert '1920x1080' in log and '30 fps' in log and re.search(r'frame=\s*'+str(n)+r'\b',log) and float(record['input_tp'])<=-4
 (B/'qa'/(name+'-decode.txt')).write_text(log,'utf8');print(name,n,record['input_i'],record['input_tp'])
if sys.argv[-1]=='audio':
 build('MoDau',0,1945,[(9,'lamp',.48,.052),(255,'wood',.2,.07),(306,'paper',.45,.068),(380,'pencil',1.39,.047),(468,'pencil',1.36,.048),(1120,'paper',.42,.047),(1412,'hoist',1.28,.026),(1442,'metal',.29,.037),(1464,'hoist',1.51,.034),(1514,'wood',.26,.084)])
 build('GiaoThep',7426,656,[(77,'metal',.37,.062),(80,'hoist',2.55,.038),(158,'wood',.34,.085),(211,'wood',.25,.042),(247,'wood',.2,.045),(272,'wood',.21,.047),(293,'wood',.29,.05),(311,'wood',.24,.05),(375,'paper',.52,.08),(426,'paper',.5,.074),(537,'paper',.61,.071)])
else:
 finish('MoDau',1945);finish('GiaoThep',656)


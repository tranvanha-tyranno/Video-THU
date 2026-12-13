from pathlib import Path
import json,sys
from scipy.io import wavfile as wav
import numpy as np
B=Path(__file__).resolve().parents[1]; rate=48000
items=json.loads((B/'src/takes.json').read_text('utf8')); frames=[0,78,168,230,316,410,533,599,687,807,878,996,1140,1270,1380,1434,1524,1625,1800]
assert len(frames)==len(items)+1
v=np.zeros(1800*1600,np.float32)
for it,start,end in zip(items,frames,frames[1:]):
 sr,y=wav.read(B/'audio'/it['file']);assert sr==48000;y=y.astype(float)/32768
 rr=np.flatnonzero(abs(y)>.004);n=int(start*1600);endpad=int(end*1600)-n
 assert endpad>rr[-1]+1280,(it['id'],rr[-1]/sr,endpad/sr)
 y=y[:min(endpad,len(y))];y[-480:]*=np.linspace(1,0,480);y[:128]*=np.linspace(0,1,128)
 v[n:n+len(y)]=y*(.108/y[:rr[-1]].std())
 it.update(start=start,end=end,vstart=round((n+rr[0])/sr,3),vend=round((n+rr[-1])/sr,3));print(it['id'],start,end, it['vstart'],it['vend'])
(B/'timeline.json').write_text(json.dumps(items,ensure_ascii=False,indent=2),'utf8');wav.write(B/'audio/vo.wav',sr,np.int16(np.clip(v,-.998,.998)*32767))

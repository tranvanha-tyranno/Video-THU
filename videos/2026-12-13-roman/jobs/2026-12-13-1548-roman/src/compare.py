from pathlib import Path
import json,numpy as np,subprocess,sys,difflib,re
from scipy.io import wavfile as w
B=Path(__file__).resolve().parents[1]; items=json.loads((B/'timeline.json').read_text('utf8'))
def clean(s):return re.sub(r'[^\w]+','',s.lower()).replace('nasa','nasa')
for tag in ('97','23',''):
 name='alt'+tag if tag else 'vo'
 takes=json.loads((B/('src/takes'+tag+'.json')).read_text('utf8'));v=np.zeros(64*48000,np.int16)
 for t,i in zip(takes,items):
  sr,a=w.read(B/'audio'/t['file']);s=i['start']*1600;v[s:s+len(a)]=a
 if tag and not (B/f'logs/asr-{name}.json').exists():
  w.write(B/f'audio/{name}.wav',48000,v);subprocess.run([sys.executable,'src/asr.py',f'audio/{name}.wav'],check=True)
 words=json.loads((B/f'logs/asr-{name}.json').read_text('utf8'))
 for t,i in zip(takes,items):
  sr,a=w.read(B/'audio'/t['file']);dur=np.flatnonzero(abs(a.astype(float))>131)[-1]/48000;spoken=' '.join(z['t'] for z in words if i['start']/30<=.5*(z['b']+z['e'])<i['end']/30);print(i['id'],tag or 42,'ok' if dur<(i['end']-i['start'])/30-.027 else 'LONG',round(dur,2),round(difflib.SequenceMatcher(None,clean(spoken),clean(i['text'])).ratio(),3),spoken,flush=True)


from pathlib import Path
import json,sys,subprocess,difflib,re
from scipy.io import wavfile
import numpy as np
B=Path(__file__).resolve().parents[1];S=48000
for k in sys.argv[1:]:
 x=json.loads((B/f'src/takes{k}.json').read_text('utf8'));v=[];clock=0
 for t in x:
  sr,a=wavfile.read(B/'audio'/t['file']);assert sr==S
  nz=np.where(abs(a.astype(float))>131)[0];t.update(start=round(clock/sr,5),first=int(nz[0]),last=int(nz[-1]),speech=round(nz[-1]/sr,3));v.extend([a,np.zeros(7500,dtype=np.int16)]);clock+=len(a)+7500
 p=B/f'audio/take{k}.wav';wavfile.write(p,S,np.concatenate(v))
 if not (B/f'logs/asr-take{k}.json').exists():subprocess.run([sys.executable,B/'src/asr.py',p],check=True)
 words=json.loads((B/f'logs/asr-take{k}.json').read_text('utf8'))
 for t in x:
  phrase=[w for w in words if t['start']-.07<=(w['b']+w['e'])/2<t['start']+t['duration']+.08];t['heard']=' '.join(w['t'] for w in phrase);norm=lambda s:re.sub(r'[^\w]','',s.lower()).replace('python','paithờn');t['score']=round(difflib.SequenceMatcher(None,norm(t['heard']),norm(t['say'])).ratio(),3)
  t['words']=[(w['t'],round(w['b']-t['start'],2))for w in phrase]
 (B/f'logs/v{k}.json').write_text(json.dumps(x,indent=1,ensure_ascii=False),'utf8');print('done',k,flush=True)


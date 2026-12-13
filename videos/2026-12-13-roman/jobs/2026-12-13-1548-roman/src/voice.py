from pathlib import Path
import json,sys,hashlib,os
import numpy as np
import soundfile as sf
B=Path(__file__).resolve().parents[1];R=B.parents[3]
os.environ['HF_HOME']=str(R/'.cache/vieneu-models');os.environ['HF_HUB_OFFLINE']='1'
from vieneu import Vieneu
preset_raw=(R/'audio/voice-clones/ova6/voice-preset.json').read_bytes();v=json.loads(preset_raw)['preset'];sp={'speaker_emb':np.array(v['speaker_emb'],np.float32),'codes':np.array(v['codes'],np.int64)}
model=None
out=[]
for l in (B/'src/script.txt').read_text('utf-8-sig').splitlines():
 if not l: continue
 k,s=l.split('|'); t=s.replace('“','').replace('”','').replace('NASA','Na sa').replace('Roman','Rô mân').replace('Beta Carinae','Bê ta Ca ri nê')
 seed=97 if k in ('relief','mask','leak','mirror') else 23 if k in ('proof','measure','caveat','end') else 42
 name=k+'-'+hashlib.sha256(preset_raw+t.encode()+str(seed).encode()).hexdigest()[:10]+'.wav'; dest=B/'audio'/name
 if not dest.exists():
  if model is None: model=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
  a=model.infer(t,voice=sp,seed=seed,max_chars=210);assert np.isfinite(a).all() and abs(a).max()>.01
  model.save(a,str(dest))
 r=sf.info(dest);assert r.samplerate==48000
 print(k,round(r.duration,3),round(len(t.split())/r.duration,2),flush=True)
 out.append(dict(id=k,say=t,text=s,file=name,duration=r.duration,seed=seed))
(B/'src/takes.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),'utf8')
for key in ['say','text']:(B/'src'/('loi-phien-am.txt' if key=='say' else 'loi-goc.txt')).write_text('\n'.join(x[key] for x in out),'utf8')
print('RAW seconds',sum(o['duration'] for o in out))

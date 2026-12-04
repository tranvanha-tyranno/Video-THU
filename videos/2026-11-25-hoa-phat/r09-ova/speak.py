from pathlib import Path
import json,hashlib,math,os
import numpy as np,soundfile as sf
B=Path(__file__).resolve().parent;R=B.parents[2];os.environ['HF_HOME']=str(R/'.cache/vieneu-models');os.environ['HF_HUB_OFFLINE']='1'
from vieneu import Vieneu
preset=json.loads((R/'audio/voice-clones/ova6/voice-preset.json').read_text('utf8'))['preset'];v={'speaker_emb':np.array(preset['speaker_emb'],np.float32),'codes':np.array(preset['codes'],np.int64)}
model=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
D=B/'takes';D.mkdir(exist_ok=True);out={}
for key,ls in json.loads((B/'rewrite.json').read_text('utf8')).items():
 out[key]=[]
 for txt in ls:
  fname=hashlib.sha256(txt.encode()).hexdigest()[:16]+'.wav';p=D/fname
  if not p.exists():
   a=model.infer(txt,voice=v,seed=42,max_chars=210);assert np.isfinite(a).all();model.save(a,str(p))
  info=sf.info(p);assert info.samplerate==48000;out[key].append(dict(text=txt,file=fname,samples=info.frames))
 print(key,round(sum(q['samples'] for q in out[key])/48000,1),flush=True)
(B/'takes.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),'utf8')


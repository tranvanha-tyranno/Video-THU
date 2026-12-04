from pathlib import Path
import re,json,hashlib,shutil,math
import numpy as np
import soundfile as sf
B=Path(__file__).resolve().parent;ROOT=B.parents[2];C=ROOT/'workflows/reference-video/cinematic';D=B/'takes';D.mkdir(exist_ok=True)
R2=B.parent/'r02'
old={q['text']:((R2/'public/motion' if s['id']=='ident' else C/'public/hpg-r01')/q['name']) for s in json.loads((R2/'timeline.json').read_text(encoding='utf8')) for q in s['parts']}
def phon(s):
 for a,b in [('23.746','hai mươi ba nghìn bảy trăm bốn mươi sáu'),('11.627','mười một nghìn sáu trăm hai mươi bảy'),('2026','hai nghìn không trăm hai mươi sáu'),('2024','hai nghìn không trăm hai mươi bốn'),('2021','hai nghìn không trăm hai mươi mốt'),('2020','hai nghìn không trăm hai mươi'),('HPG','hát pê giê'),('HRC','hát rờ xê'),('QSP','quy ét pê'),('5,8%','năm phẩy tám phần trăm'),('6%','sáu phần trăm'),('micro','mi crô')]:s=s.replace(a,b)
 return s
def main():
 from vieneu import Vieneu
 v=json.loads((ROOT/'audio/voice-clones/ova6/voice-preset.json').read_text(encoding='utf8'))['preset']
 speaker={'speaker_emb':np.asarray(v['speaker_emb'],np.float32),'codes':np.asarray(v['codes'],np.int64)}
 model=None;out=[]
 for raw in re.split(r'^## ',(B/'loi-dung.md').read_text(encoding='utf8'),flags=re.M)[1:]:
  head,body=raw.strip().split('\n',1);key,kind,title=head.split(' | ');parts=[]
  for sent in re.split(r'(?<=[?!.])\s+',body.strip()):
   text=phon(sent);name=hashlib.sha256(text.encode()).hexdigest()[:14]+'.wav';dest=D/name
   if not dest.exists():
    if sent in old:shutil.copyfile(old[sent],dest)
    else:
     if model is None:model=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
     a=model.infer(text,voice=speaker,max_chars=210,seed=42);assert np.isfinite(a).all() and np.max(np.abs(a))>.01
     model.save(a,str(dest))
   info=sf.info(dest);assert info.samplerate==48000
   parts.append(dict(text=sent,read=text,file=name,n=math.ceil(info.frames/1600)))
  out.append(dict(id=key,kind=kind,title=title,parts=parts));print(key,sum(z['n'] for z in parts)/30,flush=True)
 (B/'voice.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
 print('total speech',sum(q['n'] for s in out for q in s['parts'])/30)
if __name__=='__main__':main()

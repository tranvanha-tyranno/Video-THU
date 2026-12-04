"""OVA6 local native takes; exact sentence boundaries drive subtitle timing."""
from pathlib import Path
import hashlib, json, math, os, re, sys, textwrap
import numpy as np
import soundfile as sf

B = Path(__file__).resolve().parents[1]
ROOT = B.parents[1]
A = B/'audio'
T = A/'takes'
T.mkdir(parents=True, exist_ok=True)
os.environ['HF_HOME'] = str(ROOT/'.cache/vieneu-models')
os.environ['HF_HUB_OFFLINE'] = '1'
from vieneu import Vieneu

preset = (ROOT/'audio/voice-clones/ova6/voice-preset.json').read_bytes()
v = json.loads(preset)['preset']
sp = {'speaker_emb':np.asarray(v['speaker_emb'],np.float32),'codes':np.asarray(v['codes'],np.int64)}
replace = {'GoPro':'Gâu Prô','HERO4 Session':'Hi rô bốn Se sần','FinanceCharts':'Phai năn Chát','Karma':'Ca ma','Action Acquisition':'Ác sần Ác quy di sần','Starman Optical':'Sta mân Óp ti cồ','2.500':'hai nghìn năm trăm','1,62':'một phẩy sáu hai','1,14':'một phẩy mười bốn','0,1':'không phẩy một','651,5':'sáu trăm năm mươi mốt phẩy năm','106,3':'một trăm lẻ sáu phẩy ba','545,3':'năm trăm bốn mươi lăm phẩy ba','801,5':'tám trăm lẻ một phẩy năm','1,8':'một phẩy tám','10-K':'mười ca','10-Q':'mười kiu','SEC':'Ủy ban Chứng khoán Mỹ'}
def spoken(s):
    for x,y in replace.items(): s=s.replace(x,y)
    return s
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False),'utf-8')
def read():
    out=[]
    for path in sorted((B/'src').glob('part*.txt')):
        for line in path.read_text('utf-8-sig').splitlines():
            if not line.strip(): continue
            if line.startswith('@'):
                k,ttl=line[1:].split('|');out.append(dict(id=f's{len(out)+1:02}',kind=k,title=ttl,lines=[]))
            else:
                parts=re.split(r'(?<=[.?!])\s+(?=[A-ZÀ-ỸĐ])',line)
                for c in parts:
                    t=spoken(c)
                    h=hashlib.sha256(preset+t.encode()).hexdigest()[:20]
                    out[-1]['lines'].append(dict(text=c,spoken=t,file=h+'.wav'))
    return out
def synth(idx,num):
    m=None
    for i,s in enumerate(read()):
        if i%num!=idx:continue
        for beat in s['lines']:
            p=T/beat['file']
            if p.exists(): continue
            if m is None:m=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=2)
            a=m.infer(beat['spoken'],voice=sp,seed=42,max_chars=210)
            assert np.isfinite(a).all() and abs(a).max()>.005
            m.save(a,str(p))
        print(s['id'],sum(sf.info(T/b['file']).duration for b in s['lines']),flush=True)

def stamp(sec):
    ms=round(sec*1000);m,ms=divmod(ms,60000);h,m=divmod(m,60);s,ms=divmod(ms,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'
def balance(text,lim):
    words=text.split();chunks=[]
    while words:
        remaining=' '.join(words);count=math.ceil(len(remaining)/lim)
        if count<=1:return chunks+[remaining]
        ideal=len(remaining)/count
        candidates=[i for i in range(1,len(words)) if len(' '.join(words[:i]))<=lim+2]
        i=min(candidates,key=lambda i:abs(len(' '.join(words[:i]))-ideal)-(2 if words[i-1][-1] in ',;:?!.' else 0))
        chunks.append(' '.join(words[:i]));words=words[i:]
    return chunks
def align():
    sr=48000; n=0; audio=[];cue=[];segments=[];scenes=read()
    for s in scenes:
        s['start']=n/sr
        for beat in s['lines']:
            a,r=sf.read(T/beat['file'],dtype='float32');assert r==sr
            # Remove only the leading/trailing model padding, protecting low-level consonants.
            active=np.where(abs(a)>.008)[0];lo=max(0,active[0]-int(.07*sr));hi=min(len(a),active[-1]+int(.13*sr));a=a[lo:hi]
            b=n/sr
            n+=len(a);e=n/sr
            beat.update(start=b,end=e)
            chunks=balance(beat['text'],76)
            weights=[len(spoken(x)) for x in chunks];total=sum(weights);last=b
            for j,(x,w) in enumerate(zip(chunks,weights)):
                end=last+(e-b)*w/total if j<len(chunks)-1 else e
                lines=balance(x,39)
                cue.append(f'{len(cue)+1}\n{stamp(last)} --> {stamp(end)}\n'+'\n'.join(lines));last=end
            audio.extend([a,np.zeros(3840,np.float32)]);n+=3840
        gap=(-n)%8000;audio.append(np.zeros(gap,'float32'));n+=gap
        s['end']=n/sr
        segments.append({k:v for k,v in s.items() if k!='lines'}|{'text':' '.join(x['text'] for x in s['lines'])})
    sf.write(A/'narration.wav',np.concatenate(audio),sr)
    save(B/'src/beats.json',scenes);save(B/'timeline.json',segments)
    (B/'GoPro.vi.srt').write_text('\n\n'.join(cue)+'\n','utf-8-sig')
    print(len(segments),'scenes',len(cue),'cues',n/sr,'seconds')
if __name__=='__main__':
    if sys.argv[1]=='align':align()
    else:synth(int(sys.argv[1]),int(sys.argv[2]))

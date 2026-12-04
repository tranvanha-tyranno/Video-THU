"""Build r02 only: preserve all r01 takes, introduce one new voice ident."""
import json, math, shutil, subprocess, sys
from pathlib import Path
from hpg_voice import B as OLD, C, ROOT, stamp
B=OLD.parent/'r02'; PUB=B/'public'; P=PUB/'motion'
def save(name,data): (B/name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
def voice():
    import numpy as np
    from vieneu import Vieneu
    P.mkdir(parents=True,exist_ok=True)
    if (P/'ident.wav').exists(): return
    v=json.loads((ROOT/'audio/voice-clones/ova6/voice-preset.json').read_text(encoding='utf8'))['preset']
    model=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
    audio=model.infer('Sự thật ẩn giấu.',voice={'speaker_emb':np.array(v['speaker_emb'],np.float32),'codes':np.array(v['codes'],np.int64)},seed=42,max_chars=160)
    model.save(audio,str(P/'ident.wav'))
def assets():
    import numpy as np
    from scipy.io import wavfile
    from PIL import Image,ImageDraw,ImageFilter
    import imageio_ffmpeg
    shutil.copytree(OLD/'public',PUB,dirs_exist_ok=True)
    originals=B/'originals';originals.mkdir(exist_ok=True)
    for pat in ['07 Cảnh mẫu video 2 - giây 3.jpg','02 Bảng nhân vật thế giới thu nhỏ.png']:
        shutil.copy2(Path.home()/'Downloads'/pat,originals/pat)
    im=Image.open(next(originals.glob('07*'))).convert('RGB');assert im.size==(1920,1080)
    # Restore the plain footer locally. The title, drawing, original aspect and skyline remain intact.
    for l,t,r,b in [(730,850,1190,905),(1695,796,1860,930)]:
        im.paste(im.crop((l-7,t,l,b)).resize((r-l,b-t)),(l,t))
    im.save(P/'intro.jpg',quality=98)
    # Use original sign pixels for a light sweep. Animated eyes render over the existing whites.
    for p in (C/'src/assets/mascot-owl/sprites').glob('[0-9][0-9]-*.png'):
        shutil.copy2(p,PUB/'samsung-energy/owl'/p.name)
    sr,a=wavfile.read(P/'ident.wav');assert sr==48000
    ident=max(54,math.ceil(len(a)/1600)+7)
    clock=json.loads((OLD/'timeline.json').read_text(encoding='utf8'))
    for s in clock:s['fromFrame']+=ident
    clock.insert(0,dict(id='ident',fromFrame=0,frames=ident,pose='01-normal',parts=[dict(name='ident.wav',fromFrame=0,frames=math.ceil(len(a)/1600),text='Sự thật ẩn giấu.')]))
    save('timeline.json',clock)
    (C/'src/hpg-motion/clock.json').write_text(json.dumps(clock,ensure_ascii=False,indent=2),encoding='utf8')
    n=(clock[-1]['fromFrame']+clock[-1]['frames'])*1600
    mix=np.zeros(n,np.float32);subs=[];rng=np.random.default_rng(11)
    for s in clock:
        for q in s['parts']:
            file=(P if s['id']=='ident' else C/'public/hpg-r01')/q['name'];rate,pcm=wavfile.read(file);assert rate==sr
            f=s['fromFrame']+q['fromFrame'];mix[f*1600:f*1600+len(pcm)]+=pcm.astype(np.float32)/32768
            subs.append(f"{len(subs)+1}\n{stamp(f)} --> {stamp(f+q['frames'])}\n{q['text']}\n")
    cues=[]
    def cue(s,f,kind,d,v):
        start=(f+s['fromFrame'])*1600;t=np.arange(min(round(d*sr),n-start))/sr
        if not len(t):return
        env=np.minimum(1,t/.009)*np.minimum(1,(t[-1]-t)/.03)
        noise=rng.normal(0,1,len(t))
        if kind=='rail':sig=(np.sin(2*np.pi*87*t)+.24*np.sin(2*np.pi*171*t))*(.7+.3*np.sin(np.pi*t/d))*env
        elif kind=='paper':sig=noise*.53*np.sin(np.pi*t/d)**2
        elif kind=='lamp':sig=(np.sin(2*np.pi*659*t)+.4*np.sin(2*np.pi*988*t))*np.exp(-5*t)*env
        else:sig=(np.sin(2*np.pi*144*t)+.46*np.sin(2*np.pi*369*t)+noise*.15)*np.exp(-19*t)*env
        mix[start:start+len(t)]+=sig*v
        cuepart=next(q for q in reversed(s['parts']) if q['fromFrame']<=f)
        cues.append(dict(scene=s['id'],frame=s['fromFrame']+f,action=kind,gain=v,seconds=d,trigger=cuepart['text'],source='original synthesis'))
    notes=[146.83,220,261.63,196,164.81,246.94,293.66,196]
    for i,sec in enumerate(np.arange(0.58,n/sr,1.77)):
        at=round(sec*sr);t=np.arange(min(sr*2,n-at))/sr
        mix[at:at+len(t)]+=.017*(1-np.exp(-t*31))*np.exp(-2.9*t)*np.sin(2*np.pi*notes[i%8]*t)
    for s in clock:
        for e in {'ident':[(8,'lamp',.68,.05)],'host':[(58,'paper',.43,.045)],'profit':[(91,'paper',.33,.049)],'three':[(48,'paper',.3,.04)],'sale':[(31,'contact',.24,.08),(55,'rail',2.1,.035),(143,'contact',.38,.11)],'cost':[(31,'contact',.22,.07),(55,'rail',2.1,.035),(143,'contact',.34,.10)],'rate':[(119,'paper',.3,.046)],'bye':[(118,'lamp',.7,.043)]}.get(s['id'],[]):cue(s,*e)
    mix[-sr//3:]*=np.linspace(1,0,sr//3)
    wavfile.write(B/'pre-mix.wav',sr,mix)
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-loglevel','error','-i',str(B/'pre-mix.wav'),'-af','loudnorm=I=-16:TP=-4.6:LRA=8','-ar','48000',str(P/'mix.wav')],check=True)
    save('foley.json',cues)
    (B/'HPG.vi.srt').write_text('\n'.join(subs),encoding='utf8')
    print('ident, total frames:',ident,n//1600)
if __name__=='__main__': {'voice':voice,'assets':assets}[sys.argv[1]]()

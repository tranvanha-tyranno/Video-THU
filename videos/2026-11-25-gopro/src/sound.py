from film import *
import numpy as np, re
from scipy.io import wavfile
RATE=48000
ASSETS=R/'videos/2026-11-25-iphone-loi-bao-nhieu/audio-assets'
def mix():
    scenes=read('plan.json');rate,raw=wavfile.read(B/'audio/narration.wav');assert rate==RATE
    signal=raw.astype(np.float32)/(32768 if raw.dtype==np.int16 else 1); cues=[]
    def put(sec,v):
        o=int(sec*RATE);n=min(len(v),len(signal)-o)
        if n>0:signal[o:o+n]+=v[:n]
    def pluck(start,f,dur,amp):
        t=np.arange(int(dur*RATE))/RATE
        env=np.exp(-3.0*t)*np.minimum(1,t/.026)*np.minimum(1,(dur-t)/.16)
        put(start,amp*env*(np.sin(t*2*np.pi*f)+.24*np.sin(t*4*np.pi*f)))
    for t,f in [(0,220),(.47,329.63),(1.06,293.66)]:
        pluck(t,f,1.95,.062);cues.append(dict(at=t,source='original signature',hz=f))
    samples={}
    for p in ASSETS.glob('*.ogg'):
        v=np.frombuffer(sp.check_output([F,'-loglevel','error','-i',str(p),'-ac','1','-ar',str(RATE),'-f','f32le','-']),dtype='<f4')
        active=np.flatnonzero(abs(v)>.015*max(abs(v)));v=v[max(0,active[0]-160):active[-1]+1];samples[p.stem]=v/max(abs(v))
    for i,s in enumerate(scenes):
        if not i:continue
        dur=s['n']/30; typ=s['kind']
        for j in range(0,int(dur-1),3):
            if typ=='deal' and j>dur-6:continue
            f=[146.83,174.61,196.,164.81][(i+j//6)%4];pluck(s['start']+j+.13,f,2.65,.016)
            if j%2:pluck(s['start']+j+.72,f*1.5,1.47,.011)
        if s['kind']=='end':
            for j,f in enumerate([220,329.63,293.66,220]):pluck(s['end']-3.1+j*.55,f,1.45,.026)
        def cue(t,name,amp,action):
            put(s['start']+t,samples[name]*amp)
            cues.append(dict(scene=s['id'],at=round(s['start']+t,3),source='audio-assets/'+name+'.ogg',peak=amp,action=action,line=s['text']))
        for o in s['shots']:
            cue((o['at']+min(15,o['n']//6))/30,'click' if o['effect'] in ['turn','hands','share'] else 'slide',.043,o['effect'])
        for o in s['pages']:cue(o['at']/30,'paper',.046,'report visible')
        name={'market':'key','retail':'close','drone':'click','phone':'tap','service':'slide','cash':'paper','deal':'paper','end':'click'}.get(typ)
        if name:cue(max(.4,dur*(.48 if typ in ['retail','cash'] else .31)),name,.055,'object changes state')
    path=B/'audio/mix-before-master.wav';wavfile.write(path,RATE,signal);save('qa/sound-cues.json',cues)
    target='loudnorm=I=-16:TP=-4.7:LRA=8'
    log=sp.run([F,'-hide_banner','-i',str(path),'-af',target+':print_format=json','-f','null','-'],capture_output=True,text=True,encoding='utf8',errors='replace',check=True).stderr
    v=json.loads(re.findall(r'\{[^}]+\}',log)[-1])
    filt=target+':linear=true:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}'.format(**v)
    ff('-i',path,'-af',filt+',aresample=48000,volume=1.1dB,alimiter=limit=0.574:level=false:latency=true','-c:a','aac','-b:a','192k',B/'audio/mixed.m4a')
if __name__=='__main__':mix()

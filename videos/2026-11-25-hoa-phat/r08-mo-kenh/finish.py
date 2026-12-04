from pathlib import Path
import json, re, subprocess as sp, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
import imageio_ffmpeg
B=Path(__file__).resolve().parent; A=B.parent/'r07-xuong'; P=B/'parts'; Q=B/'qa'
F=imageio_ffmpeg.get_ffmpeg_exe(); master=B/'Hoa-Phat-mo-kenh.mp4'
def ff(*args): sp.run([F,'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
def dump(path,value): path.write_text(json.dumps(value,indent=2,ensure_ascii=False),'utf8')
def mix():
    sr,a=wavfile.read(A/'mix.wav'); assert sr==48000 and a.dtype==np.float32 and a.shape==(17550*1600,)
    a[:634*1600]=0
    a[1014*1600:1081*1600]=0
    rng=np.random.default_rng(1125); cues=[]
    def put(f,arr,label):
        p=f*1600; a[p:p+len(arr)]+=arr
        cues.append(dict(frame=f,durationSeconds=round(len(arr)/sr,3),sound=label,peak=round(float(np.max(np.abs(arr))),4),source='original synthesis'))
    def pluck(f,hz,amp):
        t=np.arange(int(1.65*sr))/sr
        w=(np.sin(2*np.pi*hz*t)+.32*np.sin(4*np.pi*hz*t+.2)+.08*np.sin(6*np.pi*hz*t))*np.exp(-2.5*t)*(1-np.exp(-64*t))*np.minimum(1,(t[-1]-t)/.1)
        put(f,amp*w,'felt strings')
    def noise(f,sec,lo,hi,amp,label):
        t=np.arange(round(sec*sr))/sr
        v=sosfilt(butter(2,[lo,hi],fs=sr,btype='bandpass',output='sos'),rng.normal(size=len(t)))
        put(f,v*amp*np.sin(np.pi*t/sec)**2,label)
    for f,h,g in [(0,220,.034),(14,329.63,.027),(32,293.66,.029),(82,146.83,.017),(110,220,.014),(166,196,.014),(214,146.83,.012),(296,196,.01),(364,164.81,.013),(443,146.83,.012),(506,220,.012),(578,146.83,.012)]: pluck(f,h,g)
    for q in [(89,.49,600,4300,.023,'receipt slides'),(199,.52,450,5800,.029,'page turns'),(266,.57,1200,5600,.019,'pencil marks nine months'),(372,.75,1050,5300,.018,'pencil marks three months'),(528,1.35,110,900,.038,'coil rolls'),(1017,.35,580,4100,.014,'paper comes to rest')]: noise(*q)
    takes=json.loads((B/'takes.json').read_text('utf8'))
    tt=[]; receipts=[]
    for data,starts in [(takes['open'],[4,83,215,351,460]),(takes['return'],[1017])]:
        for line,f in zip(data,starts,strict=True):
            sr,w=wavfile.read(B/'takes'/line['file']); assert sr==48000 and w.dtype==np.int16 and len(w)==line['samples']
            s=f*1600; end=s+len(w); a[s:end]+=w.astype('float32')/32768
            assert end<=(634 if f<634 else 1081)*1600
            t=line['text'].replace('hai nghìn không trăm hai mươi sáu','2026')
            tt.append((s,end,t)); receipts.append([s/48000,end/48000,t])
    dump(Q/'new-audio-cues.json',{'voice':receipts,'effects':cues})
    def stamp(t):
        h,m,s,ms=map(int,re.split('[:,]',t)); return ((h*60+m)*60*1000+s*1000+ms)*48
    def clock(p):
        m=round(p/48); return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
    for block in (A/'Hoa-Phat-HRC.srt').read_text('utf8').strip().split('\n\n'):
        _,line,*txt=block.splitlines(); s,v=map(stamp,line.split(' --> '))
        if s<634*1600 or 1014*1600<=s<1081*1600-24: continue
        tt.append((s,v,'\n'.join(txt)))
    tt.sort(); assert all(x[1]<=y[0] for x,y in zip(tt,tt[1:]))
    (B/'Hoa-Phat-mo-kenh.srt').write_text('\n'.join(f'{i}\n{clock(s)} --> {clock(v)}\n{t}\n' for i,(s,v,t) in enumerate(tt,1)),'utf8')
    wavfile.write(B/'mix.wav',sr,a)
    ff('-i',B/'mix.wav','-af','loudnorm=I=-16:TP=-4.8:LRA=8,aresample=48000,volume=1.5dB,alimiter=limit=0.50:level=false:latency=true','-c:a','aac','-b:a','192k',B/'audio.m4a')
def finish():
    lines=(A/'picture.ffconcat').read_text('utf8').splitlines()[1:]
    old=[(Path(x[6:-1]),round(float(y.split()[1])*30)) for x,y in zip(lines[::2],lines[1::2])]
    assert [n for p,n in old[:5]]==[54,580,380,595,336]
    new=[]
    for k in ['MoKenh','DoiChieu']:
        p=P/(k+'-norm.mp4')
        ff('-i',P/(k+'.mp4'),'-map','0:v:0','-an','-c','copy','-video_track_timescale',90000,p);new.append(p)
    tail=P/'host-tail.mp4'
    ff('-i',old[3][0],'-an','-vf','trim=start_frame=265:end_frame=595,setpts=PTS-STARTPTS','-c:v','libx264','-preset','veryfast','-crf',18,'-pix_fmt','yuvj420p','-colorspace','bt470bg','-color_range','pc','-threads',4,'-video_track_timescale',90000,tail)
    ls=[(new[0],634),old[2],(new[1],265),(tail,330),*old[4:]]
    assert sum(n for _,n in ls)==17550
    manifest=B/'picture.ffconcat'; manifest.write_text('ffconcat version 1.0\n'+''.join(f"file '{p.resolve().as_posix()}'\nduration {n/30:.9f}\n" for p,n in ls),'utf8')
    ff('-f','concat','-safe',0,'-i',manifest,'-i',B/'audio.m4a','-map','0:v:0','-map','1:a:0','-c','copy','-video_track_timescale',90000,'-movflags','+faststart',master)
    ff('-i',new[0],'-i',B/'audio.m4a','-map','0:v','-map','1:a','-t',f'{634/30:.9f}','-c','copy','-movflags','+faststart',B/'Mo-dau-Su-that-an-giau.mp4')
if __name__=='__main__': {'mix':mix,'finish':finish}[sys.argv[1]]()

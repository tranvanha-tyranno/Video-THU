from pathlib import Path
import json, math, sys, shutil, subprocess as sp, re, hashlib
import numpy as np, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter
from scipy.io import wavfile
from scipy.signal import sosfilt,butter
B=Path(__file__).resolve().parent;ROOT=B.parents[2];C=ROOT/'workflows/reference-video/cinematic'
A=B.parent/'r07-xuong'; O=B.parent/'r05-full';D=B/'public';Q=B/'qa';P=B/'parts';F=imageio_ffmpeg.get_ffmpeg_exe()
for p in [D,Q,P]:p.mkdir(exist_ok=True)
def read(p):return json.loads(p.read_text('utf8'))
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),'utf8')
def ff(*args):sp.run([F,'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
def cat(ls,p):
    f=p.with_suffix('.ffconcat');f.write_text('ffconcat version 1.0\n'+''.join(f"file '{v.resolve().as_posix()}'\nduration {n/30:.9f}\n" for v,n in ls),'utf8');ff('-f','concat','-safe',0,'-i',f,'-an','-c:v','copy','-video_track_timescale',90000,p)
def prep():
    orig=C/'src/assets/ova-brand-20261123';img=B/'opening-source.png'
    if not img.exists():shutil.copy2(Path.home()/'AppData/Local/Temp/codex-clipboard-c2b5858a-639b-4f62-a921-6f8f639cd779.png',img)
    im=Image.open(img).convert('RGB')
    # The reference caption is not the new narration. Sample the adjacent unlettered skyline at the same height.
    im.paste(im.crop((1170,848,1171,910)).resize((520,62)),(705,848))
    region=(287,363,701,821);layer=im.crop(region).resize((475,527),Image.Resampling.LANCZOS)
    mask=Image.new('L',layer.size);dr=ImageDraw.Draw(mask);dr.ellipse((9,7,467,519),fill=255);mask=mask.filter(ImageFilter.GaussianBlur(15))
    im.paste(layer,(255,313),mask);im.save(D/'open.png')
    for n in ['fonts','samsung-energy/owl','hpg-r01']:shutil.copytree(O/'public'/n,D/n,dirs_exist_ok=True)
    shutil.copy2(orig/'ova-logo-source-crop-transparent.png',D/'logo.png')
    takes=read(B/'takes.json');pref=read(B/'lengths.json');real=read(A/'shots.json'); sizes={}; mins={}
    for k,ls in takes.items():
        mins[k]=sum(math.ceil(s['samples']/1600) for s in ls)+16
        sizes[k]=max(mins[k],min(pref[k]*30,mins[k]+32))
    # The first mill insert must include 00:59, also in the revised cut.
    start=sum(sizes[k] for k in list(sizes)[:5]);extra=max(0,round(52.8*30)-start)
    for k in ('ident','hook','profit','base'):
        inc=extra//4+(1 if ('ident','hook','profit','base').index(k)<extra%4 else 0);sizes[k]+=inc
    rn=sum(sizes[k] for k in sizes if k in real); rest=sum(sizes.values())-rn
    target=max(rn,math.ceil(rest/4));grow=target-rn
    for j in range(grow):sizes[list(k for k in sizes if k in real)[j%6]]+=1
    # Keep all spoken takes at native speed. Allocate only short reading beats, not silence at the end of the film.
    extra=target*4-rest; natives=[k for k in sizes if k not in real and k not in list(sizes)[:6]]
    for j in range(extra):sizes[natives[j%len(natives)]]+=1
    tl=[];start=0
    for k,n in sizes.items():
        ls=takes[k];lens=[math.ceil(x['samples']/1600) for x in ls];free=n-sum(lens);lead=min(10,max(3,free//5));gap=min(23,max(5,free//2));second=lead+lens[0]+gap
        tl.append(dict(id=k,n=n,start=start,real=k in real,first=lead,second=second));start+=n
    assert sum(q['n'] for q in tl if q['real'])*5==start and start<18000
    save(B/'timeline.json',tl);print([(q['id'],round(q['start']/30,1),round(q['n']/30,1)) for q in tl])
def media():
    tl=read(B/'timeline.json');shots=read(A/'shots.json'); brand=Image.open(D/'logo.png').convert('RGBA');brand.thumbnail((120,108),Image.Resampling.LANCZOS);brand.save(Q/'brand.png')
    src={k:A/'originals'/(v+'.mp4') for k,v in [('hrc','9AkVxjDu1zU'),('six','NBAhZmsKqOQ'),('coke','EPMO5qnh4B4')]};src['ad']=B.parent/'r06-footage/originals/dungquat.mp4'
    sourceids={'hrc':'9AkVxjDu1zU','six':'NBAhZmsKqOQ','coke':'EPMO5qnh4B4','ad':'lG1aZQ15V5E'};cuts=[]
    for q in [q for q in tl if q['real']]:
        k,n=q['id'],q['n']; parts=list(shots[k])
        if k+'-after' in shots:parts+=shots[k+'-after']
        if k=='P03':parts=[('hrc',58.6,165),('six',23.94,123)]
        assert n<=sum(x[2] for x in parts),(k,n,parts)
        # Sample length from each reviewed source range, not from silent padding or loops.
        ratio=n/sum(v[2] for v in parts);counts=[int(v[2]*ratio) for v in parts]
        for j in range(n-sum(counts)):counts[j]+=1
        ls=[];offset=q['start'];ow=Image.open(D/'samsung-energy/owl'/({'P01':'11-point-right','P02':'14-point-up','P03':'06-idea','P06':'05-questioning','P07':'16-confident','P09':'11-point-right'}[k]+'.png')).convert('RGBA')
        ow=ow.crop(ow.getbbox());ow.thumbnail((244,238),Image.Resampling.LANCZOS);ow.save(Q/(k+'-owl.png'))
        for i,((name,t,avail),count) in enumerate(zip(parts,counts)):
            crop={'ad':'crop=1664:936:128:0','coke':'crop=1728:972:96:100'}.get(name,'null')
            v=P/f'{k}-{i}.mp4';fil=f'[0:v]fps=30,{crop},scale=1920:1080,setsar=1[v];[v][1:v]overlay=30:H-h-26[x];[x][2:v]overlay=W-w-39:H-h-39,scale=out_range=full:out_color_matrix=bt601[o]'
            ff('-ss',t,'-i',src[name],'-i',Q/(k+'-owl.png'),'-i',Q/'brand.png','-filter_complex_threads',2,'-filter_complex',fil,'-map','[o]','-an','-frames:v',count,'-c:v','libx264','-threads',4,'-preset','veryfast','-crf',18,'-pix_fmt','yuvj420p','-video_track_timescale',90000,v)
            cuts.append(dict(scene=k,start=offset,n=count,file=str(src[name]),sourceTime=t,source='https://www.youtube.com/watch?v='+sourceids[name],filter=crop));offset+=count;ls.append((v,count))
        cat(ls,P/(k+'.mp4'));print(k,n,flush=True)
    save(Q/'sources.json',cuts)
def mix():
    tl=read(B/'timeline.json');v=read(B/'takes.json');total=sum(s['n'] for s in tl);rate=48000;a=np.zeros(total*1600,np.float32);cues=[];effects=[];rng=np.random.default_rng(44)
    def sound(at,t,duration,label,amp):
        off=round(at*1600);sec=min(duration,(len(a)-off)/rate);x=np.arange(round(sec*rate))/rate
        if t>0:s=(np.sin(2*np.pi*t*x)+.23*np.sin(4*np.pi*t*x+.1))*np.exp(-3*x)*(1-np.exp(-48*x))*np.minimum(1,(x[-1]-x)/.1)
        else:s=sosfilt(butter(2,[450 if t==-1 else 90,4600 if t==-1 else 900],fs=rate,btype='band',output='sos'),rng.normal(size=len(x)))*np.sin(np.pi*x/sec)**2
        a[off:off+len(x)]+=amp*s;effects.append([at,label])
    for q in tl:
        k,n,s,m=q['id'],q['n'],q['start'],q['second']
        for j,(line,pos) in enumerate(zip(v[k],[q['first'],m])):
            sr,w=wavfile.read(B/'takes'/line['file']);assert sr==rate and w.dtype==np.int16;off=(s+pos)*1600
            assert off+len(w)<=(s+n)*1600
            a[off:off+len(w)]+=w.astype('float32')/32768;cues.append([off,off+len(w),line['text']])
        if k=='ident':
            for f,h,amp in [(0,220,.036),(14,329.63,.031),(32,293.66,.029)]:sound(s+f,h,1.9,'opening signature',amp)
        elif q['real']:sound(s+4,-2,min(1.7,n/60),'low machine resonance',.025)
        elif k in ['inventory','order','three','one','analyst','base','profit','path']:sound(s+m,-1,.36,'paper or pencil',.023)
        elif k in ['sale','cost','volume']:sound(s+m,524,.48,'counter contact',.035)
        if not q['real']:
            for j,frame in enumerate(range(63,n-12,81)):sound(s+frame,[146.83,196,220,164.81][(j+tl.index(q))%4],1.85,'soft strings',.010)
    def tc(x):
        t=round(x/48);return f'{t//3600000:02}:{t//60000%60:02}:{t//1000%60:02},{t%1000:03}'
    (B/'Hoa-Phat-OVA.srt').write_text('\n'.join(f'{j}\n{tc(u)} --> {tc(z)}\n{txt}\n' for j,(u,z,txt) in enumerate(cues,1)),'utf8')
    save(Q/'audio-cues.json',effects);wavfile.write(B/'mix.wav',rate,a)
    ff('-i',B/'mix.wav','-af','loudnorm=I=-16:TP=-5.5:LRA=8,aresample=48000,volume=2dB,alimiter=limit=0.54:level=false:latency=true','-c:a','aac','-b:a','192k',B/'audio.m4a')
def finish():
    tl=read(B/'timeline.json');ls=[]
    for q in tl:
        p=P/(q['id']+'.mp4');norm=P/(q['id']+'-90k.mp4');ff('-i',p,'-an','-map','0:v','-c:v','copy','-video_track_timescale',90000,norm);ls.append((norm,q['n']))
    cat(ls,B/'picture.mp4');ff('-i',B/'picture.mp4','-i',B/'audio.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',B/'Hoa-Phat-OVA.mp4')
if __name__=='__main__':globals()[sys.argv[1]]()

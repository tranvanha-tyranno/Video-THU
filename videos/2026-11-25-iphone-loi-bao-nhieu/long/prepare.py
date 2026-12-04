from pathlib import Path
import json
import math
import shutil
import subprocess
import sys
import textwrap

import imageio_ffmpeg
import numpy as np
from scipy.io import wavfile

B = Path(__file__).resolve().parent
SHORT = B.parent
Q = B / "qa"
PUB = B / "public"
FPS = 30
RATE = 48000
SPF = RATE // FPS
F = imageio_ffmpeg.get_ffmpeg_exe()
POSES = ("11-point-right","06-idea","16-confident","05-questioning","13-point-left","14-point-up","07-worried")

def read(path):
    return json.loads(path.read_text("utf-8-sig"))

def save(path, item):
    path.write_text(json.dumps(item, ensure_ascii=False, indent=2), "utf8")

def ff(*args):
    return subprocess.run([F, "-hide_banner", "-y", *map(str, args)], capture_output=True, check=True)

def clock():
    scenes=[]
    start=0
    for i, spec in enumerate(read(B/"script.json")):
        take=read(B/"takes"/(spec["id"]+".json"))
        assert [b["caption"] for b in take["beats"]] == [b["caption"] for b in spec["beats"]]
        offset=12 if spec["id"]=="ident" else 9
        for beat in take["beats"]:
            beat["at"]=offset
            beat["frames"]=math.ceil(beat["samples"]/SPF)
            offset += beat["frames"]+8
        n=offset+(36 if spec["id"]=="bye" else 8)
        take.update(start=start,frames=n,inserts=[],endPose=POSES[(i+2)%len(POSES)])
        scenes.append(take)
        start+=n
    scenes[-1]["frames"]+=(-start)%5
    total=sum(s["frames"] for s in scenes)
    assert 8*60*FPS < total < 10*60*FPS, total/FPS
    footage=total//5
    plan=B/"shot-plan.json"
    if plan.exists():
        for i, shot in enumerate(read(plan)):
            part=next(s for s in scenes if s["id"]==shot["scene"])
            at=shot.get("at")
            if at is None:
                at=max(0,part["beats"][shot["beat"]]["at"]+shot.get("offset",-9))
            cat=shot.get("kind","shop")
            n=shot.get("frames")
            if n is None:
                n=footage
            assert 0 <= at < at+n <= part["frames"],(part["id"],at,n,part["frames"])
            assert all(at+n <= c["at"] or at >= c["at"]+c["frames"] for c in part["inserts"]), part["id"]
            assert n <= round(30*shot["available"]), (part["id"],n,shot["available"])
            assert n > shot["actionFrame"]+33, shot
            part["inserts"].append(dict(shot,at=at,frames=n,kind=cat,file=f"{i+1:02d}-{part['id']}.mp4"))
            footage-=n
        assert footage==0,footage
    timeline=dict(fps=30,frames=total,realFrames=total//5-footage,scenes=scenes)
    save(B/"timeline.json",timeline)
    print(f"{total/FPS:.3f}s  {total} frames  footage={timeline['realFrames']}",flush=True)
    for part in scenes:
        print(f"{part['id']:16s}  {part['start']/30:6.2f}  {part['frames']/30:5.2f}  {[round(t['at']/30,2) for t in part['beats']]}  {[(c['at'],c['frames']) for c in part['inserts']]}",flush=True)
    return timeline

def media(timeline):
    d=PUB/"footage"
    d.mkdir(exist_ok=True)
    for part in timeline["scenes"]:
        for shot in part["inserts"]:
            src=B/shot["source"]
            dst=d/shot["file"]
            # Every original keeps its aspect ratio. A shot can avoid an edge mark using a documented crop.
            pre=shot.get("crop")
            filters=([pre] if pre else [])+["fps=30","scale=1440:810:force_original_aspect_ratio=decrease:force_divisible_by=2","setsar=1"]
            try:
                ff("-loglevel","error","-threads",2,"-ss",shot["sourceAt"],"-i",src,"-vf",",".join(filters),
                   "-frames:v",shot["frames"],"-an","-c:v","libx264","-threads",3,"-preset","fast","-crf",17,
                   "-pix_fmt","yuv420p",dst)
            except subprocess.CalledProcessError as err:
                print(err.stderr.decode(),flush=True)
                raise

def stamp(frac):
    ms=round(frac*1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"

def audio(timeline):
    total=timeline["frames"]*SPF
    track=np.zeros(total,np.float32)
    narration=np.zeros_like(track)
    cues=[]
    captions=[]
    sounds={
      "tap":("tap.ogg","https://freesound.org/people/Mediasaur/sounds/788933/"),
      "slide":("slide.ogg","https://freesound.org/people/MeanRaccoon/sounds/830856/"),
      "paper":("paper.ogg","https://freesound.org/people/deleted_user_6479820/sounds/393811/"),
      "click":("click.ogg","https://freesound.org/people/adh.dreaming/sounds/671105/"),
      "close":("close.ogg","https://freesound.org/people/SamsterBirdies/sounds/745291/"),
      "key":("key.ogg","https://freesound.org/people/Jummit/sounds/528561/"),
    }
    cached={}
    for key,(name,_) in sounds.items():
        cached[key]=np.frombuffer(ff("-v","error","-i",SHORT/"audio-assets"/name,"-ac",1,"-ar",RATE,
                                    "-f","f32le","pipe:1").stdout,np.float32)

    def add(frame,wave,gain,action=None,source=None,line=""):
        off=frame*SPF
        n=min(len(wave),len(track)-off)
        if n<=0: return
        track[off:off+n]+=gain*wave[:n]
        if action:
            cues.append(dict(frame=frame,endFrame=frame+math.ceil(n/SPF),action=action,source=source,
                             gainDb=round(20*math.log10(gain),2),narration=line))

    def sfx(frame,key,gain,action,line):
        file,url=sounds[key]
        add(frame,cached[key],gain,action,{"file":"../audio-assets/"+file,"url":url,"license":"CC0"},line)

    def tone(frame,hz,duration,gain,action=None):
        t=np.arange(int(RATE*duration),dtype=np.float32)/RATE
        w=(np.sin(2*np.pi*hz*t)+.29*np.sin(4*np.pi*hz*t+.12)+.09*np.sin(6*np.pi*hz*t))
        w*= (1-np.exp(-68*t))*np.exp(-2.3*t)*np.minimum(1,(t[-1]-t)*8)
        add(frame,w,gain,action,{"file":"prepare.py","license":"original"})

    sceneFX={
      "shop":[(0,30,"slide"),(1,35,"tap"),(2,38,"click")],
      "receipt":[(0,22,"key"),(0,32,"key"),(1,12,"paper"),(2,34,"tap")],
      "book":[(0,18,"slide"),(1,28,"paper"),(2,37,"key")],
      "bench":[(0,38,"slide"),(1,51,"click"),(2,55,"tap")],
      "warehouse":[(0,34,"close"),(1,42,"slide"),(2,39,"tap")],
      "balance":[(0,26,"tap"),(1,35,"close"),(2,39,"key")],
      "transfer":[(0,32,"slide"),(1,58,"tap"),(2,31,"paper")],
      "ledger":[(0,43,"paper"),(1,34,"tap"),(2,40,"close")],
      "calendar":[(0,36,"click"),(1,42,"key"),(2,41,"paper")],
    }
    for s in timeline["scenes"]:
        start=s["start"]
        for t in s["beats"]:
            rate,raw=wavfile.read(B/"takes"/t["file"])
            assert rate==RATE and raw.dtype==np.int16
            a=(start+t["at"])*SPF
            z=a+len(raw)
            narration[a:z]=raw.astype(np.float32)/32768
            words=textwrap.wrap(t["caption"],width=43,break_long_words=False)
            chunks=["\n".join(words[i:i+2]) for i in range(0,len(words),2)]
            weight=sum(len(chunk) for chunk in chunks)
            elapsed=0
            for chunk in chunks:
                x=a+round((z-a)*elapsed/weight)
                elapsed+=len(chunk)
                y=a+round((z-a)*elapsed/weight)
                captions.append((x,y,chunk))
        if s["id"]=="ident" or s["id"]=="bye":
            order=[220,329.63,293.66] if s["id"]=="ident" else [293.66,329.63,220]
            for i,hz in enumerate(order):
                tone(start+i*16,hz,2.1,.052-i*.006,"Nhạc hiệu OVA")
            continue
        sw=sceneFX.get(s["kind"],[(0,12,"paper"),(1,30,"click")])
        for i,offset,key in sw:
            i=min(i,len(s["beats"])-1)
            t=s["beats"][i]
            local=min(t["at"]+offset,s["frames"]-12)
            if not any(c["at"] <= local < c["at"]+c["frames"] for c in s["inserts"]):
                sfx(start+local,key,.035 if key=="close" else .046,s["label"] or "Đánh dấu ô trên trang nguồn",t["caption"])
        for c in s["inserts"]:
            key={"bench":"click","warehouse":"close","transfer":"paper"}.get(c["kind"],"tap")
            sfx(start+c["at"]+c["actionFrame"],key,.054,c["action"],s["beats"][c["beat"]]["caption"])
        if s["id"] in {"multiply","recap"}:
            tone(start+s["beats"][1]["at"]+43,392,1.03,.053,"Kết quả lãi gộp minh họa")
    motifs=[(146.83,220,293.66,196),(130.81,196,261.63,164.81),(164.81,246.94,329.63,220)]
    for group, frame in enumerate(range(126,timeline["frames"]-120,127)):
        notes=motifs[(group//7)%len(motifs)]
        for j,hz in enumerate(notes):
            tone(frame+j*29,hz,1.48,.0075 if j in (0,3) else .0046)
    for off in range(0,total,480000):
        segment=slice(off,min(off+480000,total))
        voice=narration[segment]
        env=np.sqrt(np.mean(np.pad(voice,(0,(-len(voice))%480)).reshape(-1,480)**2,axis=1))
        track[segment]*=(1-.37*np.repeat(np.clip(env*14,0,1),480)[:len(voice)])
        track[segment]+=voice
    wavfile.write(B/"mix.wav",RATE,track)
    encode_mix()
    save(Q/"audio-cues.json",sorted(cues,key=lambda t:t["frame"]))
    (B/"exports/iPhone-30-trieu.vi.srt").write_text("\n\n".join(
      f"{i}\n{stamp(a/RATE)} --> {stamp(z/RATE)}\n{txt}" for i,(a,z,txt) in enumerate(captions,1))+"\n","utf8")
    for key,name in (("caption","loi-goc"),("spoken","loi-phien-am")):
        (B/(name+".txt")).write_text("\n\n".join(" ".join(t[key] for t in s["beats"]) for s in timeline["scenes"]),"utf8")

def encode_mix():
    # Use first-pass measurements as inputs to keep the target stable across native takes.
    import re
    filters="highpass=f=52,acompressor=threshold=0.14:ratio=2.5:attack=5:release=80:knee=2.8,loudnorm=I=-16:TP=-5.2:LRA=8"
    out=ff("-i",B/"mix.wav","-af",filters+":print_format=json","-f","null","-").stderr.decode()
    m=json.loads(re.findall(r"\{[^{}]*\}",out,re.S)[-1])
    two=filters+f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    from uuid import uuid4
    temp=B/("audio-"+uuid4().hex+".m4a")
    ff("-loglevel","error","-i",B/"mix.wav","-af",two+",aresample=48000,volume=1.45dB,alimiter=limit=.55:level=false:attack=3:release=50:latency=true",
       "-c:a","aac","-b:a","160k","-movflags","+faststart",temp)
    ff("-v","error","-xerror","-i",temp,"-f","null","-")
    temp.replace(B/"audio.m4a")

if __name__=="__main__":
    pp=clock()
    if "media" in sys.argv: media(pp)
    if "audio" in sys.argv: audio(pp)




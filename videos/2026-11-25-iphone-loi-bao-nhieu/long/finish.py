from pathlib import Path
import hashlib
import json
import re
import shutil
import sys

import av
import numpy as np
from PIL import Image, ImageDraw
from prepare import B, Q, FPS, ff, read, save, stamp

EXPORT = B/"exports"/"iPhone-30-trieu-Apple-loi-bao-nhieu-08m50.mp4"
T = read(B/"timeline.json")

def stream(path):
    with av.open(path) as f:
        v=f.streams.video[0]
        assert (v.width,v.height,v.codec_context.name,v.average_rate)==(1920,1080,"h264",FPS), path
        return int(v.frames),float(v.duration*v.time_base)

def mux():
    parts=[]
    revised={"direct","assembly","logistics","retail","rd","services","calendar","recap"}
    for s in T["scenes"]:
        folder="parts-review" if s["id"] in revised else "parts"
        item=B/folder/(s["id"]+".mp4")
        n,duration=stream(item)
        assert n==s["frames"] and abs(duration-n/FPS)<=.001,(item,n,duration)
        parts.append((item,n))
    # Set concat durations from integer frame counts to avoid drift across scene boundaries.
    list_file=B/"parts.ffconcat"
    list_file.write_text("ffconcat version 1.0\n"+"".join(
      f"file '{item.as_posix()}'\nduration {n/FPS:.9f}\n" for item,n in parts),"utf8")
    ff("-v","error","-f","concat","-safe",0,"-i",list_file,"-i",B/"audio.m4a",
       "-map","0:v","-map","1:a","-c","copy","-bsf:v","setts=pts=N*3000:dts=N*3000:duration=3000:time_base=1/90000","-t",T["frames"]/FPS,
       "-video_track_timescale",90000,"-movflags","+faststart",EXPORT)

def decode(path, filters, w, h):
    data=ff("-v","error","-i",path,"-an","-vf",filters,"-fps_mode","passthrough",
            "-pix_fmt","rgb24","-f","rawvideo","pipe:1").stdout
    return np.frombuffer(data,dtype=np.uint8).reshape((-1,h,w,3))

def proof_sheet(frames, indices, path, cols=4, labels=None):
    h,w=frames.shape[1:3]
    rows=(len(indices)+cols-1)//cols
    out=Image.new("RGB",(cols*w,rows*(h+23)),"#1b2d3f")
    pen=ImageDraw.Draw(out)
    for i,n in enumerate(indices):
        x,y=i%cols*w,i//cols*(h+23)
        out.paste(Image.fromarray(frames[i]),(x,y))
        pen.text((x+5,y+h+3),(labels[i]+" " if labels else "")+stamp(n/FPS)[:-2],fill="white")
    out.save(path,quality=93)

def select(path, ids, w=360,h=202):
    filters="select="+ "+".join(fr"eq(n\,{n})" for n in ids) + f",scale={w}:{h}"
    result=decode(path,filters,w,h)
    assert len(result)==len(ids)
    return result

def sha(path):
    with path.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()

def check():
    revised_parts={"direct","assembly","logistics","retail","rd","services","calendar","recap"}
    assert stream(EXPORT)==(T["frames"],T["frames"]/FPS)
    ff("-v","error","-xerror","-i",EXPORT,"-f","null","-")
    with av.open(EXPORT) as f:
        a=f.streams.audio[0]
        assert a.codec_context.name=="aac" and a.codec_context.sample_rate==48000
        assert abs(float(a.duration*a.time_base)-T["frames"]/FPS)<.04
    print("Full decode passed",flush=True)

    shots=[]
    overview=[]
    for scene in T["scenes"]:
        a,n=scene["start"],scene["frames"]
        overview.append((a,scene["id"]))
        overview.append((a+int(n*.55),scene["id"]))
        overview.append((a+n-1,scene["id"]))
        for shot in scene["inserts"]:
            shots.append(dict(shot,globalStart=a+shot["at"],scene=scene["id"],narration=scene["beats"][shot["beat"]]["caption"]))
    assert sum(s["frames"] for s in shots)*5==T["frames"]
    ids=[n for n,_ in overview]
    groups=[shots[k:k+6] for k in range(0,len(shots),6)]
    frame_groups=[[s["globalStart"]+round((s["frames"]-1)*pct) for s in group for pct in (0,.33,.66,.94)] for group in groups]
    all_frames=sorted(set([*ids,*(x for g in frame_groups for x in g)]))
    pool=dict(zip(all_frames,select(EXPORT,all_frames)))
    for i in range(0,len(ids),30):
        subset=ids[i:i+30]
        proof_sheet(np.asarray([pool[n] for n in subset]),subset,Q/f"overview-{i//30+1}.jpg",5,
                    [label for _,label in overview[i:i+30]])
    for k,(subset,views) in enumerate(zip(groups,frame_groups),1):
        proof_sheet(np.asarray([pool[n] for n in views]),views,Q/f"footage-{k}.jpg",4,
                    [s["scene"] for s in subset for _ in range(4)])
    ff("-v","error","-i",EXPORT,"-frames:v",1,Q/"opening.png")

    # Decode one clean central window in each insert and match all frame positions to its prepared clip.
    for scene in [s for s in T["scenes"] if s["inserts"]]:
        scene_clip=B/("parts-review" if scene["id"] in revised_parts else "parts")/(scene["id"]+".mp4")
        for shot in scene["inserts"]:
            original=B/"public/footage"/shot["file"]
            target_height=780
            target_width=1386
            with av.open(original) as f:
                v=f.streams.video[0]
                w,h=v.width,v.height
            scale=min(target_width/w,target_height/h)
            rw,rh=round(w*scale/2)*2,round(h*scale/2)*2
            left=460 if shot["side"]=="left" else 74
            x,y=411,209
            vx=left+(target_width-rw)//2
            vy=102+(target_height-rh)//2
            expected=decode(original,f"scale={rw}:{rh},crop=540:318:{x}:{y},scale=54:32",54,32)
            observed=decode(scene_clip,
              f"crop=540:318:{vx+x}:{vy+y},trim=start_frame={shot['at']}:end_frame={shot['at']+shot['frames']},scale=54:32",54,32)
            assert len(expected)==len(observed)==shot["frames"], (shot["file"],len(expected),len(observed))
            comparison=np.min([np.abs(expected[np.clip(np.arange(len(expected))+d,0,len(expected)-1)].astype(np.int16)-observed).mean((1,2,3))
                 for d in (-2,-1,0,1,2)],axis=0)
            assert np.quantile(comparison,.95)<11 and comparison.max()<31, (shot["file"],np.quantile(comparison,.95),comparison.max())
            print("Matched",shot["file"],shot["frames"],round(float(comparison.max()),2),flush=True)
    sound=ff("-nostats","-i",EXPORT,"-vn","-af","ebur128=peak=true","-f","null","-").stderr.decode()
    lufs=float(re.findall(r"I:\s*([-\d.]+)\s+LUFS",sound)[-1])
    peak=float(re.findall(r"Peak:\s*([-\d.]+)\s+dBFS",sound)[-1])
    assert -17 <= lufs <= -15 and peak <= -4, (lufs,peak)
    srt=EXPORT.parent/"iPhone-30-trieu.vi.srt"
    timestamps=re.findall(r"(\d\d):(\d\d):(\d\d),(\d\d\d)",srt.read_text("utf8"))
    times=[int(h)*3600+int(m)*60+int(s)+int(ms)/1000 for h,m,s,ms in timestamps]
    assert times==sorted(times) and times[0]<.6 and times[-1]<T["frames"]/FPS
    source_data=dict(
      totalFrames=T["frames"],duration=T["frames"]/FPS,format="1920x1080-30fps-H264-AAC",
      fullDecode=True,footageFrames=int(sum(s["frames"] for s in shots)),footagePercent=20.0,
      LUFS=lufs,truePeak=peak,sha256=sha(EXPORT),srtCues=len(times)//2,footage=shots)
    save(Q/"verified.json",source_data)
    archive=B.parent.parent/"_archive"/B.parent.name/"long"
    archive.mkdir(parents=True,exist_ok=True)
    for path in (EXPORT,srt,Q/"verified.json"):
        copy=Path(shutil.copy2(path,archive))
        assert sha(copy)==sha(path)
    print("VERIFIED",source_data["duration"],source_data["footageFrames"],lufs,peak,source_data["sha256"],flush=True)

if __name__=="__main__":
    if "--existing" not in sys.argv: mux()
    if "--mux-only" not in sys.argv: check()


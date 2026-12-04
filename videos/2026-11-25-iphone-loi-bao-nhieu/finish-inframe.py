from pathlib import Path
import hashlib
import json
import re
import shutil
import textwrap

import av
import numpy as np
from PIL import Image, ImageDraw
from verify import run, sample, B, TIMING

D = B / "inframe"
V = D / "iPhone-30-trieu.mp4"
S = V.with_suffix(".vi.srt")
run("-v","error","-i",D/"picture.mp4","-i",B/"audio.m4a","-map","0:v","-map","1:a","-t",TIMING["frames"]/30,"-c","copy","-movflags","+faststart",V)
run("-v","error","-xerror","-i",V,"-f","null","-")
with av.open(V) as film:
    video = film.streams.video[0]
    assert (video.width,video.height,video.average_rate,video.frames)==(1920,1080,30,TIMING["frames"])
    assert abs(float(video.duration*video.time_base)-float(film.streams.audio[0].duration*film.streams.audio[0].time_base))<.05

def stamp(t):
    ms=round(t*1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"

cues = []
for scene in TIMING["scenes"]:
    for beat in scene["beats"]:
        start=(scene["start"]+beat["at"])/30
        end=start+beat["samples"]/48000
        line=beat["caption"]
        pieces=[line]
        if len(line)>89:
            breaks=[m.end() for m in re.finditer(r"[,.] (?=\S)",line)]
            if breaks:
                idx=min(breaks,key=lambda n:abs(n-len(line)/2))
                pieces=[line[:idx].strip(),line[idx:].strip()]
        for idx,piece in enumerate(pieces):
            a=start if idx==0 else split
            split=end if idx==len(pieces)-1 else start+(end-start)*len(piece)/len(line)
            cues.append(f"{len(cues)+1}\n{stamp(a)} --> {stamp(split)}\n"+textwrap.fill(piece,width=43))
S.write_text("\n\n".join(cues)+"\n","utf8")

sound=run("-nostats","-i",V,"-vn","-af","ebur128=peak=true","-f","null","-").stderr.decode()
lufs=float(re.findall(r"I:\s*([-\d.]+)\s+LUFS",sound)[-1])
peak=float(re.findall(r"Peak:\s*([-\d.]+)\s+dBFS",sound)[-1])
assert -17<=lufs<=-15 and peak<=-4
roi="crop=800:480:900:382,scale=60:36"
actual=sample(V,roi,60,36).astype("float32")
records=[]
views=[]
for scene in TIMING["scenes"]:
    ins=scene["insert"]
    if not ins: continue
    a=scene["start"]+ins["at"]
    n=ins["frames"]
    expected=sample(B/"public/footage"/(scene["id"]+".mp4"),"scale=1920:1080,"+roi,60,36)
    # Nearest source frame around browser presentation time (24/25 -> 30 fps).
    error=np.min([np.abs(expected[np.clip(np.arange(n)+offset,0,n-1)]-actual[a:a+n]).mean((1,2,3))
                  for offset in (-2,-1,0,1,2)],axis=0)
    assert len(expected)==n and error.max()<5, (scene["id"],error.max())
    records.append({"scene":scene["id"],"start":a,"count":n,"maxRGBError":round(float(error.max()),2),"source":ins["url"]})
    views.extend([a+round((n-1)*x) for x in (0,.35,.70,.97)])
assert sum(x["count"] for x in records)*5==len(actual)
views += [0, int(29*30),int(42.8*30),TIMING["frames"]-18]
thumbs=sample(V,"scale=400:224",400,224)
sheet=Image.new("RGB",(1600,5*245),"#152837")
pen=ImageDraw.Draw(sheet)
for i,idx in enumerate(views):
    x,y=i%4*400,i//4*245
    sheet.paste(Image.fromarray(thumbs[idx]),(x,y))
    pen.text((x+7,y+225),f"{idx/30:.2f} s",fill="white")
sheet.save(D/"phone-review.jpg",quality=93)
def digest(path):
    with path.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
out={"seconds":len(actual)/30,"frames":len(actual),"footage":records,"realFrames":sum(x["count"] for x in records),"LUFS":lufs,"truePeak":peak,"srtCues":len(cues),"sha256":digest(V),"fullDecode":True,"format":"1920x1080p30"}
(D/"verified.json").write_text(json.dumps(out,indent=2,ensure_ascii=False),"utf8")
archive=B.parent/"_archive"/B.name/"inframe"
archive.mkdir(parents=True,exist_ok=True)
for p in (V,S,D/"verified.json"):
    copied=Path(shutil.copy2(p,archive))
    assert digest(copied)==digest(p)
print(json.dumps(out))

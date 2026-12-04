from pathlib import Path
import hashlib
import json
import math
import re
import shutil
import subprocess
import textwrap
import av
import imageio_ffmpeg

D=Path(__file__).resolve().parent
O=D/"delivery"
O.mkdir(exist_ok=True)
T=json.loads((D/"timeline.json").read_text("utf-8-sig"))
scenes=T["scenes"]
ids={s["id"]:s["start"] for s in scenes}
titles={"ident":"Một chiếc iPhone 30 triệu", "receipt":"Tách thuế khỏi hóa đơn",
        "supply":"Từ linh kiện tới giá vốn", "revenue":"Apple công bố gì?",
        "weight":"Một tỷ lệ cho nhiều sản phẩm", "multiply":"Phép tính 10,9 triệu",
        "retail":"Một chiếc máy, hai hóa đơn", "costs":"Từ lãi gộp tới lãi ròng",
        "services":"Thiết bị và dịch vụ", "threeQuestions":"Ba câu hỏi để kiểm con số"}
starts=[ids[k] for k in titles]
assert starts==sorted(starts) and starts[0]==0
meta=O/"chapters.ffmeta"
meta.write_text(";FFMETADATA1\ntitle=Một chiếc iPhone 30 triệu, Apple lời bao nhiêu?\nartist=Sự thật ẩn giấu\n"+
    "".join(f"[CHAPTER]\nTIMEBASE=1/30\nSTART={a}\nEND={z}\ntitle={name}\n"
    for a,z,name in zip(starts,starts[1:]+[T["frames"]],titles.values())),"utf8")
master=D/"exports/iPhone-30-trieu-Apple-loi-bao-nhieu-08m50.mp4"
out=O/"iPhone-30-trieu.mp4"
exe=imageio_ffmpeg.get_ffmpeg_exe()
def run(*args):
    return subprocess.run([exe,"-nostdin","-hide_banner","-y",*map(str,args)],capture_output=True,check=True)
soundtrack=O/"soundtrack.m4a"
af="highpass=f=52,acompressor=threshold=0.14:ratio=2.5:attack=5:release=80:knee=2.8,loudnorm=I=-16:TP=-5.2:LRA=8"
meter=run("-nostats","-i",D/"mix.wav","-af",af+":print_format=json","-f","null","-").stderr.decode()
meas=json.loads(re.findall(r"\{[^{}]*\}",meter,re.S)[-1])
af+=f":measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:linear=true"
run("-loglevel","error","-i",D/"mix.wav","-af",af+",aresample=48000,volume=1.45dB,alimiter=limit=.55:level=false:latency=true","-c:a","aac","-ac",1,"-b:a","160k",soundtrack)
run("-loglevel","error","-xerror","-i",soundtrack,"-f","null","-")
run("-loglevel","error","-i",master,"-i",soundtrack,"-i",meta,"-map","0:v:0","-map","1:a:0","-c","copy","-t",T["frames"]/30,"-map_metadata",2,"-map_chapters",2,"-movflags","+faststart",out)
def verify_media(path):
    with av.open(path) as c:
        v=c.streams.video[0]
        assert (v.width,v.height,v.frames)==(1920,1080,T["frames"])
        assert abs(v.duration*v.time_base-v.frames/30)<.0001
        assert 480<float(v.duration*v.time_base)<600
        tracks=[c.streams.video[0],c.streams.audio[0]]
        hashes={s.type:hashlib.sha256() for s in tracks}
        for p in c.demux(tracks):
            hashes[p.stream.type].update(bytes(p))
        return {k:h.hexdigest() for k,h in hashes.items()}
h=verify_media(out)
assert h['video']==verify_media(master)['video']
log=run("-xerror","-i",out,"-af","ebur128=peak=true","-f","null","-").stderr.decode(errors="replace")
assert log.split("Stream mapping:")[0].count("Chapter #0:")==len(starts)
lufs=float(re.findall(r"I:\s*([-\d.]+)\s+LUFS",log)[-1])
peak=float(re.findall(r"Peak:\s*([-\d.]+)\s+dBFS",log)[-1])
assert -17<=lufs<=-15 and peak<=-4

def stamp(ms):
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"

def captions(line):
    words=line.split()
    def divide(words):
        line=" ".join(words)
        if len(line)<=76: return [line]
        options=[]
        for i in range(1,len(words)):
            a,b=" ".join(words[:i])," ".join(words[i:])
            score=abs(len(a)-len(b))+(0 if a[-1] in ".,?!:;" else 16)
            if min(len(a),len(b))<15: score+=50
            options.append((score,i))
        cut=min(options)[1]
        return divide(words[:cut])+divide(words[cut:])
    return divide(words)
cues=[]
for scene in scenes:
    for beat in scene["beats"]:
        parts=captions(beat["caption"])
        weight=sum(len(p.split()) for p in parts)
        start=round((scene["start"]+beat["at"])*1000/30)
        ms=round(beat["samples"]/48)
        sofar=0
        for p in parts:
            a=start+round(ms*sofar/weight)
            sofar+=len(p.split())
            z=start+round(ms*sofar/weight)
            assert z>a
            cues.append(f"{len(cues)+1}\n{stamp(a)} --> {stamp(z)}\n"+textwrap.fill(p,40))
srt=out.with_suffix(".vi.srt")
srt.write_text("\n\n".join(cues)+"\n","utf8")
report={"runtimeSeconds":T["frames"]/30,"frames":T["frames"],"footageFrames":sum(c["frames"] for s in scenes for c in s["inserts"]),
    "chapters":dict(zip(titles.values(),starts)),"trackHashes":h,"LUFS":lufs,"truePeak":peak,"srtCues":len(cues),"fullDecode":True}
assert report["footageFrames"]*5==T["frames"]
(O/"verified.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),"utf8")
archive=D.parents[1]/"_archive"/D.parent.name/"long-chapters"
archive.mkdir(parents=True,exist_ok=True)
for file in (out,srt,O/"verified.json"):
    copy=Path(shutil.copy2(file,archive))
    with copy.open("rb") as a,file.open("rb") as b: assert hashlib.file_digest(a,"sha256").digest()==hashlib.file_digest(b,"sha256").digest()
print(json.dumps(report,ensure_ascii=True))

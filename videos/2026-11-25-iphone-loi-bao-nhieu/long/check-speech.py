from pathlib import Path
import json
import sys

from faster_whisper import WhisperModel
from prepare import B, Q, RATE, ff, read

t=read(B/"timeline.json")
ids={"hook","vat","revenue","margin","multiply","channel","costs","services","recap"}
model=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2,local_files_only=True)
results=[]
for s in t["scenes"]:
    if s["id"] not in ids:
        continue
    path=Q/("voice-check-"+s["id"]+".wav")
    ff("-v","error","-ss",s["start"]/30,"-i",B/"audio.m4a","-t",s["frames"]/30,
       "-ar","16000","-ac","1",path)
    detected,_=model.transcribe(str(path),language="vi",beam_size=3,condition_on_previous_text=False)
    text=" ".join(seg.text.strip() for seg in detected)
    results.append(dict(scene=s["id"],seconds=s["start"]/30,script=" ".join(b["caption"] for b in s["beats"]),asr=text))
    print(s["id"],text,flush=True)
(Q/"numbers-asr.json").write_text(json.dumps(results,ensure_ascii=False,indent=2),"utf8")


from pathlib import Path
import json
from faster_whisper import WhisperModel

b = Path(__file__).resolve().parent
model = WhisperModel("small", device="cpu", compute_type="int8", local_files_only=True, cpu_threads=2)
segments, _ = model.transcribe(str(b/"audio.m4a"), language="vi", beam_size=3, word_timestamps=True, condition_on_previous_text=False)
out=[]
for segment in segments:
    out.append(dict(start=segment.start, end=segment.end, text=segment.text, words=[dict(start=w.start,end=w.end,text=w.word,p=w.probability) for w in segment.words or []]))
    print(round(segment.start,2), segment.text, flush=True)
(b/"qa/asr-vi.json").write_text(json.dumps(out,ensure_ascii=False,indent=2),"utf8")


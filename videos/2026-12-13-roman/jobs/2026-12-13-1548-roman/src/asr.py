from pathlib import Path
import json,sys
from faster_whisper import WhisperModel
B=Path(__file__).resolve().parents[1];model=WhisperModel('small',device='cpu',compute_type='int8',local_files_only=True,cpu_threads=4)
p=Path(sys.argv[1]) if len(sys.argv)>1 else B/'audio/vo.wav'; data=[]
for s in model.transcribe(str(p),language='vi',beam_size=5,word_timestamps=True,condition_on_previous_text=False)[0]:
 print(s.start,s.end,s.text,flush=True);data.extend([dict(t=w.word.strip(),b=round(w.start,3),e=round(w.end,3),p=round(w.probability,3)) for w in s.words]);
(B/'logs'/('asr-'+p.stem+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1),'utf8')

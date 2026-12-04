"""r03: repair semantic visuals and transitions while preserving the exact r02 voice."""
import argparse,difflib,json,math,re,shutil
from pathlib import Path
import numpy as np
from PIL import Image
import vingroup_upgrade as previous
ROOT=previous.ROOT
OLD=previous.BATCH
BATCH=OLD.parent/'r03'
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-clarity'
save,sha,ff=previous.save,previous.sha,previous.ff

def prepare():
 for d in ['audio','qa','review','exports','source-snapshot']:(BATCH/d).mkdir(parents=True,exist_ok=True)
 PUB.mkdir(parents=True,exist_ok=True)
 plan=json.loads((OLD/'timeline.json').read_text(encoding='utf-8'))
 for s in plan['scenes']:
  ar=json.loads((OLD/'audio'/f"{s['id']}-asr.json").read_text(encoding='utf-8'))
  words=previous.old.expanded_asr_words(ar['words']);expected=s['text'].split()
  a=[previous.old.normalize(x) for x in expected];b=[previous.old.normalize(x['text']) for x in words]
  match=difflib.SequenceMatcher(None,a,b,autojunk=False)
  anchors=[(i+k,words[j+k]['start']) for i,j,n in match.get_matching_blocks() for k in range(n)]
  times=np.maximum.accumulate(np.interp(np.arange(len(a)),[x[0] for x in anchors],[x[1] for x in anchors]))
  s['wordTimes']=[float(s['start']+x) for x in times]
  repaired=[]
  for c in s['cues']:
   phrase=c['text'];pos=s['text'].find(phrase)
   if pos<0:raise ValueError('Missing literal cue '+phrase)
   idx=len(s['text'][:pos].split());repaired.append(dict(text=phrase,time=s['wordTimes'][idx],method='literal case/punctuation occurrence + ASR token interpolation'))
  s['cues']=repaired
  s['shots']=[] # Reject unrelated stock rather than carrying it into a new renderer.
 plan['revision']='r03';plan['transitionFrames']=12
 save(BATCH/'timeline.json',plan);save(PUB/'timeline.json',plan)
 for name in ['final-mix.wav','narration.wav']:
  shutil.copy2(OLD/'audio'/name,BATCH/'audio'/name)
 shutil.copy2(BATCH/'audio/final-mix.wav',PUB/'final-mix.wav')
 save(BATCH/'audio/preserved-take.json',{'sourceBatch':str(OLD),'mixSHA256':sha(OLD/'audio/final-mix.wav'),'newTTSCalls':0,'timeStretch':False,'captionTextPreserved':True,'durationFrames':plan['durationFrames']})
 # Curated original photographs and exact financial source rows only.
 selected={'times-city.jpg':OLD/'assets/derivatives/vingroup-times-city-logo-free-architecture.jpg',
  'central-park.jpg':OLD/'assets/derivatives/vinhomes-central-park-fit.jpg',
  'car-detail.jpg':OLD/'assets/derivatives/vinfast-vfe34-logo-free-detail.jpg',
  'owl.png':previous.PUB/'brand/cu-den-canonical-transparent-tight.png'}
 for name,p in selected.items():shutil.copy2(p,PUB/name)
 for name in ['expense','paid','cfo','support']:shutil.copy2(previous.PUB/f'{name}.png',PUB/f'{name}.png')
 # Actual period headers and relevant full rows retained for context, not fabricated PDFs.
 for name,source,box in [
  ('results',OLD.parent/'research/6M2025-reviewed-p13.png',(.13,.08,.92,.82)),
  ('cash',OLD.parent/'research/6M2025-p15.png',(.13,.08,.92,.88)),
  ('interest',OLD.parent/'research/6M2025-reviewed-p83.png',(.13,.09,.92,.54)),
  ('capital',OLD.parent/'research/6M2025-reviewed-p51.png',(.13,.08,.92,.86))]:
  im=Image.open(source);w,h=im.size;im.crop(tuple(round(v*(w if i%2==0 else h)) for i,v in enumerate(box))).save(PUB/f'{name}-page.png')
 for p in previous.PUB.glob('BeVietnamPro-*.ttf'):shutil.copy2(p,PUB/p.name)
 shutil.copy2(previous.PUB/'brand/fonts/Baloo2/Baloo2-ExtraBold.ttf',PUB/'Baloo2-ExtraBold.ttf')
 save(BATCH/'qa/semantic-assets.json',{'excluded':'All generic foreign-construction, office, aerial, retail and robot-factory stock from r02. No stock quota.','selected':[{'file':name,'source':str(p),'sha256':sha(p)} for name,p in selected.items()],'documents':'Exact report crops from retained reviewed6T2025 source; period/unit labels remain visible.','role':'Actual entity photos for asset context; source documents for evidence; coded mechanisms for accounting/cash/obligations.','logos':'No inserted logo. Previously inspected logo-free architecture/car crops; no creator watermark removal.'})
 # Read original text, cue repairs, and duration together before rendering.
 assert plan['durationFrames']==13206
 assert all(s['text']==o['text'] and s['captions']==o['captions'] and s['start']==o['start'] for s,o in zip(plan['scenes'],json.loads((OLD/'timeline.json').read_text(encoding='utf-8'))['scenes']))
 save(BATCH/'qa/timing-repair.json',{'u23':next(s['cues'] for s in plan['scenes'] if s['id']=='u23'),'u30':next(s['cues'] for s in plan['scenes'] if s['id']=='u30'),'method':'Literal phrase with original punctuation/case resolves repeated words; matched-token interpolation is an estimate, not verified phoneme timing.','mixUnchanged':sha(BATCH/'audio/final-mix.wav')==sha(OLD/'audio/final-mix.wav')})
 print('PREPARED r03',plan['durationFrames']/30,flush=True)

def mux():
 for name,label in [('main','16x9'),('square','1x1')]:
  ff('-i',BATCH/f'renders/{name}-picture-full.mp4','-i',BATCH/'audio/final-mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-t','440.2','-movflags','+faststart',BATCH/f'exports/Vingroup-r03-ro-co-che-{label}.mp4')
  print('MUX',name,flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('phase');args=p.parse_args();globals()[args.phase]()

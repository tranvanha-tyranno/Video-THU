"""Resumable local-only Samsung production: prepare, speak, align, timeline."""
import argparse, hashlib, json, math, re, shutil, time, wave, unicodedata
from pathlib import Path
import numpy as np
from samsung_content import SCENES, TITLE, QUESTION, THESIS
ROOT=Path(__file__).resolve().parents[2]
BATCH=ROOT/'videos/2026-11-24-samsung-kiem-tien'
PUB=ROOT/'workflows/reference-video/cinematic/public/samsung-film'
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('đ','d')) if c.isalnum())
def prepare():
 for d in ['research','audio','assets','renders','exports','qa','review']:(BATCH/d).mkdir(parents=True,exist_ok=True)
 for d in ['owl','media','evidence','fonts']:(PUB/d).mkdir(parents=True,exist_ok=True)
 save(BATCH/'content.json',dict(title=TITLE,question=QUESTION,thesis=THESIS,scenes=SCENES))
 (BATCH/'script.txt').write_text('\n\n'.join(s['id']+' · '+s['title']+'\n'+s['text'] for s in SCENES),encoding='utf-8')
 for p in (ROOT/'workflows/reference-video/cinematic/src/assets/mascot-owl/sprites').glob('[0-9][0-9]-*.png'):shutil.copy2(p,PUB/'owl'/p.name)
 fonts=ROOT/'workflows/reference-video/cinematic/src/assets/ova-brand-20261123/fonts'
 for p in fonts.rglob('*.ttf'):
  if p.name in ['Baloo2-Bold.ttf','Baloo2-ExtraBold.ttf','Montserrat-Black.ttf']:shutil.copy2(p,PUB/'fonts'/p.name)
 for p in (ROOT/'workflows/reference-video/cinematic/src/economy-story/fonts').glob('*.ttf'):shutil.copy2(p,PUB/'fonts'/p.name)
 save(BATCH/'editorial-map.json',dict(title=TITLE,centralQuestion=QUESTION,thesis=THESIS,units=[dict(id=s['id'],text=s['text'],chapter=s['chapter'],visualMechanism=s['actions']) for s in SCENES],review=dict(status='review_pending',method='full_script_read',notes='Requires independent fact/editorial review before new full narration.')))
 titles=['Samsung kiếm tiền thế nào? Vì sao 3 tháng lãi hơn cả một năm?','Samsung: Cỗ máy lợi nhuận phía sau chiếc điện thoại','Vì sao một quý của Samsung vượt cả năm trước?','Samsung kiếm lãi lớn từ đâu trong cơn sốt AI?','Đi qua quầy điện thoại, tìm động cơ lợi nhuận Samsung']
 save(BATCH/'packaging-options.json',dict(titles=[dict(title=t,thumbnail=['SAMSUNG KIẾM TIỀN','TỪ ĐÂU?'] if i%2 else ['3 THÁNG','VƯỢT CẢ NĂM']) for i,t in enumerate(titles)],hooks=[SCENES[0]['text'],'Bạn thấy điện thoại Samsung mỗi ngày. Nhưng khoản lãi lớn trong quý này lại dẫn mình tới xưởng linh kiện phía sau.','Một quý vượt cả năm trước: muốn hiểu Samsung, mình phải xem thứ gì đã đổi trong giá bán, chi phí và sản phẩm.'],metaphor='Quầy bán hàng phía trước, xưởng linh kiện phía sau',status='Production selection by agent under full-film authorization; not user aesthetic approval.'))
 print('PREPARED',len(SCENES),sum(len(s['text'].split()) for s in SCENES),flush=True)
def speak():
 from vieneu import Vieneu
 import soundfile as sf
 assert json.loads((BATCH/'editorial-map.json').read_text(encoding='utf-8'))['review']['status']=='accepted'
 profile=ROOT/'audio/voice-clones/ova6/voice-preset.json';v=json.loads(profile.read_text(encoding='utf-8'))['preset']
 voice={'speaker_emb':np.asarray(v['speaker_emb'],np.float32),'codes':np.asarray(v['codes'],np.int64)}
 tts=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
 for s in SCENES:
  text=s['text']
  for a,b in [('Samsung Electronics','Sam-sung Ê-léc-trô-ních'),('Samsung','Sam-sung'),('Harman','Ha-man'),('HBM','hát bê em'),('DRAM','đi ram'),('NAND','nan'),('SSD','ét ét đi'),('DS','đi ét')]:text=text.replace(a,b)
  key=hashlib.sha256((text+sha(profile)+'samsung-42').encode()).hexdigest();p=BATCH/'audio'/f"{s['id']}.wav";receipt=p.with_suffix('.json')
  if p.exists():
   assert receipt.exists() and json.loads(receipt.read_text(encoding='utf-8'))['requestSHA256']==key,'Changed take: preserve original';print('CACHED',s['id'],flush=True);continue
  tick=time.perf_counter();a=np.asarray(tts.infer(text,voice=voice,max_chars=160,seed=42));assert a.size and np.isfinite(a).all() and np.max(np.abs(a))>.005
  tts.save(a,str(p));a,sr=sf.read(p)
  save(receipt,dict(id=s['id'],text=text,captionText=s['text'],requestSHA256=key,presetSHA256=sha(profile),sampleRate=sr,durationSeconds=len(a)/sr,sha256=sha(p),wallSeconds=time.perf_counter()-tick,voice='ova6-reference-local',model='VieNeu3.8.5/v3turbo/ONNXfp32',seed=42,timeStretch=False))
  print('SPOKE',s['id'],round(len(a)/sr,2),round(time.perf_counter()-tick,1),flush=True)
def align():
 import vingroup_ova6 as aligner
 aligner.BATCH=BATCH;aligner.align()
def timeline():
 import soundfile as sf
 import difflib
 t=0;segments=[];samples=[];captions=[]
 for s in SCENES:
  p=BATCH/'audio'/f"{s['id']}.wav";a,sr=sf.read(p);assert sr==48000
  durationFrames=math.ceil((len(a)/sr+.18)*30);duration=durationFrames/30
  samples.extend([a,np.zeros(round(duration*sr)-len(a),np.float32)])
  words=s['text'].split();ar=json.loads((BATCH/'audio'/f"{s['id']}-asr.json").read_text(encoding='utf-8'))
  actual=[]
  for w in ar['words']:
   parts=w['text'].strip().split()
   for k,part in enumerate(parts):actual.append((norm(part),w['start']+(w['end']-w['start'])*k/max(1,len(parts))))
  matcher=difflib.SequenceMatcher(None,[norm(w) for w in words],[w[0] for w in actual],autojunk=False);known={}
  for block in matcher.get_matching_blocks():
   for k in range(block.size):known[block.a+k]=actual[block.b+k][1]
  if not known:raise RuntimeError('No ASR matches '+s['id'])
  inds=sorted(known);wordTimes=np.interp(np.arange(len(words)),inds,[known[i] for i in inds]).tolist()
  wordTimes=[min(duration-.15,max(0,v)) for v in wordTimes]
  # Action changes begin at actual sentence starts, chosen in sequence.
  sentenceStarts=[0]+[i+1 for i,w in enumerate(words[:-1]) if re.search(r'[.!?]$',w)]
  picks=[sentenceStarts[min(len(sentenceStarts)-1,round(k*(len(sentenceStarts)-1)/3))] for k in range(4)]
  cues=[dict(time=0 if k==0 else wordTimes[i],phrase=' '.join(words[i:i+7]),action=s['actions'][k],wordIndex=i) for k,i in enumerate(picks)]
  cues=sorted(cues,key=lambda c:c['time'])
  poses=[dict(time=cues[k]['time'],pose=s['poses'][min(k,len(s['poses'])-1)]) for k in range(4)]
  segment={**s,'start':t,'duration':duration,'durationFrames':durationFrames,'cues':cues,'poseCues':poses,'wordTimes':wordTimes,'alignmentSimilarity':ar['tokenSimilarity']}
  segments.append(segment)
  for i in range(0,len(words),11):captions.append(dict(start=t+wordTimes[i],end=t+(wordTimes[min(i+11,len(words)-1)] if i+11<len(words) else duration-.1),text=' '.join(words[i:i+11])))
  t+=duration
 sf.write(BATCH/'audio/narration.wav',np.concatenate(samples),48000,subtype='PCM_16')
 assets=json.loads((BATCH/'assets/media-manifest.json').read_text(encoding='utf-8')) if (BATCH/'assets/media-manifest.json').exists() else {}
 evidence=json.loads((BATCH/'assets/evidence.json').read_text(encoding='utf-8')) if (BATCH/'assets/evidence.json').exists() else {}
 plan=dict(title=TITLE,fps=30,width=1920,height=1080,durationFrames=round(t*30),scenes=segments,assets=assets,evidence=evidence,alignment='ASR matching with neighboring interpolation; not phoneme-verified/direct-listening approval.')
 save(BATCH/'timeline.json',plan);save(PUB/'timeline.json',plan)
 def stamp(v):
  ms=round(v*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
 (BATCH/'exports/Samsung-16x9.srt').write_text('\n\n'.join(f"{i+1}\n{stamp(c['start'])} --> {stamp(max(c['start']+.1,c['end']))}\n{c['text']}" for i,c in enumerate(captions)),encoding='utf-8')
 (BATCH/'loi-phu-de.txt').write_text('\n'.join(s['text'] for s in SCENES),encoding='utf-8')
 (BATCH/'loi-doc.txt').write_text('\n'.join(json.loads((BATCH/'audio'/f"{s['id']}.json").read_text(encoding='utf-8'))['text'] for s in SCENES),encoding='utf-8')
 print('TIMELINE',round(t,3),'seconds',plan['durationFrames'],'frames',flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('stage',choices=['prepare','speak','align','timeline']);globals()[parser.parse_args().stage]()

"""Isolated, resumable r02 production; canonical captions and local OVA narration."""
import argparse, hashlib, json, math, re, shutil, time, wave, difflib
from pathlib import Path
import numpy as np
import vingroup_ova6 as old
from vingroup_upgrade_content import UNITS,TITLE,QUESTION,THESIS,CHAPTERS,tts_text
from editorial_gate import content_hash,validate
ROOT=old.ROOT
BASE=ROOT/'videos/2026-11-23-vingroup-75-ty'
BATCH=BASE/'r02'
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-upgrade'
save,sha,ff=old.save,old.sha,old.ff
FPS=30
SOURCE_LABELS={'expense':'BCTC hợp nhất soát xét 6T2025 · tr.10 · phép tính bình quân',
 'interest':'BCTC hợp nhất soát xét 6T2025 · thuyết minh 32 · tr.80',
 'cash':'BCTC hợp nhất soát xét 6T2025 · dòng tiền · tr.12–13',
 'capital':'BCTC hợp nhất soát xét 6T2025 · thuyết minh 17 · tr.48',
 'profit':'BCTC hợp nhất soát xét 6T2025 · kết quả kinh doanh · tr.10',
 'support':'BCTC hợp nhất soát xét 6T2025 · thuyết minh 34 · tr.81',
 'financing':'BCTC hợp nhất soát xét 6T2025 · dòng tiền · tr.12–13',
 'balance':'BCTC hợp nhất soát xét 6T2025 · bảng cân đối và thuyết minh',
 'current':'Đối chiếu kỳ mới: BCTC hợp nhất 9T2026 · chưa soát xét',
 'illustration':'MÔ HÌNH MINH HỌA · không phải lịch/dự án cụ thể của Vingroup',
 'mechanism':'Sơ đồ nguyên lý · không truy vết từng giao dịch của Vingroup',
 'scope':'Kỳ phân tích: 01/01–30/06/2025 · số liệu hợp nhất soát xét',
 'summary':'Nguồn và phép tính đầy đủ trong hồ sơ đi kèm · kiểm tra 23/11/2026'}

def prepare():
 for d in ['audio','review','qa','exports','research']:(BATCH/d).mkdir(parents=True,exist_ok=True)
 PUB.mkdir(parents=True,exist_ok=True)
 old.verify_sources()
 save(BATCH/'content.json',{'title':TITLE,'scenes':UNITS})
 (BATCH/'script.txt').write_text('\n\n'.join(s['id']+'\n'+s['text'] for s in UNITS),encoding='utf-8')
 units=[dict(id=s['id'],text=s['text'],phase='hook' if i<2 else 'disclaimer' if i==2 else 'cta' if i==len(UNITS)-1 else 'content') for i,s in enumerate(UNITS)]
 chapters=[]
 for c in range(1,8):
  ss=[s for s in UNITS[3:-1] if s['chapter']==c]
  chapters.append(dict(id=f'c{c}',title=CHAPTERS[c][1],unitIds=[s['id'] for s in ss],question=CHAPTERS[c][1],answer=ss[-1]['text'],mechanism=' → '.join(s['focus'] for s in ss),whyItMatters='Nối chi phí, nguồn lợi nhuận, tiền và lịch nghĩa vụ bằng bằng chứng cùng kỳ.',takeaway=ss[-1]['focus'],evidenceExamples=[dict(kind='primary',detail='Báo cáo hợp nhất soát xét 6T2025; Note34 phân biệt tài trợ ghi nhận với tiền thực thu.',source='../research/claims.json; references/note34-source.png')],emphasis=dict(spokenQuote=ss[-1]['text'],visualFocus=ss[-1]['focus'],purpose='Trả câu hỏi chương rồi mở mắt xích kế tiếp.'),bridge=dict(reason='Kết luận của phần này chưa trả lời nguồn/thời điểm nghĩa vụ ở phần tiếp.',nextQuestion=CHAPTERS[min(c+1,7)][1])))
 doc=dict(schema='reference-video-editorial/1',title=TITLE,centralQuestion=QUESTION,thesis=THESIS,viewerStake='Đọc một tiêu đề lãi/ngày bằng dữ liệu và hiểu nguồn lợi nhuận, nguồn tiền, kỳ hạn.',hookPromise='Dựng phép chia rồi theo dấu tiền qua hai lịch.',exclusions=['Không dự đoán giá cổ phiếu hoặc khả năng thanh toán từ số tổng hợp.','Không sao chép nội dung kênh tham khảo hoặc gán stock là nhà máy của doanh nghiệp.'],units=units,chapters=chapters,payoff=dict(answer=THESIS,unitIds=['u29','u30']))
 review=(BATCH/'review/editorial-independent.md').read_text(encoding='utf-8')
 assert '29/29' in review and '122/122' in review
 doc['review']=dict(status='accepted',method='full_script_read',reviewer=dict(kind='agent',name='Codex editor + independent Sagan review'),checks={k:dict(decision='accepted',observation='Full-script independent review and revision addendum: review/editorial-independent.md; no remaining critical script correction.') for k in ['structure','focus','evidence','progression','payoff','spokenNaturalness']},unresolvedIssues=[],contentSHA256=content_hash(doc))
 save(BATCH/'editorial-map.json',doc);result=validate(doc);save(BATCH/'review/editorial-check.json',result)
 if not result['readyForNewNarration']:raise RuntimeError(result)
 brand=ROOT/'workflows/reference-video/cinematic/src/assets/ova-brand-20261123'
 shutil.copytree(brand,PUB/'brand',dirs_exist_ok=True)
 for p in (ROOT/'workflows/reference-video/cinematic/src/economy-story/fonts').glob('*.ttf'):shutil.copy2(p,PUB/p.name)
 (PUB/'media').mkdir(exist_ok=True)
 manifest=json.loads((BATCH/'assets/manifest.json').read_text(encoding='utf-8'))
 for a in manifest['assets']:
  p=BATCH/'assets'/a['derivativePath'];shutil.copy2(p,PUB/'media'/p.name)
 from PIL import Image
 # Reproduce all logo-free public derivatives from the retained batch recipes.
 photoRecipes=BATCH/'assets/logo-free-photo-crops.json'
 if photoRecipes.exists():
  for item in json.loads(photoRecipes.read_text(encoding='utf-8')):
   p=ROOT/Path(item['source']);out=ROOT/Path(item['derivative'])
   if not out.exists():Image.open(p).crop(tuple(item['cropPixels'])).save(out,quality=96)
   shutil.copy2(out,PUB/'media'/out.name)
 videoMap=BATCH/'assets/logo-free-video-map.json'
 if videoMap.exists():
  for name in json.loads(videoMap.read_text(encoding='utf-8'))['replacements'].values():
   shutil.copy2(BATCH/'assets/derivatives'/name,PUB/'media'/name)
 for name in ['expense','paid','cfo']:
  for suffix in ['.png','-page.png']:
   p=old.PUB/(name+suffix)
   if p.exists():shutil.copy2(p,PUB/p.name)
 p=BATCH/'references/note34-source.png'
 if p.exists():
  shutil.copy2(p,PUB/'support-page.png');im=Image.open(p);w,h=im.size
  im.crop((int(.14*w),int(.125*h),int(.91*w),int(.465*h))).save(PUB/'support.png')
 print('PREPARED',len(UNITS),sum(len(s['text'].split()) for s in UNITS),flush=True)

def speak():
 from vieneu import Vieneu
 import soundfile as sf
 doc=json.loads((BATCH/'editorial-map.json').read_text(encoding='utf-8'))
 assert validate(doc)['readyForNewNarration']
 profile=json.loads((old.VOICE/'voice-preset.json').read_text(encoding='utf-8'))
 voice={'speaker_emb':np.asarray(profile['preset']['speaker_emb'],np.float32),'codes':np.asarray(profile['preset']['codes'],np.int64)}
 tts=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
 started=time.perf_counter()
 for s in UNITS:
  seed=77 if s['id']=='u21' else 42
  maxChars=110 if s['id']=='u21' else 160
  text=tts_text(s['text']);key=hashlib.sha256((text+sha(old.VOICE/'voice-preset.json')+f'fp32-seed{seed}').encode()).hexdigest()
  p=BATCH/'audio'/f"{s['id']}.wav";receipt=p.with_suffix('.json')
  if receipt.exists() and p.exists() and json.loads(receipt.read_text())['requestSHA256']==key:print('CACHED',s['id'],flush=True);continue
  if p.exists():raise RuntimeError('Preserve old changed take '+str(p))
  tick=time.perf_counter();a=np.asarray(tts.infer(text,voice=voice,max_chars=maxChars,seed=seed));assert a.size and np.isfinite(a).all() and np.max(np.abs(a))>.005
  tts.save(a,str(p));data,sr=sf.read(p)
  save(receipt,dict(id=s['id'],captionText=s['text'],text=text,requestSHA256=key,presetSHA256=sha(old.VOICE/'voice-preset.json'),sampleRate=sr,durationSeconds=len(data)/sr,sha256=sha(p),wallSeconds=time.perf_counter()-tick,voice='ova6-reference-local',model='VieNeu3.8.5/v3turbo/ONNXfp32',seed=seed,maxChars=maxChars,timeStretch=False))
  print('SPOKE',s['id'],round(len(data)/sr,2),'s',flush=True)
 save(BATCH/'audio/synthesis.json',dict(wallSeconds=time.perf_counter()-started,paidApiCalls=0,voice='ova6-reference-local'))

def align():
 old.BATCH=BATCH;old.align()

def timeline():
 manifest=json.loads((BATCH/'assets/manifest.json').read_text(encoding='utf-8'))
 assets={a['id']:a for a in manifest['assets']}
 # Disjoint derivative intervals; stock is never asserted to show this company.
 placement={
 'u01':[('vingroup-times-city',0,3),('pexels-14059249',0,6)],
 'u02':[('vingroup-times-city',0,3)],
 'u07':[('pexels-8731467',0,8)],
 'u08':[('pexels-7646681',0,8.4333333333)],
 'u09':[('pexels-8731467',8,4)],
 'u10':[('pexels-14059249',6,6),('pexels-9991145',0,6)],
 'u11':[('vinhomes-central-park',0,5)],
 'u13':[('vinfast-vfe34',0,6)],
 'u14':[('vinfast-vf8',0,3)],
 'u16':[('pexels-8731467-s012-024',0,6)],
 'u18':[('pexels-9991145',6,6)],
 'u19':[],
 'u20':[('pexels-14059249-s012-024',0,12)],
 'u21':[('pexels-8731467-s012-024',6,6)],
 'u22':[],
 'u24':[('vinfast-vf8',0,4)],
 'u25':[('pexels-13761469',0,11.4666666666)],
 'u29':[('pexels-3450024',0,10.7)],
 'u31':[('pexels-14335821',0,12)]}
 # New stock IDs can be adopted deterministically by actual subject, never USD notes.
 extra=[a for a in assets.values() if a['kind']=='video' and a['id'] not in {'pexels-7735858','pexels-7735858-s012-024','pexels-6450803','pexels-5240899','pexels-4468754'} and not any(a['id']==v[0] for pp in placement.values() for v in pp)]
 # The close hotel crops were too soft and risked residual signage; use only the
 # additional construction process. Two-clocks mechanisms carry the other units.
 for a in extra:
  if a['id']=='construction-process-disjoint-12s':placement['u30']=[(a['id'],0,a['selectedInterval']['derivativeDurationSeconds'])]
 cursor=0;scenes=[];audio=[];used=[];asrReport=[]
 for u in UNITS:
  p=BATCH/'audio'/f"{u['id']}.wav";r=json.loads(p.with_suffix('.json').read_text(encoding='utf-8'))
  duration=math.ceil((r['durationSeconds']+.35)*FPS)/FPS;start=cursor/FPS
  ar=json.loads((BATCH/'audio'/f"{u['id']}-asr.json").read_text(encoding='utf-8'))
  ww=old.expanded_asr_words(ar['words']);expected=u['text'].split();normal=[old.normalize(x) for x in expected]
  mapping=difflib.SequenceMatcher(None,normal,[old.normalize(w['text']) for w in ww],autojunk=False)
  anchors=[(a+k,ww[b+k]['start']) for a,b,n in mapping.get_matching_blocks() for k in range(n)]
  def at(i):
   return float(np.interp(i,[x[0] for x in anchors],[x[1] for x in anchors])) if anchors else r['durationSeconds']*i/len(expected)
  # Caption phrase boundaries follow words. Character time within a phrase is not phoneme verification.
  chunks=[];begin=0;cur=[]
  for i,word in enumerate(expected):
   cur.append(word)
   if len(' '.join(cur))>72 or (len(cur)>=4 and re.search(r'[.!?;:]$',word)) or i==len(expected)-1:
    chunks.append((begin,i+1,' '.join(cur)));begin=i+1;cur=[]
  captions=[]
  for i,(a,b,text) in enumerate(chunks):
   st=max(0,at(a));end=at(chunks[i+1][0]) if i+1<len(chunks) else r['durationSeconds']
   if end<=st+.1:end=min(r['durationSeconds'],st+.4)
   captions.append(dict(start=round(start+st,3),end=round(start+end,3),text=text))
  cues=[]
  for phrase in u['cues']:
   target=[old.normalize(x) for x in phrase.split()]
   ix=next((i for i in range(len(normal)) if normal[i:i+len(target)]==target),None)
   if ix is None:raise ValueError('Stale cue '+u['id']+' '+phrase)
   cues.append(dict(time=round(start+at(ix),3),text=phrase))
  shots=[];local=0
  for aid,sourceStart,wanted in placement.get(u['id'],[]):
   a=assets[aid];d=min(wanted,duration-local)
   if d<.3:continue
   assert a['inspection']['reviewed']
   if a['kind']=='video':
    assert sourceStart+d<=a['selectedInterval']['derivativeDurationSeconds']+.04
    used.append(dict(id=aid,start=sourceStart,end=sourceStart+d,unit=u['id'],timelineStart=start+local,duration=d))
   src='vingroup-upgrade/media/'+Path(a['derivativePath']).name
   if aid in ['vinfast-vfe34','vinfast-vf8']:src=f'vingroup-upgrade/media/{aid}-logo-free-detail.jpg'
   if aid=='vingroup-times-city':src='vingroup-upgrade/media/vingroup-times-city-logo-free-architecture.jpg'
   logoMap=BATCH/'assets/logo-free-video-map.json'
   if logoMap.exists():
    replacements=json.loads(logoMap.read_text(encoding='utf-8'))
    replacements=replacements.get('replacements',replacements) if isinstance(replacements,dict) else {x['originalFilename']:x['newFilename'] for x in replacements}
    file=Path(a['derivativePath']).name
    if file in replacements:
     value=replacements[file];src='vingroup-upgrade/media/'+(value['newFilename'] if isinstance(value,dict) else value)
   shots.append(dict(start=start+local,duration=d,kind='video' if a['kind']=='video' else 'image',src=src,startFrom=sourceStart,label='TƯ LIỆU MINH HỌA • '+('Pexels' if a['kind']=='video' else a.get('creator','Wikimedia Commons')),illustrative=a['kind']=='video',assetId=aid))
   local+=d
  if local<duration:shots.append(dict(start=start+local,duration=duration-local,kind='graphic',src='',label='',illustrative=False))
  scenes.append(dict(u,start=start,duration=duration,shots=shots,captions=captions,cues=cues,sourceKey=u['source'],source=SOURCE_LABELS[u['source']]))
  if u['id']=='u02':scenes[-1]['visual']='two-clocks'
  audio.append((start,p));cursor+=round(duration*FPS)
  asrReport.append(dict(id=u['id'],ratio=ar['tokenSimilarity'],captionPhraseCount=len(captions),matchedTokens=sum(n for a,b,n in mapping.get_matching_blocks()),expectedTokens=len(normal),scope='ASR diagnostic and neighbor interpolation, not direct listening/phoneme verification'))
 assert cursor/FPS<600
 for i,a in enumerate(used):
  for b in used[i+1:]:
   if a['id']==b['id']:assert a['end']<=b['start']+.001 or b['end']<=a['start']+.001
 moving=sum(x['duration'] for x in used);photos=sum(x['duration'] for s in scenes for x in s['shots'] if x['kind']=='image')
 plan=dict(fps=FPS,durationFrames=cursor,title=TITLE,scenes=scenes,chapters=CHAPTERS)
 save(BATCH/'timeline.json',plan);save(PUB/'timeline.json',plan)
 save(BATCH/'qa/media-coverage.json',dict(durationSeconds=cursor/FPS,movingSeconds=moving,movingPercent=100*moving/(cursor/FPS),photographSeconds=photos,photographPercent=100*photos/(cursor/FPS),uniqueVideoIntervals=used,excluded=['USD banknote stock: incorrect currency context','6450803 duplicate factory setup','HaiVan ambiguous distant earthworks','VF6 intrinsic photographer watermark'],continuousViewing=False))
 save(BATCH/'review/caption-alignment.json',asrReport)
 def stamp(t):
  ms=round(t*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);sec,ms=divmod(ms,1000)
  return f'{h:02}:{m:02}:{sec:02},{ms:03}'
 captions=[c for s in scenes for c in s['captions']]
 (BATCH/'exports/Vingroup-r02-phu-de.srt').write_text('\n\n'.join(f"{i+1}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}" for i,c in enumerate(captions))+'\n',encoding='utf-8-sig')
 full=np.zeros(round(cursor/FPS*48000),np.float32)
 for st,p in audio:
  with wave.open(str(p)) as w:
   assert w.getframerate()==48000 and w.getnchannels()==1 and w.getsampwidth()==2
   a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
  k=round(st*48000);full[k:k+len(a)]+=a
 with wave.open(str(BATCH/'audio/narration-raw.wav'),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(full,-1,1)*32767).astype(np.int16).tobytes())
 ff('-i',BATCH/'audio/narration-raw.wav','-af','loudnorm=I=-16:TP=-4.5:LRA=9','-ar','48000','-ac','1',BATCH/'audio/narration.wav')
 print('TIMELINE',cursor/FPS,'seconds MOVING',moving,round(100*moving/(cursor/FPS),1),'%',flush=True)

def mix():
 # Reuse documented licensed stems and mix implementation against a new isolated timeline.
 manifest=json.loads((BASE/'audio/asset-manifest.json').read_text(encoding='utf-8'))
 for a in manifest['assets']:
  p=BASE/a['batch_relative_path'];dest=BATCH/a['batch_relative_path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
 save(BATCH/'audio/asset-manifest.json',manifest)
 original=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'))
 adapted=dict(original,scenes=[dict(s,fromFrame=round(s['start']*FPS),kind=s['visual'],cues=[dict(seconds=c['time']-s['start']) for c in s['cues']]) for s in original['scenes']])
 save(BATCH/'timeline.json',adapted);old.BATCH=BATCH
 try:old.mix()
 finally:save(BATCH/'timeline.json',original)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('phase');a=p.parse_args();globals()[a.phase]()

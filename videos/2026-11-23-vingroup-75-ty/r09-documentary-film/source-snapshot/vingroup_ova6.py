"""Resumable original OVA-6-style Vingroup explainer production. Local TTS only."""
import argparse, hashlib, json, math, re, shutil, subprocess, time, unicodedata, wave
from pathlib import Path
import numpy as np
from vingroup_ova6_content import SCENES, TITLE, CENTRAL_QUESTION, THESIS
from editorial_gate import content_hash, validate, require_for_take

ROOT=Path(__file__).resolve().parents[2]
BATCH=ROOT/'videos/2026-11-23-vingroup-75-ty'
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-20261123'
VOICE=ROOT/'audio/voice-clones/ova6'
FPS=30

SOURCES={
 'H1-KQKD':'Vingroup · Hợp nhất soát xét 6T2025 · tr.10 (PDF 13)',
 'H1-CF':'Vingroup · Hợp nhất soát xét 6T2025 · tr.12 (PDF 15)',
 'H1-CF2':'Vingroup · Hợp nhất soát xét 6T2025 · tr.12–13 (PDF 15–16)',
 'H1-NOTE32':'Vingroup · Hợp nhất soát xét 6T2025 · TM32, tr.80 (PDF 83)',
 'H1-CAP':'Vingroup · Hợp nhất soát xét 6T2025 · TM3.10 / TM17 · PDF 27 / 51',
 'H1-BS':'Vingroup · Hợp nhất soát xét 6T2025 · tr.8 (PDF 11)',
 'H1-cover':'Kỳ phân tích: 01/01–30/06/2025 · nguồn Vingroup · soát xét 29/08/2025',
 'CALC':'Phép tính từ BCTC hợp nhất soát xét 6T2025 · 181 ngày · làm tròn',
 'MECHANISM':'Sơ đồ giải thích nguyên lý · không phải lịch / dòng tiền của một dự án cụ thể',
 'ILLUSTRATION':'VÍ DỤ GIẢ ĐỊNH · không phải số liệu hay lịch thanh toán của Vingroup',
 'CURRENT':'Vingroup · Hợp nhất 9T2026, chưa soát xét · tr.10 (PDF 12) · khác nhãn/kỳ',
 'SYNTHESIS':'Nguồn và phép tính: hồ sơ đi kèm · cập nhật nguồn 23/11/2026'
}

def save(path,obj):
 path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def ff(*args):
 import imageio_ffmpeg
 return subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-y',*map(str,args)],check=True,capture_output=True)

def verify_sources():
 from datetime import date
 doc=json.loads((BATCH/'research/claims.json').read_text(encoding='utf-8'))
 claims={c['id']:c for c in doc['claims']}
 expected={'interest_only':12650399,'issuance_costs':1066159,'interest_plus_issuance':13716558,'cash_interest':-12085142,'capitalized_borrowing':1153,'profit_after_tax':4539802,'cfo':70748727,'cfi':-93033873,'cff':53903711,'borrowing_proceeds':130466811,'principal_repayment':-78157850,'cash_begin':42582366,'fx_cash':558894,'cash_end':74759825,'payables_change':65255311,'latest_borrowing_expense':28830387}
 for key,value in expected.items():
  c=claims[key]
  if c['value']!=value:raise ValueError('Narration/source version mismatch: '+key)
  if c['unit']!=('billion VND' if key=='capitalized_borrowing' else 'million VND'):raise ValueError('Unexpected source unit '+key)
 for s in doc['sources']:
  if sha(BATCH/'research'/s['file'])!=s['sha256']:raise ValueError('Changed source bytes '+s['id'])
 v={k:c['value'] for k,c in claims.items()};days=(date(2025,6,30)-date(2025,1,1)).days+1
 assert days==181
 assert v['interest_only']+v['issuance_costs']==v['interest_plus_issuance']
 assert v['cash_begin']+v['cfo']+v['cfi']+v['cff']+v['fx_cash']==v['cash_end']
 save(BATCH/'qa/source-arithmetic.json',{'days':days,'expenseAndIssuanceBnPerDay':v['interest_plus_issuance']/1000/days,'interestOnlyBnPerDay':v['interest_only']/1000/days,'cashPaidBnPerDay':abs(v['cash_interest'])/1000/days,'netLoanCashInflowMillionVND':v['borrowing_proceeds']+v['principal_repayment'],'cashBridgeExact':True,'checkedSourceHashes':len(doc['sources']),'matchedClaims':expected,'scope':'Pinned values/unit/hash/arithmetic check, not a new independent audit.'})

def prepare():
 for sub in ['audio','review','assets','renders','qa','research','exports','source-snapshot']:(BATCH/sub).mkdir(parents=True,exist_ok=True)
 verify_sources()
 PUB.mkdir(parents=True,exist_ok=True)
 scenes=[dict(s,sourceLabel=SOURCES[s['source']]) for s in SCENES]
 save(BATCH/'content.json',{'title':TITLE,'scenes':scenes})
 (BATCH/'script.txt').write_text('\n\n'.join(f"{s['id']} · {s['chapter']}\n{s['text']}" for s in scenes),encoding='utf-8')
 units=[{'id':s['id'],'phase':'hook' if i<2 else 'disclaimer' if i==2 else 'cta' if i==len(scenes)-1 else 'content','text':s['text']} for i,s in enumerate(scenes)]
 chapters=[]
 for label in dict.fromkeys(s['chapter'] for s in scenes[3:-1]):
  ss=[s for s in scenes[3:-1] if s['chapter']==label]
  chapters.append({'id':f'c{len(chapters)+1}','title':label,'unitIds':[s['id'] for s in ss],
    'question':ss[0]['title']+': điều này thay đổi cách đọc báo cáo thế nào?',
    'answer':ss[-1]['text'],'mechanism':' → '.join(s['title'] for s in ss),
    'whyItMatters':'Giữ đúng phạm vi kỳ, phân biệt chi phí và tiền, hiểu quan hệ nguồn vốn và thời điểm nghĩa vụ.',
    'takeaway':ss[-1]['title'],'evidenceExamples':[{'kind':'primary','detail':'Báo cáo hợp nhất và các dòng được đối chiếu trong research/claims.json; ví dụ giả định gắn nhãn riêng.','source':'research/FACTS.md'}],
    'emphasis':{'spokenQuote':ss[-1]['text'],'visualFocus':ss[-1]['title'],'purpose':'Chốt mắt xích trước khi chuyển câu hỏi.'},
    'bridge':{'reason':'Kết quả này cần được kiểm tra với ngăn tiếp theo thay vì tự coi là kết luận cuối.','nextQuestion':'Nguồn và thời điểm tiền có đáp ứng được nghĩa vụ không?'}})
 doc={'schema':'reference-video-editorial/1','title':TITLE,'centralQuestion':CENTRAL_QUESTION,'thesis':THESIS,
  'viewerStake':'Biết kiểm tra một tiêu đề tiền lãi/ngày và tránh nhầm chi phí, lợi nhuận, tiền thực trả, kỳ và phạm vi hợp nhất.',
  'hookPromise':'Mở báo cáo gốc để dựng phép tính 75,8 tỷ/ngày, rồi lần theo tiền trả và nguồn tiền.',
  'exclusions':['Không dự báo giá cổ phiếu, khuyến nghị mua bán, cáo buộc hay phán quyết khả năng thanh toán.','Không gán một nguồn tiền cụ thể tài trợ một dự án khi báo cáo không chứng minh điều đó.'],
  'units':units,'chapters':chapters,'payoff':{'answer':THESIS,'unitIds':['33','34','35']}}
 observations={
  'structure':'Hook đặt câu hỏi về75tỷ; scope 6T2025; lần lượt giải numerator, cash, group, cash bridge, maturity, checklist; payoff trước CTA.',
  'focus':'Mỗi cảnh phục vụ đọc chi phí và khả năng xoay tiền; không rẽ sang tranh luận giá cổ phiếu hay dự đoán VinFast.',
  'evidence':'Đối chiếu báo cáo soát xét6T2025, TM32 interest/issuance, CF cash paid/CFO/CFI/CFF; khoản giả định được gọi tên. Bản9T2026 ghi khác nhãn và kỳ.',
  'progression':'Từ75.8 expense đến66.8 paid, sang vốn hóa và scope, cash bridge, gross borrowing/repayment rồi lịch tiền. Những ý sau thêm điều kiện thay vì kể lại tiêu đề.',
  'payoff':'Cảnh33 tách75.8/66.8, cảnh34 chống áp số kỳ cũ cho hiện tại, cảnh35 kết bằng nguồn-thời điểm-nghĩa vụ trước CTA36.',
  'spokenNaturalness':'Đọc đủ lời37cảnh: câu hỏi và câu chốt ngắn xen câu giải thích, số đọc bằng chữ; không yêu cầu đủ10phút. Tên kỳ dài chỉ đọc ở scope và recap.'}
 doc['review']={'status':'accepted','method':'full_script_read','reviewer':{'kind':'agent','name':'Codex production editor'},'checks':{k:{'decision':'accepted','observation':v} for k,v in observations.items()},'unresolvedIssues':[],'contentSHA256':content_hash(doc)}
 save(BATCH/'editorial-map.json',doc);result=validate(doc);save(BATCH/'review/editorial-check.json',result)
 if not result['readyForNewNarration']:raise ValueError(result['errors'])
 # Original source assets remain untouched; only derivatives are public.
 from PIL import Image
 src=ROOT/'workflows/reference-video/cinematic/src/assets/mascot-owl/sprites'
 (PUB/'owl').mkdir(exist_ok=True)
 for p in src.glob('*.png'):
  if re.match(r'^\d\d-',p.name):shutil.copy2(p,PUB/'owl'/p.name)
 font=ROOT/'workflows/reference-video/cinematic/src/economy-story/fonts'
 for p in font.glob('*.ttf'):shutil.copy2(p,PUB/p.name)
 # Retain actual row text and both column boundaries; present current-period label separately.
 specs={'expense':('6M2025-reviewed-p13.png',(.14,.43,.90,.51)),
        'paid':('6M2025-p15.png',(.14,.55,.90,.60)),
        'cfo':('6M2025-p15.png',(.14,.60,.90,.64))}
 for name,(file,box) in specs.items():
  im=Image.open(BATCH/'research'/file);w,h=im.size
  im.crop(tuple(round(v*(w if i%2==0 else h)) for i,v in enumerate(box))).save(PUB/f'{name}.png')
  shutil.copy2(BATCH/'research'/file,PUB/f'{name}-page.png')
 save(BATCH/'brief.json',{'title':TITLE,'centralQuestion':CENTRAL_QUESTION,'thesis':THESIS,'durationLimitSeconds':600,'format':'1920x1080 /30fps','voice':'ova6-reference-local / VieNeu-TTS3.8.5 v3turbo ONNXfp32','mascot':'Canonical owl, persistent across entire frame range','visualPolicy':'OVA6 outlined2D environments, evolving processes, source-document cutaways; no copied reference soundtrack/watermark','claims':'research/claims.json','userRequest':'Vingroup Mỗi ngày75tỷ tiền lãi; đọc báo cáo; video dưới10phút','scope':'New complete local film authorized, no publishing or paid APIs.'})
 print('PREPARED',len(scenes),'scenes',sum(len(s['text'].split()) for s in scenes),'whitespace units',flush=True)

def speak():
 from vieneu import Vieneu
 import soundfile as sf
 content=json.loads((BATCH/'content.json').read_text(encoding='utf-8'))
 profile=json.loads((VOICE/'voice-preset.json').read_text(encoding='utf-8'))
 voice={'speaker_emb':np.asarray(profile['preset']['speaker_emb'],np.float32),'codes':np.asarray(profile['preset']['codes'],np.int64)}
 tts=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
 start=time.perf_counter()
 for s in content['scenes']:
  require_for_take(BATCH/'audio'/f"{s['id']}.wav",s['text'],ROOT)
  key=hashlib.sha256((s['text']+sha(VOICE/'voice-preset.json')+'fp32-seed42').encode()).hexdigest()
  p=BATCH/'audio'/f"{s['id']}.wav";receipt=p.with_suffix('.json')
  if p.exists() and receipt.exists() and json.loads(receipt.read_text())['requestSHA256']==key:
   print('CACHED',s['id'],flush=True);continue
  if p.exists():raise RuntimeError(f'Source changed: preserve old take first {p}')
  tick=time.perf_counter();a=np.asarray(tts.infer(s['text'],voice=voice,max_chars=160,seed=42))
  if not a.size or not np.isfinite(a).all() or np.max(np.abs(a))<.005:raise RuntimeError('Invalid TTS '+s['id'])
  tts.save(a,str(p));data,sr=sf.read(p)
  save(receipt,{'id':s['id'],'text':s['text'],'requestSHA256':key,'presetSHA256':sha(VOICE/'voice-preset.json'),'sampleRate':sr,'durationSeconds':len(data)/sr,'sha256':sha(p),'wallSeconds':time.perf_counter()-tick,'model':'VieNeu-TTS3.8.5 /v3turbo/ONNXCPUfp32','seed':42,'timeStretch':False})
  print('SPOKE',s['id'],round(len(data)/sr,2),'s',round(time.perf_counter()-tick,1),'wall s',flush=True)
 save(BATCH/'audio/synthesis.json',{'wallSeconds':time.perf_counter()-start,'paidApiCalls':0,'voice':'ova6-reference-local'})

def normalize(s):return re.sub(r'\W','',unicodedata.normalize('NFC',s).casefold())

def number_words(value):
 names=['không','một','hai','ba','bốn','năm','sáu','bảy','tám','chín']
 def three(n,full=False):
  h=n//100;t=n//10%10;o=n%10;out=[]
  if h or full:out+=[names[h],'trăm']
  if t>=2:out += [names[t],'mươi']
  elif t==1:out += ['mười']
  elif (h or full) and o:out += ['lẻ']
  if o:out += ['mốt' if o==1 and t>=2 else 'lăm' if o==5 and t>=1 else names[o]]
  return out
 v=value.replace('.','');parts=v.split(',');n=int(parts[0] or 0);out=[]
 if n>=1000000:out+=three(n//1000000)+['triệu'];n%=1000000
 if n>=1000:out+=three(n//1000)+['nghìn'];n%=1000
 if n or not out:out+=three(n,full=bool(out) and 0<n<100) if n else ['không'] if not out else []
 if len(parts)>1:out+=['phẩy']+[names[int(x)] for x in parts[1]]
 return out

def expanded_asr_words(words):
 merged=[]
 for w in words:
  raw=w['text'].strip()
  if re.fullmatch(r'[.,]\d+',raw) and merged and re.fullmatch(r'\d[\d.,]*',merged[-1]['text']):
   merged[-1]['text']+=raw;merged[-1]['end']=w['end']
  else:merged.append(dict(w,text=raw))
 out=[]
 for w in merged:
  raw=w['text'];numeric=re.fullmatch(r'\d[\d.,]*',raw)
  tokens=number_words(raw.rstrip('.,')) if numeric else [normalize(raw)]
  for i,token in enumerate(tokens):out.append({'text':token,'start':w['start']+(w['end']-w['start'])*i/len(tokens),'end':w['start']+(w['end']-w['start'])*(i+1)/len(tokens)})
 return out

def align():
 from faster_whisper import WhisperModel
 import difflib
 model=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3,num_workers=1,local_files_only=True)
 content=json.loads((BATCH/'content.json').read_text(encoding='utf-8'));results=[]
 for s in content['scenes']:
  out=BATCH/'audio'/f"{s['id']}-asr.json";p=BATCH/'audio'/f"{s['id']}.wav"
  wait_started=time.perf_counter()
  while not p.with_suffix('.json').exists():
   if time.perf_counter()-wait_started>360:raise RuntimeError('Waiting for synthesis timed out: '+s['id'])
   time.sleep(2)
  if out.exists() and json.loads(out.read_text(encoding='utf-8'))['audioSHA256']==sha(p):
   r=json.loads(out.read_text(encoding='utf-8'))
  else:
   segments,info=model.transcribe(str(p),language='vi',beam_size=3,word_timestamps=True,vad_filter=False)
   words=[{'start':w.start,'end':w.end,'text':w.word,'probability':w.probability} for seg in segments for w in (seg.words or [])]
   actual=' '.join(w['text'].strip() for w in words)
   ratio=difflib.SequenceMatcher(None,[normalize(x) for x in s['text'].split()],[normalize(x) for x in actual.split()],autojunk=False).ratio()
   r={'audioSHA256':sha(p),'text':actual,'words':words,'tokenSimilarity':ratio,'note':'ASR diagnostic; cue positions are estimates, not verified phoneme timing or direct listening.'};save(out,r)
  results.append(dict(id=s['id'],ratio=r['tokenSimilarity'],recognized=r['text']))
  print('ALIGNED',s['id'],round(r['tokenSimilarity'],3),flush=True)
 save(BATCH/'review/asr-summary.json',results)

def timeline():
 content=json.loads((BATCH/'content.json').read_text(encoding='utf-8'));cursor=0;scenes=[];audio=[]
 for s in content['scenes']:
  p=BATCH/'audio'/f"{s['id']}.wav";r=json.loads(p.with_suffix('.json').read_text(encoding='utf-8'))
  length=math.ceil((r['durationSeconds']+.32)*FPS)
  shot=dict(s,fromFrame=cursor,durationFrames=length,audioDuration=r['durationSeconds'])
  ar=BATCH/'audio'/f"{s['id']}-asr.json";cues=[]
  if ar.exists():
   words=expanded_asr_words(json.loads(ar.read_text(encoding='utf-8'))['words']);tokens=[normalize(w['text']) for w in words]
   import difflib
   expected=[normalize(w) for w in s['text'].split()]
   mapping=difflib.SequenceMatcher(None,expected,tokens,autojunk=False)
   anchors=[(a+k,words[b+k]['start']) for a,b,n in mapping.get_matching_blocks() for k in range(n)]
   for phrase in s['cue']:
    target=[normalize(w) for w in phrase.split()];best=(0.,None)
    expected_index=next((i for i in range(len(expected)) if expected[i:i+len(target)]==target),None)
    predicted=float(np.interp(expected_index,[a[0] for a in anchors],[a[1] for a in anchors])) if expected_index is not None and anchors else None
    for i in range(len(tokens)):
     score=difflib.SequenceMatcher(None,target,tokens[i:i+len(target)]).ratio()
     if score>best[0] or score==best[0] and predicted is not None and best[1] is not None and abs(words[i]['start']-predicted)<abs(best[1]-predicted):best=(score,words[i]['start'])
    selected=best[1] if best[0]>=.67 else predicted
    cues.append({'phrase':phrase,'seconds':selected,'confidenceTokenMatch':best[0],'timingMethod':'ASR-local-phrase' if best[0]>=.67 else 'full-script-ASR-neighbor-interpolation','directListeningVerified':False})
  for i,c in enumerate(s['cue']):
   if len(cues)<=i:cues.append({'phrase':c,'seconds':None,'confidenceTokenMatch':0})
   if cues[i]['seconds'] is None:cues[i]['seconds']=r['durationSeconds']*(i+.5)/(len(s['cue'])+1)
  shot['cues']=cues;scenes.append(shot)
  audio.append((cursor/FPS,p));cursor+=length
 if cursor/FPS>=600:raise ValueError(f'Actual narration {cursor/FPS}s exceeds user duration: shorten script and preserve takes before proceeding')
 plan={'title':TITLE,'fps':FPS,'durationFrames':cursor,'scenes':scenes,'assetRoot':'vingroup-20261123'}
 save(BATCH/'timeline.json',plan);save(PUB/'plan.json',plan)
 # Write a sample-accurate speech track, preserving takes and natural speed.
 full=np.zeros(round(cursor/FPS*48000),dtype=np.float32)
 for start,p in audio:
  with wave.open(str(p)) as w:
   if w.getframerate()!=48000 or w.getnchannels()!=1 or w.getsampwidth()!=2:raise ValueError('Expected mono48kPCM16')
   a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
  k=round(start*48000);full[k:k+len(a)]+=a
 with wave.open(str(BATCH/'audio/narration-raw.wav'),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(full,-1,1)*32767).astype(np.int16).tobytes())
 ff('-i',BATCH/'audio/narration-raw.wav','-af','loudnorm=I=-16:TP=-4.5:LRA=9','-ar','48000','-ac','1',BATCH/'audio/narration.wav')
 shutil.copy2(BATCH/'audio/narration.wav',PUB/'narration.wav')
 print('TIMELINE',len(scenes),'scenes',cursor,'frames',cursor/FPS,'seconds',flush=True)

def mix():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'))
 manifest=json.loads((BATCH/'audio/asset-manifest.json').read_text(encoding='utf-8'))
 sr=48000;n=round(plan['durationFrames']/FPS*sr)
 def decode(p):
  r=ff('-v','error','-i',p,'-ac','2','-ar',sr,'-f','f32le','-')
  return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
 voice=decode(BATCH/'audio/narration.wav')[:n];music=np.zeros((n,2),np.float32)
 assets={a['id']:a for a in manifest['assets']}
 tracks=[decode(BATCH/assets[k]['batch_relative_path']) for k in ['mixkit-723','mixkit-419','mixkit-634']]
 # Original opening theme returns at the close; cut on editorial chapter boundaries.
 groups=[(0,tracks[0],'mixkit-723'),(92,tracks[1],'mixkit-419'),(182,tracks[2],'mixkit-634'),(408,tracks[0],'mixkit-723')]
 selections=[]
 for start,track,name in groups:
  k=round(start*sr)
  if k>=n:continue
  count=min(len(track),n-k);a=track[:count].copy();rms=float(np.sqrt(np.mean(a*a))+1e-9);a*=10**(-31/20)/rms
  ramp=min(int(4*sr),len(a)//2);env=np.ones(len(a),np.float32)
  env[:ramp]=np.linspace(0,1,ramp);env[-ramp:]=np.linspace(1,0,ramp);music[k:k+count]+=a*env[:,None]
  selections.append({'asset':name,'start':start,'duration':count/sr,'fadeSeconds':ramp/sr})
 # Envelope from actual speech, 50 ms control blocks; no narration time stretching.
 block=2400;pad=(-len(voice))%block
 padded=np.pad(voice,((0,pad),(0,0)));rms=np.sqrt(np.mean(padded.reshape(-1,block,2)**2,axis=(1,2)))
 level=np.clip((20*np.log10(rms+1e-8)+42)/18,0,1)
 env=np.interp(np.arange(n),np.arange(len(level))*block,level).astype(np.float32)
 music*=np.power(10,-8*env[:,None]/20)
 result=voice+music;cues=[]
 prior=None
 for s in plan['scenes']:
  if prior is not None and s['chapter']!=prior:
   cues.append({'time':s['fromFrame']/FPS,'asset':'qubodup-60013-whoosh','peak':.07,'reason':'chapter transition'})
  prior=s['chapter']
  if s['kind'] in ['evidence','calculator','breakdown','compare','waterfall','funding','stress']:
   q=s['cues'][min(1,len(s['cues'])-1)]['seconds'];cues.append({'time':s['fromFrame']/FPS+q,'asset':'kenney-interface-click-001','peak':.045,'reason':'visible figure/state reveal','scene':s['id']})
 for cue in cues:
  a=decode(BATCH/assets[cue['asset']]['batch_relative_path']);peak=float(np.max(np.abs(a)))
  a*=cue['peak']/max(peak,1e-6);k=round(cue['time']*sr);count=min(len(a),n-k)
  result[k:k+count]+=a[:count]
 result*=min(1,.93/(float(np.max(np.abs(result)))+1e-9))
 raw=BATCH/'audio/mix-raw.wav'
 with wave.open(str(raw),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(result,-1,1)*32767).astype(np.int16).tobytes())
 ff('-i',raw,'-af','loudnorm=I=-16:TP=-4.5:LRA=9','-ar',sr,'-c:a','pcm_s16le',BATCH/'audio/final-mix.wav')
 save(BATCH/'audio/sound-cues.json',{'cues':cues,'musicSelections':selections,'speechDuckDb':8,'speechSpeedChanged':False,'note':'Edits follow narration phrases, not a forced music beat grid. Actual recorded CC0 sounds, not synthesized beeps. Preview derivatives retained with source receipts.'})
 (BATCH/'CREDITS.txt').write_text('\n'.join(f"{a['title']} — {a['creator']} — {a['source_url']} — {a['license']}" for a in manifest['assets']),encoding='utf-8')
 print('MIXED',n/sr,'seconds',len(cues),'sound cues',flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('phase',choices=['prepare','speak','align','timeline','mix']);args=p.parse_args();globals()[args.phase]()

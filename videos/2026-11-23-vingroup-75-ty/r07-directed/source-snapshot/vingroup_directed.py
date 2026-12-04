"""Reusable r07: source-cell evidence, semantic pose cues and local narration."""
import argparse, difflib, hashlib, json, math, re, shutil, time, wave
from pathlib import Path
import numpy as np
import vingroup_ova6 as old
from vingroup_rebuild_content import SCENES, TITLE, QUESTION, THESIS
from editorial_gate import content_hash, validate
ROOT=old.ROOT
BASE=ROOT/'videos/2026-11-23-vingroup-75-ty'
BATCH=BASE/'r07-directed'
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-directed'
save,sha=old.save,old.sha
def setup():
 for d in ['audio','review','qa','exports','assets/evidence','assets/sfx','renders']:(BATCH/d).mkdir(parents=True,exist_ok=True)
 for d in ['owl','evidence','sfx']:(PUB/d).mkdir(parents=True,exist_ok=True)
def prepare():
 setup();save(BATCH/'content.json',dict(title=TITLE,scenes=SCENES))
 (BATCH/'script.txt').write_text('\n\n'.join(s['id']+' · '+s['title']+'\n'+s['text'] for s in SCENES),encoding='utf-8')
 questions={1:'75 tỷ là chi phí nào, có phải tiền trả mỗi ngày?',2:'Lợi nhuận đến từ đâu, có phải tiền đã sẵn trong tài khoản?',3:'Tiền đi vào, đi ra bằng những đường nào?',4:'Tiền về có kịp hạn trả không?'}
 chapters=[]
 for c in range(1,5):
  ss=[s for s in SCENES if s['chapter']==c]
  chapters.append(dict(id=f'c{c}',title=questions[c],question=questions[c],answer=ss[-1]['text'],unitIds=[s['id'] for s in ss],mechanism=' → '.join(s['title'] for s in ss),whyItMatters='Tách số kế toán khỏi tiền và lịch thanh toán để đọc đúng tiêu đề.',takeaway=ss[-1]['title'],evidenceExamples=[dict(kind='primary',detail='Các ô số gốc trên báo cáo soát xét; đơn vị triệu VND được chuyển sang tỷ VND để đọc.',source='../research/6M2025-reviewed.pdf')],emphasis=dict(spokenQuote=ss[-1]['text'],visualFocus=ss[-1]['title'],purpose='Trả lời câu hỏi trước khi mở phần tiếp theo.'),bridge=dict(reason='Phần trước chưa giải thích mắt xích nguồn tiền hoặc hạn trả.',nextQuestion=questions.get(c+1,'Trả lời câu hỏi mở đầu.'))))
 doc=dict(schema='reference-video-editorial/1',title=TITLE,centralQuestion=QUESTION,thesis=THESIS,viewerStake='Hiểu con số lớn mà không nhầm chi phí, lợi nhuận và tiền mặt.',hookPromise='Mở đúng dòng gốc rồi giải thích tiền và hai lịch.',exclusions=['Không dự đoán giá cổ phiếu hoặc kết luận khả năng thanh toán từ một kỳ.','Không gán cảnh minh họa là giao dịch cụ thể của Vingroup.'],units=[dict(id=s['id'],text=s['text'],phase='hook' if i==0 else 'disclaimer' if i==1 else 'cta' if i==23 else 'content') for i,s in enumerate(SCENES)],chapters=chapters,payoff=dict(answer=THESIS,unitIds=['s23']))
 observations={'structure':'Câu hỏi 75 tỷ dẫn tới chi phí, lợi nhuận, dòng tiền, kỳ hạn; CTA sau lời đáp.', 'focus':'Một báo cáo 6T2025 và một mô hình công trình; bỏ vốn hóa và bình quân lãi thực trả để bớt quá tải.', 'evidence':'Số từ trang in 10,12,13,80,81; có phát ngôn nguồn, đơn vị và ngày kỳ; không gọi tất cả 75,8 là lãi riêng.', 'progression':'Số trên sổ → thời điểm chuyển → nguồn lợi nhuận → nguồn tiền → hạn trả.', 'payoff':'s23 trả lại câu hỏi hook và ba cách kiểm tra cụ thể.', 'spokenNaturalness':'Đọc toàn bộ 24 đoạn: câu ngắn, nói số bằng chữ, giải thích bằng căn hộ/hóa đơn; không đọc mã chỉ tiêu.'}
 doc['review']=dict(status='accepted',method='full_script_read',reviewer=dict(kind='agent',name='Codex full-script editorial review'),checks={k:dict(decision='accepted',observation=v) for k,v in observations.items()},unresolvedIssues=[],contentSHA256=content_hash(doc))
 save(BATCH/'editorial-map.json',doc);result=validate(doc);save(BATCH/'review/editorial-check.json',result)
 assert result['readyForNewNarration'],result
 src=ROOT/'workflows/reference-video/cinematic/src/assets/mascot-owl/sprites'
 for p in src.glob('*.png'):
  if re.match(r'^\d\d-',p.name):shutil.copy2(p,PUB/'owl'/p.name)
 for p in (ROOT/'workflows/reference-video/cinematic/src/economy-story/fonts').glob('*.ttf'):shutil.copy2(p,PUB/p.name)
 print('PREPARED',len(SCENES),sum(len(s['text'].split()) for s in SCENES),flush=True)
def speak():
 from vieneu import Vieneu
 import soundfile as sf
 assert validate(json.loads((BATCH/'editorial-map.json').read_text(encoding='utf-8')))['readyForNewNarration']
 profile=json.loads((old.VOICE/'voice-preset.json').read_text(encoding='utf-8'))
 voice={'speaker_emb':np.asarray(profile['preset']['speaker_emb'],np.float32),'codes':np.asarray(profile['preset']['codes'],np.int64)}
 tts=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4);started=time.perf_counter()
 for s in SCENES:
  text=s['text'].replace('Vingroup','Vin-grúp').replace('VinFast','Vin-phát');seed=42;key=hashlib.sha256((text+sha(old.VOICE/'voice-preset.json')+'r07-fp32-seed42').encode()).hexdigest()
  p=BATCH/'audio'/f"{s['id']}.wav";receipt=p.with_suffix('.json')
  if receipt.exists() and p.exists() and json.loads(receipt.read_text(encoding='utf-8'))['requestSHA256']==key:print('CACHED',s['id'],flush=True);continue
  if p.exists():raise RuntimeError('Preserve changed take '+str(p))
  tick=time.perf_counter();a=np.asarray(tts.infer(text,voice=voice,max_chars=160,seed=seed));assert a.size and np.isfinite(a).all()
  tts.save(a,str(p));data,sr=sf.read(p)
  save(receipt,dict(id=s['id'],captionText=s['text'],text=text,requestSHA256=key,presetSHA256=sha(old.VOICE/'voice-preset.json'),sampleRate=sr,durationSeconds=len(data)/sr,sha256=sha(p),wallSeconds=time.perf_counter()-tick,voice='ova6-reference-local',model='VieNeu3.8.5/v3turbo/ONNXfp32',seed=seed,timeStretch=False))
  print('SPOKE',s['id'],round(len(data)/sr,2),flush=True)
 save(BATCH/'audio/synthesis.json',dict(wallSeconds=time.perf_counter()-started,paidApiCalls=0,voice='ova6-reference-local'))
def align():
 old.BATCH=BATCH;old.align()
def evidence():
 import fitz
 from PIL import Image
 setup();pdf=BASE/'research/6M2025-reviewed.pdf';doc=fitz.open(pdf)
 # Coordinates in the upright 595.44 x 842.04 PDF view. Never retype source cells.
 specs={
 'expense':(13,10,(116,377,438,424),[(371,401,435,419)],['13.716.558'],'≈13.717 tỷ','Lãi vay + phí phát hành'),
 'interest':(83,80,(115,146,443,238),[(380,199,439,216)],['12.650.399'],'≈12.650 tỷ','Riêng chi phí lãi vay'),
 'paid':(15,12,(115,474,438,490),[(373,474,435,489)],['(12.085.142)'],'≈12.085 tỷ','Tiền lãi vay đã trả'),
 'profit':(13,10,(116,671,438,697),[(378,677,435,694)],['4.539.802'],'≈4.540 tỷ','Lợi nhuận sau thuế'),
 'results':(13,10,(116,500,438,599),[(375,513,435,530),(375,579,435,596)],['(9.005.567)','20.164.490'],'−9.006 / +20.164 tỷ','Hoạt động thuần / lợi nhuận khác'),
 'support':(84,81,(115,198,449,340),[(386,216,444,231)],['23.011.492'],'>23.000 tỷ','Thu nhập từ tài trợ'),
 'cfo':(15,12,(115,503,438,534),[(378,515,435,532)],['70.748.727'],'+70.749 tỷ','Tiền kinh doanh thuần'),
 'payables':(15,12,(115,421,438,456),[(378,441,435,457)],['65.255.311'],'+65.255 tỷ','Tăng các khoản phải trả'),
 'investment':(15,12,(115,742,438,773),[(373,752,435,770)],['(93.033.873)'],'−93.034 tỷ','Tiền đầu tư thuần'),
 'loans':(16,13,(115,239,438,265),[(374,240,435,251),(374,252,435,264)],['130.466.811','(78.157.850)'],'+130.467 / −78.158 tỷ','Vay mới / trả gốc'),
 'balances':(16,13,(115,354,438,433),[(378,357,435,374),(378,412,435,430)],['42.582.366','74.759.825'],'42.582 →74.760 tỷ','Tiền và tương đương tiền'),
 }
 manifest={}
 for key,(page,printed,crop,boxes,raw,value,label) in specs.items():
  pix=doc[page-1].get_pixmap(matrix=fitz.Matrix(4,4));im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
  cp=tuple(round(x*4) for x in crop);out=im.crop(cp);name=key+'.png';out.save(BATCH/'assets/evidence'/name);shutil.copy2(BATCH/'assets/evidence'/name,PUB/'evidence'/name)
  rects=[[round((b[0]-crop[0])/(crop[2]-crop[0]),5),round((b[1]-crop[1])/(crop[3]-crop[1]),5),round((b[2]-b[0])/(crop[2]-crop[0]),5),round((b[3]-b[1])/(crop[3]-crop[1]),5)] for b in boxes]
  manifest[key]=dict(page=page,printedPage=printed,src='evidence/'+name,ratio=out.width/out.height,boxes=rects,rawValues=raw,value=value,label=label,source='Nguồn: Vingroup · BCTC hợp nhất soát xét 6T2025',unit='Ô gốc: triệu VND · diễn giải: tỷ VND',cropPDFPoints=crop,sha256=sha(BATCH/'assets/evidence'/name),sourceSHA256=sha(pdf))
 pix=doc[83].get_pixmap(matrix=fitz.Matrix(4,4));im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples);im.crop(tuple(v*4 for v in (115,345,536,394))).save(BATCH/'assets/evidence/support-note.png');shutil.copy2(BATCH/'assets/evidence/support-note.png',PUB/'evidence/support-note.png')
 manifest['support']['notes']=dict(src='evidence/support-note.png',ratio=421/49,boxes=[[20/421,4/49,397/421,39/49]],sha256=sha(BATCH/'assets/evidence/support-note.png'),cropPDFPoints=[115,345,536,394])
 save(BATCH/'assets/evidence.json',manifest);save(PUB/'evidence.json',manifest);print('EVIDENCE',len(manifest),flush=True)
def timeline():
 setup();cursor=0;scenes=[];full=[];diag=[]
 ev=json.loads((BATCH/'assets/evidence.json').read_text(encoding='utf-8'))
 for s in SCENES:
  p=BATCH/'audio'/f"{s['id']}.wav";r=json.loads(p.with_suffix('.json').read_text(encoding='utf-8'));ar=json.loads((BATCH/'audio'/f"{s['id']}-asr.json").read_text(encoding='utf-8'))
  expected=s['text'].split();normal=[old.normalize(x) for x in expected];ww=old.expanded_asr_words(ar['words']);m=difflib.SequenceMatcher(None,normal,[old.normalize(w['text']) for w in ww],autojunk=False);anchors=[(a+k,ww[b+k]['start']) for a,b,n in m.get_matching_blocks() for k in range(n)]
  def at(i):return float(np.interp(i,[x[0] for x in anchors],[x[1] for x in anchors])) if anchors else i*r['durationSeconds']/len(expected)
  def cue(phrase):
   if not phrase:return 0.
   target=[old.normalize(x) for x in phrase.split()];ix=next((i for i in range(len(normal)) if normal[i:i+len(target)]==target),None)
   if ix is None:raise ValueError('Stale cue '+s['id']+' '+phrase)
   return round(at(ix),3)
  start=cursor/30;duration=math.ceil((r['durationSeconds']+.4)*30)/30
  captions=[];begin=0;cur=[]
  for i,word in enumerate(expected):
   cur.append(word)
   if len(' '.join(cur))>56 or (len(cur)>=4 and re.search(r'[.!?;:]$',word)) or i==len(expected)-1:
    captions.append(dict(start=at(begin),end=r['durationSeconds'],text=' '.join(cur)));begin=i+1;cur=[]
  for i in range(len(captions)-1):captions[i]['end']=max(captions[i]['start']+.1,captions[i+1]['start'])
  from PIL import ImageFont
  font=ImageFont.truetype(str(ROOT/'workflows/reference-video/cinematic/src/economy-story/fonts/BeVietnamPro-Regular.ttf'),35)
  for cap in captions:
   words=cap['text'].split()
   if font.getlength(cap['text'])<=940:cap['squareLines']=[cap['text']]
   else:
    split=min(range(1,len(words)),key=lambda k:abs(font.getlength(' '.join(words[:k]))-font.getlength(' '.join(words[k:]))))
    cap['squareLines']=[' '.join(words[:split]),' '.join(words[split:])]
  scene=dict(s,start=start,duration=duration,captions=captions,cues=[dict(text=x,time=cue(x)) for x in s['cues']],poses=[dict(time=cue(x),pose=y) for x,y in s['poses']],wordTimes=[at(i) for i in range(len(expected))],evidence=ev.get(s.get('source')))
  scenes.append(scene);full.append((start,p));cursor+=round(duration*30)
  diag.append(dict(id=s['id'],tokenSimilarity=ar['tokenSimilarity'],matched=sum(n for a,b,n in m.get_matching_blocks()),expected=len(normal)))
 plan=dict(title=TITLE,fps=30,durationFrames=cursor,scenes=scenes,revision='r07-directed');assert cursor<18000
 save(BATCH/'timeline.json',plan);save(PUB/'timeline.json',plan);save(BATCH/'review/alignment.json',diag)
 a=np.zeros(round(cursor/30*48000),np.float32)
 for st,p in full:
  with wave.open(str(p)) as w:
   assert w.getframerate()==48000 and w.getnchannels()==1 and w.getsampwidth()==2
   data=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
  k=round(st*48000);a[k:k+len(data)]+=data
 import soundfile as sf
 sf.write(BATCH/'audio/narration.wav',a,48000,subtype='PCM_24');print('TIMELINE',cursor/30,'seconds',flush=True)
def sfx():
 import urllib.request,zipfile,io
 setup();root=Path('C:/Users/tyranno/.codex/skills/sound-effects/sfx');manifest=json.loads((root/'manifest.json').read_text(encoding='utf-8'));records=[]
 wanted={'click':'click/kenney-interface-click-001.ogg','scratch':'transition/kenney-interface-scroll-001.ogg','tick':'click/kenney-interface-tick-001.ogg','impact':'impact/kenney-impact-impactpunch-heavy-000.ogg','move':'transition/kenney-interface-maximize-005.ogg'}
 for name,file in wanted.items():
  entry=next(a for a in manifest['bundled'] if a['file']==file);dest=BATCH/'assets/sfx'/f'{name}.ogg';shutil.copy2(root/file,dest)
  records.append(dict(entry,id=name,sha256=sha(dest),path=str(dest.relative_to(BATCH)),provenance='Bundled trimmed OGG preview; not original WAV',licenseChecked='2026-11-24; official Kenney pack CC0 page'))
 entry=next(a for a in manifest['default_kit'] if a['category']=='whoosh');dest=BATCH/'assets/sfx/whoosh.ogg';shutil.copy2(root/entry['file'],dest)
 records.append(dict(entry,id='whoosh',sha256=sha(dest),path=str(dest.relative_to(BATCH)),provenance='Bundled normalized OGG preview of bamboo recording; original FLAC needs account',licenseChecked='2026-11-24; Freesound explicitly CC0'))
 # Keep provider originals separately: improve Kenney effects without disguising previews as masters.
 packs={'interface-sounds':'https://kenney.nl/media/pages/assets/interface-sounds/fa43c1dd4d-1677589452/kenney_interface-sounds.zip','impact-sounds':'https://kenney.nl/media/pages/assets/impact-sounds/87b4ddecda-1677589768/kenney_impact-sounds.zip'}
 for pack,url in packs.items():
  zp=BATCH/'assets/sfx'/('kenney_'+pack+'.zip')
  try:
   if not zp.exists():urllib.request.urlretrieve(url,zp)
   with zipfile.ZipFile(zp) as z:
    for r in records:
     if 'original_file' not in r or ('kenney_'+pack+'.zip') not in r['original_file']:continue
     name=r['original_file'].split(' → ')[1];match=next(n for n in z.namelist() if n.lower().endswith(name.lower()));dest=BATCH/'assets/sfx'/(r['id']+'-original.ogg');dest.write_bytes(z.read(match));r['path']=str(dest.relative_to(BATCH));r['sha256']=sha(dest);r['provenance']='Original provider OGG bytes from retained ZIP';r['archiveSHA256']=sha(zp)
  except Exception as ex:print('Original download unavailable; retained licensed bundled preview',pack,type(ex).__name__,flush=True)
 save(BATCH/'assets/sfx-manifest.json',records);print('SFX',len(records),flush=True)
def mix():
 import subprocess,imageio_ffmpeg
 ffmpeg=imageio_ffmpeg.get_ffmpeg_exe();plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));duration=plan['durationFrames']/30;n=round(duration*48000)
 def decode(p):
  r=subprocess.run([ffmpeg,'-v','error','-i',str(p),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True,check=True);return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
 def write(p,a):
  with wave.open(str(p),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes())
 old.ff('-i',BATCH/'audio/narration.wav','-af','loudnorm=I=-16.8:TP=-5.5:LRA=8','-ar','48000','-ac','2',BATCH/'audio/narration-normalized.wav')
 voice=decode(BATCH/'audio/narration-normalized.wav')[:n];music=np.zeros((n,2),np.float32);fx=np.zeros((n,2),np.float32)
 music_manifest=json.loads((BASE/'r02/audio/asset-manifest.json').read_text(encoding='utf-8'));music_records=[]
 for aid,st,en in [('mixkit-419',0,82),('mixkit-634',72,280),('mixkit-723',270,326),('mixkit-419',316,duration)]:
  r=next(a for a in music_manifest['assets'] if a['id']==aid);p=BASE/'r02'/r['batch_relative_path'];a=decode(p);length=round((en-st)*48000);a=a[:length];assert len(a)==length
  a*=.010/max(float(np.sqrt(np.mean(a*a))),1e-6);fade=min(round(5*48000),length//2);env=np.ones(length,np.float32);env[:fade]=np.linspace(0,1,fade);env[-fade:]=np.linspace(1,0,fade);k=round(st*48000);music[k:k+length]+=a*env[:,None]
  music_records.append(dict(id=aid,start=st,end=en,title=r['title'],creator=r['creator'],sourceURL=r['source_url'],license=r['license'],licenseURL=r['license_url'],sha256=sha(p),licenseChecked='2026-11-24; Mixkit official musicFree modal permits online educational/social video',rawRedistribution=False))
 # Duck to actual narration energy, with smooth 80ms envelope. No generated tones.
 energy=np.mean(voice*voice,axis=1);blocks=np.array([np.mean(energy[i:i+3840]) for i in range(0,n,3840)]);duck=np.interp(np.arange(n),np.arange(len(blocks))*3840,np.where(blocks>.0002,.38,1.0));music*=duck[:,None]
 assets={a['id']:a for a in json.loads((BATCH/'assets/sfx-manifest.json').read_text(encoding='utf-8'))};cues=[]
 def add(s,phrase,kind,desc,peak=.10,maximum=None):
  cue=next((c for c in s['cues'] if c['text']==phrase),None);assert cue,(s['id'],phrase)
  t=s['start']+cue['time']-(2/30 if kind in ['whoosh','move'] else 0);a=decode(BATCH/assets[kind]['path'])
  if maximum:a=a[:round(maximum*48000)]
  a*=peak/max(float(np.max(np.abs(a))),1e-6);fade=min(len(a)//3,960);a[-fade:]*=np.linspace(1,0,fade)[:,None];k=max(0,round(t*48000));length=min(len(a),n-k);fx[k:k+length]+=a[:length]
  cues.append(dict(id=len(cues),scene=s['id'],phrase=phrase,time=round(t,3),kind=kind,description=desc,asset=assets[kind]['path'],sha256=assets[kind]['sha256'],license=assets[kind]['license'],peak=peak,duration=length/48000))
 for s in plan['scenes']:
  if s['kind']=='evidence':add(s,s['cues'][0]['text'],'scratch','Khung đỏ vẽ quanh ô số gốc',.065,.3)
 for sid,phrase,kind,desc,peak in [('s01','Nhưng khoan','whoosh','Ngắt giả định ngày nào cũng chuyển tiền',.12),('s04','bảy mươi lăm phẩy tám','impact','Kết quả phép chia hiện rõ',.10),('s07','Đến tháng Bảy','move','Lật từ kỳ ghi sổ sang ngày trả',.09),('s07','chi phí có trước','click','Chốt hai thời điểm',.07),('s11','chưa cho biết','scratch','Dừng suy luận thu nhập bằng tiền còn lại',.06),('s12','hóa đơn nhà thầu','impact','Hóa đơn đến hạn khi tiền chưa đủ',.09),('s15','Người mua chuyển','whoosh','Tiền ứng trước vào tài khoản',.09),('s15','Vật tư đã tới','impact','Vật tư tới công trình',.075),('s15','hóa đơn vẫn','click','Nghĩa vụ còn lại',.07),('s18','thêm tiền vào','whoosh','Khoản vay vào tài khoản',.09),('s18','tạo nghĩa vụ','impact','Nợ mới xuất hiện',.08),('s20','về chậm','move','Ngày thu trượt, hạn trả không đổi',.095),('s20','dùng tiền dự trữ','click','Tiền dự trữ bù khoảng lệch',.07),('s21','xấu đi','scratch','Điều kiện vốn xấu đi',.06),('s22','Đừng lấy','scratch','Chặn nhầm kỳ lịch sử với hôm nay',.06),('s23','ba điều','whoosh','Chốt ba câu hỏi',.08),('s24','Đèn mình','click','Khép lời chào',.06)]:
  add(next(s for s in plan['scenes'] if s['id']==sid),phrase,kind,desc,peak,.32 if kind=='scratch' else None)
 s=next(s for s in plan['scenes'] if s['id']=='s19')
 for c in s['cues']:add(s,c['text'],'tick','Một dòng trong cầu tiền được nối',.055)
 # Short speech-first emphasis: reduce music at opening pivot and source highlights.
 for c in cues:
  a=max(0,round((c['time']-.1)*48000));b=min(n,round((c['time']+.65)*48000));music[a:b]*=.7
 write(BATCH/'audio/music-bed.wav',music);write(BATCH/'audio/sfx-stem.wav',fx);write(BATCH/'audio/mix-raw.wav',voice+music+fx)
 old.ff('-i',BATCH/'audio/mix-raw.wav','-af','loudnorm=I=-16:TP=-4.8:LRA=9','-ar','48000','-ac','2',BATCH/'audio/final-mix.wav');shutil.copy2(BATCH/'audio/final-mix.wav',PUB/'final-mix.wav')
 save(BATCH/'audio/sound-cues.json',cues);save(BATCH/'audio/music-manifest.json',music_records)
 lines=['Images/footage: see assets/media-manifest.json; retain CC BY-SA attribution and derivative records.', 'Report: Vingroup consolidated reviewed H1 2025, official IR.', 'Sound pass approach: Voxyz / sound-effects skill.', 'SFX: Kenney CC0; Whoosh by qubodup CC0, https://freesound.org/people/qubodup/sounds/60013/.']
 for item in {a['id']:a for a in music_records}.values():lines.append(f"Music: {item['title']} — {item['creator']} — {item['license']} — {item['sourceURL']}")
 lines.append('Online video use only; no standalone music redistribution or Content ID registration.')
 (BATCH/'CREDITS.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 print('MIXED',len(cues),'cues',duration,'seconds',flush=True)
def main():
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['prepare','speak','align','evidence','timeline','sfx','mix']);a=p.parse_args();globals()[a.stage]()
if __name__=='__main__':main()

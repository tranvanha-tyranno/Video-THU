"""r09 photo-led documentary. Native OVA6 takes, source crops, isolated assets.

Run prepare/speak/align/timeline/mix sequentially; speak uses the VieNeu venv,
align uses the project Python with faster-whisper. Never overwrites changed takes.
"""
import argparse, json, math, shutil, wave
from pathlib import Path
import numpy as np
import vingroup_directed as shared
from vingroup_documentary_content import SCENES, TITLE, QUESTION, THESIS
from editorial_gate import content_hash, validate

ROOT=shared.ROOT
BASE=shared.BASE
BATCH=BASE/'r09-documentary-film'
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-documentary-film'
save,sha=shared.save,shared.sha

def bind():
    shared.BATCH=BATCH;shared.PUB=PUB;shared.SCENES=SCENES
    shared.TITLE=TITLE;shared.QUESTION=QUESTION;shared.THESIS=THESIS
    shared.setup()

def prepare():
    bind()
    save(BATCH/'content.json',dict(title=TITLE,scenes=SCENES))
    (BATCH/'script.txt').write_text('\n\n'.join(s['id']+' · '+s['title']+'\n'+s['text'] for s in SCENES),encoding='utf-8')
    questions={1:'75,8 tỷ là khoản gì, có phải trả mỗi ngày?',2:'Vì sao tiền, lợi nhuận và hạn trả khác nhau?',3:'Báo cáo thật cho biết nguồn lợi nhuận và tiền nào?',4:'Tiền đầu tư và tài chính thay đổi số tiền ra sao?',5:'Theo dõi điều gì để hiểu sức ép trả nợ?'}
    chapters=[]
    for c,q in questions.items():
        ss=[s for s in SCENES if s['chapter']==c and s['id']!='n19']
        chapters.append(dict(id=f'c{c}',title=q,question=q,answer=ss[-1]['text'],unitIds=[s['id'] for s in ss],mechanism=' → '.join(s['title'] for s in ss),whyItMatters='Phân biệt quy mô chi phí, nguồn tiền và ngày thanh toán.',takeaway=ss[-1]['title'],evidenceExamples=[dict(kind='primary' if c in (1,3,4) else 'illustrative',detail='BCTC hợp nhất soát xét 6T2025, trang in10,12,13,80,81; hoặc cùng một căn hộ minh họa, không phải giao dịch cụ thể.',source='../research/6M2025-reviewed.pdf')],emphasis=dict(spokenQuote=ss[-1]['text'],visualFocus=ss[-1]['title'],purpose='Khép một câu hỏi trước khi mở câu tiếp.'),bridge=dict(reason='Nguồn tiền chưa giải thích thời điểm cần trả.',nextQuestion=questions.get(c+1,QUESTION))))
    doc=dict(schema='reference-video-editorial/1',title=TITLE,centralQuestion=QUESTION,thesis=THESIS,viewerStake='Đọc đúng một tiêu đề tài chính lớn, không suy luận số dư hoặc sức trả nợ từ một dòng.',hookPromise='Theo một căn hộ để đọc đúng số chi phí và nguồn tiền.',exclusions=['Không dự báo cổ phiếu hoặc kết luận khả năng thanh toán từ một kỳ lịch sử.','Không coi cảnh minh họa là bằng chứng Vingroup trả chậm.'],units=[dict(id=s['id'],text=s['text'],phase='hook' if i==0 else 'disclaimer' if i==1 else 'cta' if i==len(SCENES)-1 else 'content') for i,s in enumerate(SCENES)],chapters=chapters,payoff=dict(answer=THESIS,unitIds=['n18']))
    observations={'structure':'Đã đọc đủ19đoạn; hook chính xác→căn hộ minh họa→báo cáo→nguồn tiền→lời đáp→CTA.', 'focus':'Một căn hộ làm xương sống; bỏ nhiều số phụ và phép tính không cần thiết.', 'evidence':'Planck đối chiếu5trang PDF gốc; phân biệt combined expense, cash paid, support recognized, CFO, CFI và CFF; nguồn được nói trong lời.', 'progression':'Tiền ứng trước→vật tư/phải trả→bàn giao/phải thu→hạn trả; sau đó đọc tiền thật.', 'payoff':'n18 trả lời trực tiếp75,8là bình quân khoản gì và nguồn tiền lịch sử từ đâu.', 'spokenNaturalness':'Đọc toàn văn: câu ngắn hơn, không đọc mã chỉ tiêu; n08 không đòi clip xe tải chưa có. Còn cần kiểm tra take thực tế.'}
    doc['review']=dict(status='accepted',method='full_script_read',reviewer=dict(kind='agent',name='Codex main full-script review, with Planck source review'),checks={k:dict(decision='accepted',observation=v) for k,v in observations.items()},unresolvedIssues=[],contentSHA256=content_hash(doc))
    save(BATCH/'editorial-map.json',doc);report=validate(doc);save(BATCH/'review/editorial-check.json',report);assert report['readyForNewNarration'],report
    sprites=ROOT/'workflows/reference-video/cinematic/src/assets/mascot-owl/sprites'
    for p in sprites.glob('*.png'):
        if p.name[:2].isdigit():shutil.copy2(p,PUB/'owl'/p.name)
    for p in (ROOT/'workflows/reference-video/cinematic/src/economy-story/fonts').glob('*.ttf'):shutil.copy2(p,PUB/p.name)
    print('PREPARED',len(SCENES),sum(len(s['text'].split()) for s in SCENES),flush=True)

def speak():bind();shared.speak()
def align():bind();shared.align()

def evidence():
    import fitz
    from PIL import Image
    bind();manifest=json.loads((BATCH/'assets/evidence.json').read_text(encoding='utf-8'))
    pdf=BASE/'research/6M2025-reviewed.pdf';doc=fitz.open(pdf)
    # Gross borrowing, principal repayment AND the net financing line on printed13.
    crop=(115,237,438,335);boxes=[(374,240,435,251),(374,252,435,264),(374,318,435,332)]
    pix=doc[15].get_pixmap(matrix=fitz.Matrix(4,4));im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples);out=im.crop(tuple(round(v*4) for v in crop));p=BATCH/'assets/evidence/financing.png';out.save(p);shutil.copy2(p,PUB/'evidence'/p.name)
    manifest['loans']=dict(page=16,printedPage=13,src='evidence/financing.png',ratio=out.width/out.height,boxes=[[(b[0]-crop[0])/(crop[2]-crop[0]),(b[1]-crop[1])/(crop[3]-crop[1]),(b[2]-b[0])/(crop[2]-crop[0]),(b[3]-b[1])/(crop[3]-crop[1])] for b in boxes],rawValues=['130.466.811','(78.157.850)','53.903.711'],value='+53.904 tỷ',label='Tiền tài chính thuần',source='Vingroup · BCTC hợp nhất soát xét 6T2025',unit='Ô gốc: triệu VND · diễn giải: tỷ VND',cropPDFPoints=crop,sha256=sha(p),sourceSHA256=sha(pdf))
    manifest['investment']['value']='≈ −93.000 tỷ' # Same rounded amount actually spoken; raw cell stays exact.
    save(BATCH/'assets/evidence.json',manifest);save(PUB/'evidence.json',manifest)
    print('FINANCING CROP READY',flush=True)

def timeline():
    bind();shared.timeline()
    p=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));p.update(width=1920,height=1080,revision='r09-documentary-film',assets=json.loads((BATCH/'assets/media-manifest.json').read_text(encoding='utf-8')))
    mapping={
      'n01':('times-city.jpg',None),'n02':('site-detail-safe.jpg','concrete-safe.mp4'),
      'n03':('royal-city.jpg',None),'n04':('royal-entrance.jpg',None),
      'n05':('site-detail-safe.jpg','concrete-detail-safe.mp4'),'n06':('site-detail-safe.jpg',None),
      'n07':('site-detail-safe.jpg','slab-safe.mp4'),'n08':('materials-detail-safe.jpg','materials-safe.mp4'),
      'n09':('royal-entrance.jpg','handover.mp4'),'n10':('royal-entrance.jpg',None),
      'n11':('central-river.jpg',None),'n12':('vf8-side-safe.jpg',None),
      'n13':('royal-city.jpg',None),'n14':('materials-detail-safe.jpg',None),
      'n15':('landmark-dusk.jpg',None),'n16':('royal-city.jpg',None),
      'n17':('site-detail-safe.jpg','build-c.mp4'),'n18':('times-city.jpg',None),
      'n19':('landmark-night.jpg',None)}
    for s in p['scenes']:
        s['asset'],s['secondary']=mapping[s['id']]
        balanced=[]
        for cap in s['captions']:
            if balanced and len(cap['text'].split())<4:
                balanced[-1]['text']+=' '+cap['text'];balanced[-1]['end']=cap['end']
            else:balanced.append(cap)
        s['captions']=balanced
        # Source is a human-readable citation. Evidence key remains in content.json.
        if s.get('evidence'):s['source']='Vingroup · BCTC hợp nhất soát xét 6T2025'
    save(BATCH/'timeline.json',p);save(PUB/'timeline.json',p)

def mix():
    import subprocess,imageio_ffmpeg
    bind();ffmpeg=imageio_ffmpeg.get_ffmpeg_exe();plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));duration=plan['durationFrames']/30;n=round(duration*48000)
    def decode(p):
        r=subprocess.run([ffmpeg,'-v','error','-i',str(p),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True,check=True)
        return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
    def write(p,a):
        with wave.open(str(p),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes())
    shared.old.ff('-i',BATCH/'audio/narration.wav','-af','loudnorm=I=-16.8:TP=-5.5:LRA=8','-ar','48000','-ac','2',BATCH/'audio/narration-normalized.wav')
    voice=decode(BATCH/'audio/narration-normalized.wav')[:n];music=np.zeros((n,2),np.float32);fx=np.zeros((n,2),np.float32)
    manifest=json.loads((BASE/'r02/audio/asset-manifest.json').read_text(encoding='utf-8'));music_records=[]
    for aid,st,en in [('mixkit-419',0,min(100,duration)),('mixkit-634',90,min(285,duration)),('mixkit-723',275,duration)]:
        if en<=st:continue
        r=next(a for a in manifest['assets'] if a['id']==aid);src=BASE/'r02'/r['batch_relative_path'];a=decode(src);length=min(round((en-st)*48000),len(a));a=a[:length];a*=.009/max(float(np.sqrt(np.mean(a*a))),1e-6);fade=min(240000,length//2);env=np.ones(length,np.float32);env[:fade]=np.linspace(0,1,fade);env[-fade:]=np.linspace(1,0,fade);k=round(st*48000);music[k:k+length]+=a*env[:,None]
        music_records.append(dict(id=aid,start=st,end=st+length/48000,title=r['title'],creator=r['creator'],sourceURL=r['source_url'],license=r['license'],licenseURL=r['license_url'],sha256=sha(src)))
    energy=np.mean(voice*voice,axis=1);blocks=np.array([np.mean(energy[i:i+3840]) for i in range(0,n,3840)]);duck=np.interp(np.arange(n),np.arange(len(blocks))*3840,np.where(blocks>.0002,.35,1.0));music*=duck[:,None]
    srcfx=BASE/'r07-directed/assets/sfx-manifest.json';records=json.loads(srcfx.read_text(encoding='utf-8'));assets={r['id']:r for r in records};cues=[]
    for r in records:
        src=BASE/'r07-directed'/r['path'];dest=BATCH/'assets/sfx'/src.name;shutil.copy2(src,dest);r['path']=str(dest.relative_to(BATCH))
    event_map={
      'n01':[(0,'impact'),(1,'scratch')],'n02':[(1,'move')],
      'n03':[(0,'scratch'),(1,'click'),(2,'impact')],'n04':[(0,'scratch'),(1,'click')],
      'n05':[(0,'click'),(1,'scratch'),(2,'move')],'n06':[(1,'scratch')],
      'n07':[(0,'move'),(1,'click'),(2,'tick')],'n08':[(0,'impact'),(1,'tick'),(2,'click')],
      'n09':[(0,'click'),(1,'tick'),(2,'impact')],'n10':[(1,'move'),(2,'move')],
      'n11':[(1,'click')],'n12':[(0,'scratch'),(1,'scratch'),(3,'click')],
      'n13':[(0,'scratch'),(1,'click')],'n14':[(0,'scratch'),(1,'click')],
      'n15':[(0,'scratch'),(1,'tick')],'n16':[(0,'move'),(1,'move'),(2,'impact'),(3,'click')],
      'n17':[(0,'move'),(1,'tick'),(3,'impact')],'n18':[(0,'move'),(1,'move'),(2,'impact')],
      'n19':[(3,'click')]}
    for s in plan['scenes']:
        for i,kind in event_map[s['id']]:
            c=s['cues'][i];r=assets[kind];a=decode(BATCH/r['path']);a=a[:int((.25 if kind=='scratch' else .55)*48000)];peak=.05 if kind=='impact' else .043;a*=peak/max(float(np.max(np.abs(a))),1e-6);fade=min(960,len(a)//3);a[-fade:]*=np.linspace(1,0,fade)[:,None]
            local=4.3 if s['id']=='n01' and i==1 else c['time']
            t=s['start']+local-(2/30 if kind=='move' else 0);k=max(0,round(t*48000));l=min(len(a),n-k);fx[k:k+l]+=a[:l];cues.append(dict(scene=s['id'],phrase=c['text'],time=t,kind=kind,source=r['path'],sha256=r['sha256'],license=r['license'],purpose='Source-cell stroke / transaction / obligation or deadline state',clock='Exact narration cue, except opening source takeover at4.3s'))
    write(BATCH/'audio/music-bed.wav',music);write(BATCH/'audio/sfx-stem.wav',fx);write(BATCH/'audio/mix-raw.wav',voice+music+fx)
    shared.old.ff('-i',BATCH/'audio/mix-raw.wav','-af','loudnorm=I=-16:TP=-4.8:LRA=9','-ar','48000','-ac','2',BATCH/'audio/final-mix.wav');shutil.copy2(BATCH/'audio/final-mix.wav',PUB/'final-mix.wav')
    save(BATCH/'audio/sound-cues.json',cues);save(BATCH/'audio/music-manifest.json',music_records);save(BATCH/'assets/sfx-manifest.json',records)
    print('MIXED',len(cues),duration,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('stage',choices=['prepare','speak','align','evidence','timeline','mix']);globals()[p.parse_args().stage]()

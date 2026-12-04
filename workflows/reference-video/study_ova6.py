"""Reproducible local study of the user's OVA-6 reference. No paid APIs."""
import argparse, hashlib, json, shutil, subprocess, time, wave
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/video-references/2026-11-23-ova6-nail'
SOURCE = next((Path.home() / 'Documents/output').glob('*47-OVA-6*mp4'))
FF = imageio_ffmpeg.get_ffmpeg_exe()

def save(name, data):
    p = OUT/name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def ff(*args):
    return subprocess.run([FF, '-hide_banner', '-y', *map(str,args)], capture_output=True, check=True)

def prepare():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/'source').mkdir(exist_ok=True)
    dest = OUT/'source/reference.mp4'
    if not dest.exists(): shutil.copy2(SOURCE,dest)
    digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    assert hashlib.sha256(dest.read_bytes()).hexdigest()==digest
    cap=cv2.VideoCapture(str(dest)); fps=cap.get(cv2.CAP_PROP_FPS); n=cap.get(cv2.CAP_PROP_FRAME_COUNT)
    meta={'original':str(SOURCE),'archive':str(dest),'bytes':SOURCE.stat().st_size,'sha256':digest,'fps':fps,'framesReported':n,'durationSeconds':n/fps,'width':cap.get(3),'height':cap.get(4),'note':'Metadata frame count, not full decode validation.'}
    cap.release(); save('source/receipt.json',meta)
    ff('-i',dest,'-vn','-ac','1','-ar','16000','-c:a','pcm_s16le',OUT/'source/mix-16k.wav')
    print(json.dumps(meta,ensure_ascii=False),flush=True)

def visual():
    meta=json.loads((OUT/'source/receipt.json').read_text(encoding='utf-8'))
    folder=OUT/'frames'; folder.mkdir(exist_ok=True)
    ff('-i',OUT/'source/reference.mp4','-vf','fps=1,scale=640:-1','-q:v','3',folder/'%05d.jpg')
    files=sorted(folder.glob('*.jpg')); sheets=OUT/'sheets';sheets.mkdir(exist_ok=True)
    for k in range(0,len(files),30):
        sheet=Image.new('RGB',(1600,5*204),'#222222'); draw=ImageDraw.Draw(sheet)
        for j,p in enumerate(files[k:k+30]):
            im=Image.open(p).resize((266,150)); x=(j%6)*266;y=(j//6)*204
            sheet.paste(im,(x,y)); draw.text((x+5,y+155),f'{k+j:03d}s',fill='white')
        sheet.save(sheets/f'{k:04d}-{min(k+29,len(files)-1):04d}.jpg',quality=92)
    # OpenCV scan at 4 Hz. Heuristic candidates include animation and transitions.
    proc=subprocess.Popen([FF,'-v','error','-i',str(OUT/'source/reference.mp4'),'-vf','fps=4,scale=160:90','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
    prev=None;rows=[]; i=0
    while True:
        b=proc.stdout.read(160*90*3)
        if len(b)!=160*90*3:break
        a=np.frombuffer(b,np.uint8).reshape(90,160,3)
        diff=float(np.abs(a.astype(float)-prev).mean()) if prev is not None else 0
        rows.append({'time':i/4,'difference':round(diff,3),'luma':round(float(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).mean()),3)})
        prev=a.astype(float);i+=1
    if proc.wait()!=0:raise RuntimeError('decode failed')
    cuts=[]
    for r in rows:
        if r['difference']>24 and (not cuts or r['time']-cuts[-1]>.5):cuts.append(r['time'])
    boundaries=[0]+cuts+[meta['durationSeconds']]; lengths=np.diff(boundaries)
    save('visual-measurements.json',{'samplingHz':4,'threshold':24,'candidateCuts':cuts,'candidateCount':len(cuts),'medianCandidateIntervalSeconds':float(np.median(lengths)),'meanCandidateIntervalSeconds':float(np.mean(lengths)),'warning':'Heuristic cut candidates, not verified shots. Animation and wipes produce false positives; slow dissolves can be missed.','trace':rows,'frameSampling':'1 Hz, ffmpeg fps filter; labels are nominal sample seconds','sheets':len(list(sheets.glob('*.jpg')))})
    print('VISUAL_COMPLETE',len(files),'frames',len(cuts),'candidate cuts',flush=True)

def asr():
    from faster_whisper import WhisperModel
    start=time.perf_counter()
    model=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=6,num_workers=1,local_files_only=True)
    chunks,info=model.transcribe(str(OUT/'source/mix-16k.wav'),language='vi',beam_size=3,word_timestamps=True,vad_filter=True)
    rows=[]
    for s in chunks:
        rows.append({'start':s.start,'end':s.end,'text':s.text,'words':[{'text':w.word,'start':w.start,'end':w.end,'probability':w.probability} for w in (s.words or [])]})
        save('transcript-progress.json',{'segments':rows})
        print(f'ASR {s.end:.1f}s {s.text}',flush=True)
    save('transcript.json',{'model':'faster-whisper-small / CPU int8 / cached','language':info.language,'wallSeconds':time.perf_counter()-start,'segments':rows,'warning':'Automatic transcript; names, figures and exact phrasing are unverified. Not a manual listening claim.'})
    (OUT/'transcript.md').write_text('\n\n'.join(f"[{r['start']:.2f}–{r['end']:.2f}] {r['text']}" for r in rows),encoding='utf-8')

def audio():
    result=ff('-i',OUT/'source/reference.mp4','-af','loudnorm=I=-16:TP=-1:LRA=11:print_format=json','-f','null','-')
    (OUT/'audio-loudness.txt').write_bytes(result.stderr)
    with wave.open(str(OUT/'source/mix-16k.wav')) as w: a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
    windows=[]
    for i in range(0,len(a),4000):
        x=a[i:i+4000];windows.append({'time':i/16000,'rmsDbfs':round(float(20*np.log10(np.sqrt(np.mean(x*x))+1e-10)),2)})
    save('audio-measurements.json',{'windowSeconds':.25,'scope':'Mixed mono audio, not isolated speech; no timbre/identity or SFX classification asserted.','windows':windows})
    # Preserve several contrasting mixed examples, explicitly not clean voice stems.
    meta=json.loads((OUT/'source/receipt.json').read_text(encoding='utf-8'))
    (OUT/'audio-examples').mkdir(exist_ok=True)
    for label,t in [('opening',0),('middle',meta['durationSeconds']/2),('closing',max(0,meta['durationSeconds']-20))]:
        ff('-ss',t,'-i',OUT/'source/reference.mp4','-t','15','-vn','-ac','1','-ar','48000',OUT/f'audio-examples/{label}-mixed.wav')
    print('AUDIO_COMPLETE',flush=True)

def finalize():
    transcript=json.loads((OUT/'transcript.json').read_text(encoding='utf-8'))
    meta=json.loads((OUT/'source/receipt.json').read_text(encoding='utf-8'))
    src=ROOT/'workflows/reference-video/cinematic/src/reference-ova6'
    notes=[
      'Cú giới thiệu → trại năm 1975 → biểu đồ gần một nửa → footage móng → câu hỏi. Hook là đối chiếu khởi đầu nhỏ/kết quả lớn, không mở bằng định nghĩa ngành.',
      'Câu hỏi hiện tại → sổ tay cú → phạm vi dữ liệu → máy bay → trại → Tippi. Caveat nằm sau hook. Máy bay hiện đại chỉ minh họa, không là tư liệu 1975.',
      'Tippi dạng silhouette trên nền kem → ba nghề hiện lần lượt → footage làm móng → cảnh thợ dạy → thẻ Dusty. Chuyển từ tiểu sử sang hành động giúp người học nghề.',
      '20 người cuối tuần → học/thi/tìm việc lần lượt → ba số 20 trên nền lưới → cú chốt hạt giống → điều kiện vào nghề. Con số được nhắc lại thành một nhịp payoff.',
      'Vốn ít → một người giới thiệu ba người rồi nhiều người → tên cơ chế vốn xã hội → phố nhiều nghề. Cần quan hệ nối hiện theo lời, không bày cả sơ đồ từ đầu.',
      'Nghề người quen → footage trong tiệm → cú phủ nền mờ → salon trước 1970. Nêu cơ chế mạng lưới rồi đổi sang cơ chế mô hình dịch vụ.',
      'Shopping/walk-in → cú hỏi giá rẻ có lỗ → nhà hàng so cơm bình dân → 2 triệu/2,8 triệu → làm móng → lịch trước/sau. Phép tính là doanh thu ví dụ, chưa chứng minh lợi nhuận.',
      'Lịch đến 2–3 tuần → footage khách đa dạng → phố đông người → checklist mở tiệm → footage minh họa hệ sinh thái → sơ đồ trường dạy nghề.',
      'Thêm phân phối/báo/sang tiệm quanh cửa hàng → cú chốt gọi người quen → footage làng nghề → sơ đồ chuỗi gốm. Dùng ví dụ gần người Việt để giải thích cụm ngành.',
      'Làng nghề phân tán → cú hỏi lớn cỡ nào → tỷ lệ 45–51%, California ~80% → hai ước lượng quy mô chi tiêu. Giữ phạm vi và nguồn của từng tỷ lệ riêng.',
      'Giải thích thống kê chênh → UCLA 2018: nữ, sinh ngoài Mỹ → cú nhưng → thu nhập thấp. Không suy diễn các số mẫu thành sự thật đã được nghiên cứu độc lập.',
      'Dễ vào nghề thành điểm yếu → cùng con phố xuất hiện thêm tiệm → số tiệm gấp 4/số khách không gấp 4. Liên tục không gian giúp người xem hiểu cạnh tranh.',
      'Biển giảm giá và tặng dịch vụ → chi phí vẫn phải trả → giới hạn hai bàn tay/thời gian → đồ thị xuống đáy → footage báo in. Mọi thay đổi giá phải nhìn thấy.',
      'Báo chí/kiểm tra → cân bị phản bác/vi phạm → gánh nặng lên người làm → đếm tiền → sơ đồ chi tiêu. Hình máy in minh họa báo chí, không là tài liệu điều tra gốc.',
      'Tiền luân chuyển → footage phố → gửi về quê → đồ thị kiều hối → bàn tay → đóng cửa 2020. Cần kiểm tra mũi tên kiều hối của mẫu, không bê nguyên hướng sai.',
      'Đóng cửa, tiền thuê → móng dán/đồng hồ → salon bán trải nghiệm → footage chăm sóc → cú giải thích lý do quay lại. Nêu hành vi thay đổi thay vì chỉ nói khủng hoảng.',
      'Cú chốt → dãy quán nhân rộng, sang nhượng → ba câu hỏi → câu 1 và 2. Nối bài học Mỹ với quyết định mở quán ở Việt Nam, không thêm một chủ đề rời.',
      'Ba câu hỏi hiện dần → câu chốt một cái nghề → trở về trại 20 người → cú và đăng ký. Kết vòng câu chuyện trước CTA.',
      'Cú/đăng ký/mời bình luận → lời chào → giữ kết. Mẫu có ít biến đổi hình ở đuôi; phim mới không kéo đuôi để lấp thời lượng.'
    ]
    lines=['# Bóc tách toàn thời lượng — 19 khối liên tiếp','',
      'Phạm vi quan sát: toàn bộ 550 ảnh mẫu 1 Hz đã xem; lời là ASR. Không thay thế xem/nghe AV liên tục. Khối MP4 cắt stream-copy gần 30 giây theo keyframe, có thể lệch biên nominal; tên block không phải shot boundary chính xác.','']
    blocks=[]
    for i,note in enumerate(notes):
        a=i*30;b=min((i+1)*30,meta['durationSeconds'])
        rows=[r for r in transcript['segments'] if r['start']<b and r['end']>a]
        text=' '.join(r['text'].strip() for r in rows)
        blocks.append({'index':i,'from':a,'to':b,'visualObservation':note,'asrSegments':rows})
        lines += [f'## {a//60:02d}:{a%60:02d}–{int(b)//60:02d}:{int(b)%60:02d}', '',note,'',f'[Khối AV](segments/block-{i:02d}.mp4) · [Bảng hình](sheets/{a:04d}-{min(a+29,549):04d}.jpg)','',f'**Lời ASR, có thể sai:** {text}','']
    (OUT/'BLOCK-BY-BLOCK.md').write_text('\n'.join(lines),encoding='utf-8');save('blocks.json',blocks)
    # Quantize an evenly spaced frame sample; colors are JPEG/video estimates.
    images=sorted((OUT/'frames').glob('*.jpg'))[::10]
    pixels=np.concatenate([np.asarray(Image.open(p).resize((160,90))).reshape(-1,3) for p in images])
    sample=Image.fromarray(pixels.reshape(-1,160,3).astype(np.uint8)).quantize(colors=10)
    pal=sample.getpalette();counts=sample.getcolors()
    colors=[{'hex':'#'+''.join(f'{c:02x}' for c in pal[idx*3:idx*3+3]),'share':round(count/len(pixels),4)} for count,idx in sorted(counts,reverse=True)]
    (src/'palette.json').write_text(json.dumps({'method':'Pillow median-cut, 10 colors, frames every 10 nominal seconds, resized 160x90','scope':'Encoded video estimates including footage/text, not original brand swatches','colors':colors},indent=2),encoding='utf-8')
    words=[w for r in transcript['segments'] for w in r['words']]
    rates=[]
    for i in range(19):
        start=i*30;end=min(start+30,meta['durationSeconds']);ws=[w for w in words if start<=w['start']<end]
        rates.append({'from':start,'to':end,'asrTokens':len(ws),'tokensPerMinute':round(len(ws)/(end-start)*60,1)})
    gaps=[{'after':a['end'],'duration':round(b['start']-a['end'],3)} for a,b in zip(words,words[1:]) if b['start']-a['end']>=.3]
    examples=[]
    for label,a,b in [('story',3,11.5),('number-payoff',101.5,107.6),('question',183.7,187.8),('statistics',277,286.8),('three-questions',499,523.5)]:
        dest=OUT/f'audio-examples/{label}-mixed.wav';ff('-ss',a,'-i',OUT/'source/reference.mp4','-t',b-a,'-vn','-ac','1','-ar','48000',dest)
        examples.append({'label':label,'start':a,'end':b,'file':str(dest.relative_to(ROOT)),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'asrText':' '.join(w['text'] for w in words if a<=w['start']<b),'warning':'Mixed reference, not isolated narration. ASR text may be wrong.'})
    voice={'status':'reference-study-only; no clone generated','totalAsrTokens':len(words),'wholeFilmTokensPerMinute':round(len(words)/meta['durationSeconds']*60,1),'tokenCaveat':'ASR word units are not standard linguistic words/syllables; rates include pauses and may include ASR errors.','rates':rates,'gapsAtLeast300ms':gaps,'examples':examples,'loudnessMixed':{'integratedLUFS':-14.62,'truePeakDbtp':-1.25,'LRA':2.4},'auditoryReview':'Not directly listened; timbre, accent, similarity and separation quality unverified.'}
    save('voice-study.json',voice)
    print('FINALIZED',len(blocks),'blocks',len(words),'ASR units',voice['wholeFilmTokensPerMinute'],'units/min',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('phase',choices=['prepare','visual','asr','audio','finalize']);args=p.parse_args()
    globals()[args.phase]()

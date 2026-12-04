"""Package the Samsung master and verify actual encoded video, audio and owl."""
import argparse,hashlib,json,re,shutil,subprocess,math
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
ROOT=Path(__file__).resolve().parents[2];B=ROOT/'videos/2026-11-24-samsung-kiem-tien';PUB=ROOT/'workflows/reference-video/cinematic/public/samsung-film';FF=imageio_ffmpeg.get_ffmpeg_exe();VIDEO=B/'exports/Samsung-kiem-tien-16x9.mp4'
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def material():
 plan=json.loads((B/'timeline.json').read_text(encoding='utf-8'));fonts=PUB/'fonts'
 backdrop=Image.open(PUB/'media/samsung-camera.jpg').convert('RGB');w,h=backdrop.size;backdrop=backdrop.crop((0,0,w,min(h,w*9/16))).resize((1280,720));backdrop=ImageEnhance.Brightness(backdrop).enhance(.53)
 variants=[]
 for i,lines in enumerate([['SAMSUNG KIẾM TIỀN','TỪ ĐÂU?'],['3 THÁNG','VƯỢT CẢ NĂM']]):
  im=backdrop.copy().convert('RGBA');overlay=Image.new('RGBA',im.size);d=ImageDraw.Draw(overlay)
  for y in range(720):d.line((0,y,1280,y),fill=(11,26,48,round(110*(y/720)**1.6)))
  d.line((0,0,1280,0),fill='#FFD400',width=22)
  for y in range(360):
   a=round(255*(1-y/360));d.line((0,y,0,y+1),fill=(255,212,0,a),width=22);d.line((1279,y,1279,y+1),fill=(255,212,0,a),width=22)
  im=Image.alpha_composite(im,overlay);owl=Image.open(PUB/'owl'/('06-idea.png' if i==0 else '04-surprised.png')).convert('RGBA');owl.thumbnail((340,370));owl=owl.resize((round(owl.width*1.5),round(owl.height*1.5)));im.alpha_composite(owl,(25,280))
  d=ImageDraw.Draw(im)
  for j,line in enumerate(lines):
   size=78 if j else 57
   while True:
    font=ImageFont.truetype(str(fonts/'Montserrat-Black.ttf'),size)
    if d.textbbox((0,0),line,font=font)[2]<960:break
    size-=1
   d.text((780,500+j*110),line,font=font,anchor='mm',fill='white' if j==0 else '#FFD400',stroke_width=4,stroke_fill='#0B1A30')
  if i==1:d.text((1260,110),'Quý I/2026 · so cả năm 2025',font=ImageFont.truetype(str(fonts/'BeVietnamPro-Bold.ttf'),24),anchor='ra',fill='white')
  p=B/'exports'/f'thumbnail-{i+1}.jpg';im.convert('RGB').save(p,quality=94);variants.append(Image.open(p))
 sheet=Image.new('RGB',(1280,1440));sheet.paste(variants[0],(0,0));sheet.paste(variants[1],(0,720));sheet.save(B/'exports/thumbnail-options.jpg',quality=91)
 chapters=[]
 names={1:'Ba tháng vượt một năm',2:'Samsung bán những gì?',3:'Động cơ lợi nhuận ở đâu?',4:'AI cần bộ nhớ ra sao?',5:'Giá, chi phí và phần lãi',6:'Sản xuất và khách hàng',7:'Điều kiện có thể đổi',8:'Trả lời câu mở'}
 seen=set()
 for s in plan['scenes']:
  if s['chapter'] not in seen:seen.add(s['chapter']);t=round(s['start']);chapters.append(f'{t//60:02}:{t%60:02} {names[s["chapter"]]}')
 sources=[('Kết quả quý I/2026','https://news.samsung.com/global/samsung-electronics-announces-first-quarter-2026-results'),('Kết quả cả năm 2025','https://news.samsung.com/global/samsung-electronics-announces-fourth-quarter-and-fy-2025-results'),('Kết quả quý III/2026','https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results'),('BCTC hợp nhất quý I/2026 đã soát xét','https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_con_quarter01_all.pdf'),('BCTC hợp nhất năm2025 đã kiểm toán','https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2025_con_quarter04_all.pdf'),('BCTC hợp nhất quý III/2026 đã soát xét, tiếng Hàn','https://images.samsung.com/kdp/ir/financial-info/2026/2026_con_quarter03_all.pdf'),('HBM và di chuyển dữ liệu','https://semiconductor.samsung.com/news-events/tech-blog/part-1-the-evolution-of-ai-and-ai-chips-and-the-hbm-that-powers-them/')]
 seo='TIÊU ĐỀ ĐỀ XUẤT\nSamsung kiếm tiền thế nào? Vì sao 3 tháng lãi hơn cả năm trước?\nSamsung: Động cơ lợi nhuận phía sau chiếc điện thoại\nVì sao quý I/2026 của Samsung vượt cả năm 2025?\n\nMÔ TẢ\nTheo Cú Đèn đi từ quầy điện thoại tới xưởng linh kiện và máy chủ AI để hiểu Samsung Electronics kiếm tiền từ đâu. So sánh lãi hoạt động quý I/2026 với cả năm 2025, tách rõ kết quả công bố và mô hình giá–chi phí giả định. Cập nhật kết quả đến quý III/2026.\n\nGiọng đọc và nhân vật Cú Đèn được tạo bằng AI. Nội dung do đội biên tập OVA nghiên cứu và chịu trách nhiệm.\nNội dung mang tính chia sẻ góc nhìn, không phải lời khuyên đầu tư.\n\nNỘI DUNG\n'+'\n'.join(chapters)+'\n\nNGUỒN\n'+'\n'.join(n+': '+u for n,u in sources)+'\n\nTƯ LIỆU\nPexels: Thirdman, Video Kickstarter, ALL IZ Well, Dima Krivoy; ảnh Samsung: Imad Clicks. Nhân vật và giao dịch mô phỏng không đại diện nhân viên hay hợp đồng thật.\n'+(B/'audio/CREDITS.txt').read_text(encoding='utf-8')+'\n▶ Xem trước: [điền link video đã đăng]\n▶ Xem tiếp: [điền link video đã đăng]\n\n#Samsung #CuDen #OVA #KinhTe #BanDan\nTHẺ\nSamsung, Samsung Electronics, Cú Đèn, OVA, kinh tế dễ hiểu, bán dẫn, bộ nhớ, HBM, AI, lợi nhuận, mô hình kinh doanh\n\nBÌNH LUẬN GHIM\nTrong quý được phân tích, bạn từng nghĩ điện thoại hay bộ nhớ tạo phần lãi lớn hơn? Kể mình nghe, và để lại một chữ “tiếp” nếu muốn mở thêm cánh cửa phía sau một thương hiệu khác.\n\nGHI CHÚ\nChưa đăng. Thumbnail/tiêu đề là phương án sản xuất, chưa được người dùng lựa chọn. Kiểm lại yêu cầu công khai AI của nền tảng ở thời điểm đăng.\n'
 (B/'exports/SEO.txt').write_text(seo,encoding='utf-8')
 (B/'research/SOURCES.md').write_text('# Nguồn Samsung\n\n'+'\n'.join(f'- [{n}]({u})' for n,u in sources)+'\n\nSố liệu chính được đối chiếu bản soát xét/kiểm toán: qa/source-values.json. Nguồn cell trên hình là bản trình bày kết quả với tên tệp/trang ghi trong assets/evidence.json. Không đồng nhất trang bản trình bày với trang BCTC.\n\nGiới hạn: DS không phải lợi nhuận riêng HBM; MX/NW là số gộp công bố doanh nghiệp; lợi nhuận hoạt động khác dòng tiền và lợi nhuận ròng. Số minh họa 100/80/20 và120/80/40 không phải số liệu Samsung.\n\nFootage nguồn Pexels là minh họa bối cảnh/thao tác chung, không phải cơ sở hay giao dịch Samsung. Ảnh camera điện thoại được trang nguồn nhận diện là Samsung, không được gán thành model hoặc hoạt động bán hàng năm2026. Quyền nguồn/media/SFX ghi từng asset trong manifest; ảnh báo cáo là trích dẫn bằng chứng, không khẳng định có giấy phép tái phân phối toàn báo cáo.\n',encoding='utf-8')
 print('Created 2 horizontal thumbnail options, chaptered SEO and source dossier.',flush=True)
def mux():
 p=json.loads((B/'timeline.json').read_text(encoding='utf-8'));duration=p['durationFrames']/30
 picture=B/'renders/Samsung-picture-16x9.mp4'
 if (B/'qa/bounded-repair.json').exists():
  receipt=json.loads((B/'qa/bounded-repair.json').read_text(encoding='utf-8'))
  if receipt['originalSHA256']==sha(picture):picture=Path(receipt['final'])
 r=subprocess.run([FF,'-hide_banner','-y','-i',str(picture),'-i',str(B/'audio/final-mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(duration),'-movflags','+faststart',str(VIDEO)],capture_output=True,text=True,encoding='utf-8',errors='replace');(B/'qa/mux.log').write_text(r.stderr,encoding='utf-8');r.check_returncode();print('MUXED',VIDEO,flush=True)
def qa():
 p=json.loads((B/'timeline.json').read_text(encoding='utf-8'));cap=cv2.VideoCapture(str(VIDEO));w,h,fps,n=int(cap.get(3)),int(cap.get(4)),cap.get(5),int(cap.get(7));assert (w,h)==(1920,1080) and abs(fps-30)<.01 and n==p['durationFrames'],(w,h,fps,n)
 templates={}
 for scene in p['scenes']:
  for pc in scene['poseCues']:
   name=pc['pose']
   if name in templates:continue
   src=cv2.imread(str(PUB/'owl'/(name+'.png')),cv2.IMREAD_UNCHANGED);ih,iw=src.shape[:2];scale=min(255/iw,300/ih);rw,rh=round(iw*scale),round(ih*scale);im=cv2.resize(src,(rw,rh),interpolation=cv2.INTER_LINEAR);x=45+round((255-rw)/2);y=750+round((300-rh)/2)
   alpha=cv2.erode((im[:,:,3]>240).astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool);mask=alpha&(np.max(im[:,:,:3],axis=2)>160)&(np.sum(im[:,:,:3].astype(np.int32),axis=2)>250);ys,xs=np.where(mask);ys,xs=ys[::4],xs[::4];templates[name]=(x,y,ys,xs,im[ys,xs,:3].astype(np.float32))
 idx=0;sceneIndex=0;errors=[];motion=[];previous=None;firstLast={0,n-1};selected=set(firstLast)
 for s in p['scenes']:
  for f in [.05,.3,.6,.9]:selected.add(min(n-1,round((s['start']+f*s['duration'])*30)))
 for s in p['scenes'][1:]:
  boundary=round(s['start']*30);selected.update([boundary-1,boundary,boundary+7])
 framesDir=B/'qa/final-frames';framesDir.mkdir(exist_ok=True)
 while True:
  ok,f=cap.read()
  if not ok:break
  now=idx/30
  while sceneIndex+1<len(p['scenes']) and now>=p['scenes'][sceneIndex+1]['start']:sceneIndex+=1
  s=p['scenes'][sceneIndex];local=now-s['start'];pc=next((q for q in reversed(s['poseCues']) if local>=q['time']),s['poseCues'][0]);x,y,ys,xs,expected=templates[pc['pose']];actual=f[y+ys,x+xs,:].astype(np.float32);errors.append(float(np.mean(np.abs(actual-expected))))
  if idx in selected:cv2.imwrite(str(framesDir/f'{idx:06}.jpg'),f,[cv2.IMWRITE_JPEG_QUALITY,92])
  if idx%30==0:
   small=cv2.resize(f,(192,108));diff=None if previous is None else float(np.mean(np.abs(small.astype(np.float32)-previous.astype(np.float32))));motion.append(dict(second=idx/30,meanDifference=diff));previous=small
  idx+=1
  if idx%3000==0:print('QA FRAMES',idx,'/',n,flush=True)
 cap.release();assert idx==n
 r=subprocess.run([FF,'-hide_banner','-i',str(VIDEO),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace');(B/'qa/audio-loudness.log').write_text(r.stderr,encoding='utf-8');r.check_returncode()
 summary=r.stderr[r.stderr.rfind('Summary:'):];loud=float(re.findall(r'I:\s*(-?[0-9.]+) LUFS',summary)[-1]);peak=float(re.findall(r'Peak:\s*(-?[0-9.]+) dBFS',summary)[-1]);assert -17<=loud<=-15 and peak<=-4,(loud,peak)
 # Decode both streams completely, treating bitstream corruption as failure.
 r=subprocess.run([FF,'-v','error','-xerror','-i',str(VIDEO),'-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace');(B/'qa/full-decode.log').write_text(r.stderr,encoding='utf-8');r.check_returncode()
 result=dict(file=str(VIDEO),sha256=sha(VIDEO),width=w,height=h,fps=fps,frames=n,duration=n/fps,fullDecode=True,integratedLUFS=loud,truePeakDBTP=peak,owlPerFrame=dict(framesChecked=len(errors),brightOpaquePixelMeanErrorMax=max(errors),p99=float(np.percentile(errors,99)),framesOver28=sum(e>28 for e in errors),method='Compare bright opaque interior pixels from the expected pose; not full image/aesthetic review.'),savedReviewFrames=len(selected),reviewLimits=['ASR alignment and sampled frames are not continuous AV listening.','Source interval/logo visual review is sampled, not exhaustive per-pixel semantic clearance.','No user aesthetic or subjective voice similarity approval.'])
 save(B/'qa/final-qa.json',result);save(B/'qa/motion-1hz.json',motion)
 if max(errors)>28:raise RuntimeError('Owl pixel correspondence needs review: '+str(max(errors)))
 print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
def pack():
 result=json.loads((B/'qa/final-qa.json').read_text(encoding='utf-8'));assert result['fullDecode'] and result['owlPerFrame']['framesOver28']==0
 assert result['sha256']==sha(VIDEO),'QA must correspond to the exact delivered master'
 for src,name in [(B/'script.txt','Kich-ban.txt'),(B/'research/SOURCES.md','NGUON.md')]:shutil.copy2(src,B/'exports'/name)
 snapshot=B/'source-snapshot';snapshot.mkdir(exist_ok=True)
 for src in [ROOT/'workflows/reference-video/samsung_content.py',ROOT/'workflows/reference-video/samsung_production.py',ROOT/'workflows/reference-video/samsung_sound.py',ROOT/'workflows/reference-video/samsung_delivery.py',ROOT/'workflows/reference-video/samsung_patch.py',ROOT/'workflows/reference-video/cinematic/src/samsung-film/index.tsx',ROOT/'workflows/reference-video/cinematic/src/samsung-film-entry.tsx',ROOT/'workflows/reference-video/cinematic/scripts/render-samsung-film.mjs',B/'timeline.json',B/'content.json']:
  dest=snapshot/src.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
 output=Path('C:/Users/tyranno/Documents/output/Samsung-kiem-tien-r01');output.mkdir(parents=True,exist_ok=True);receipts=[]
 for src in B.joinpath('exports').iterdir():
  if src.is_file():
   dest=output/src.name
   if dest.exists() and sha(dest)!=sha(src):raise RuntimeError('Preserve existing delivery '+str(dest))
   shutil.copy2(src,dest);assert sha(dest)==sha(src);receipts.append(dict(file=src.name,bytes=src.stat().st_size,sha256=sha(src)))
 shutil.copy2(B/'qa/FINAL-QA.md',output/'FINAL-QA.md');save(B/'qa/delivery-receipt.json',dict(output=str(output),files=receipts,status='Delivered for user review; no publication or aesthetic approval.'))
 print('DELIVERED',output,flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('stage',choices=['material','mux','qa','pack']);globals()[parser.parse_args().stage]()

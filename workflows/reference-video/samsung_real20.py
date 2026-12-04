"""Semantic footage revision over preserved r02 frames; no new narration."""
import argparse,json,shutil,hashlib,subprocess,math
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2];OLD=ROOT/'videos/2026-11-24-samsung-kiem-tien/r02-energy';B=OLD.parent/'r03-real20';PUB=ROOT/'workflows/reference-video/cinematic/public/samsung-energy';FF=imageio_ffmpeg.get_ffmpeg_exe();VIDEO=B/'exports/Samsung-r03-16x9.mp4'
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sheet(items,path,cols=4,w=400):
 h=round(w*9/16);im=Image.new('RGB',(cols*w,((len(items)+cols-1)//cols)*(h+30)),'#112039');d=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
 for i,(frame,text) in enumerate(items):
  x=i%cols*w;y=i//cols*(h+30)
  if isinstance(frame,Path):frame=cv2.imread(str(frame))
  im.paste(Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)).resize((w,h)),(x,y));d.text((x+5,y+h+5),text,font=font,fill='white')
 im.save(path,quality=94)
def readframe(cap,i):
 cap.set(cv2.CAP_PROP_POS_FRAMES,i);ok,f=cap.read();assert ok,(i,cap.get(7));return f
def prepare():
 for folder in ['renders','exports','audio','source-snapshot']:(B/folder).mkdir(exist_ok=True)
 for name in ['script.txt','loi-doc.txt','loi-phu-de.txt','timeline.json','shot-list.json']:shutil.copy2(OLD/name,B/name)
 p=load(B/'timeline.json');p['liveWindows']=load(B/'media-windows.json');p['revision']='r03 live-action20%, exact narration/frame clock retained';save(B/'timeline.json',p)
 (B/'TREATMENT.md').write_text('''# r03: footage đời thực20% bám đúng lời

Người dùng trực tiếp yêu cầu khoảng20% footage đời thực, khớp lời. Giữ bản r02, giọng/lời236,7667giây và16:9. Không TTS mới.20window1422frames/47,4s/20,0197%; ảnh/report không tính vào tỷ lệ. Footage full/inset ghi riêng. Cảnh thiếu hàng, chia tiền và kiểm/nhận linh kiện vẫn được giữ. Stock chỉ minh họa chủ thể/thao tác chung, không gán thànhSamsung/HBM/cơ sở/giao dịch thật.

OpenCV/FFmpeg ghép footage trên frame r02. Giữ nguyên decodedbase ngoàiwindow trước encode, cóhashkiểm; CúĐèn theo cùngtimeline/pose/neo. Nguồn/đơn vị/quyền/hash/crop ởmanifest, lời/time ởmedia-windows.json. Khi footage che thao tác mô phỏng, hạ Foley của thao tác bị che; giữ voice/music. Không lấy sốwindow thay chất lượng hoặc duyệt người dùng.
''',encoding='utf-8')
 print('PREPARED',len(p['liveWindows']),'windows',flush=True)
def cropped_samples():
 p=load(B/'timeline.json');assets=load(B/'assets/media-manifest.json');items=[];checks=[]
 for w in p['liveWindows']:
  cap=cv2.VideoCapture(assets[w['asset']]['path']);frames=[]
  for f in [0,w['frames']//2,w['frames']-1]:
   im=readframe(cap,round(w['sourceOffset']*30)+f);frames.append(im);items.append((im,f"{w['id']} {w['asset']} src{w['sourceOffset']+f/30:.2f}s"))
  cap.release();diff=float(np.mean(np.abs(cv2.resize(frames[0],(192,108)).astype(float)-cv2.resize(frames[-1],(192,108)).astype(float))));checks.append(dict(id=w['id'],sourceStart=w['sourceOffset'],sourceEnd=w['sourceOffset']+w['duration'],firstLastMeanDifference=diff))
 for i in range(3):sheet(items[i*21:(i+1)*21],B/'qa'/f'cropped-selected-{i+1}.jpg',3,480)
 save(B/'qa/source-movement-samples.json',checks);print('SAMPLED',len(items),'source frames',flush=True)
def render():
 p=load(B/'timeline.json');windows=p['liveWindows'];assets=load(B/'assets/media-manifest.json');n=p['durationFrames'];cap=cv2.VideoCapture(str(OLD/'exports/Samsung-r02-16x9.mp4'));dest=B/'renders/Samsung-real20-picture.mp4'
 proc=subprocess.Popen([FF,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-threads','2','-pix_fmt','yuv420p','-video_track_timescale','90000',str(dest)],stdin=subprocess.PIPE,stderr=(B/'qa/render-ffmpeg.log').open('wb'))
 font=ImageFont.truetype(str(PUB/'fonts/BeVietnamPro-Bold.ttf'),26);overlayCache={};owlCache={};sceneIndex=0;active=None;footCap=None;counts=dict(full=0,inset=0,unchanged=0);hashBase=hashlib.sha256();hashOutput=hashlib.sha256();samples=[];selected={0,n-1}
 for w in windows:selected.update([max(0,w['fromFrame']-1),w['fromFrame'],w['fromFrame']+min(6,w['frames']-1),w['fromFrame']+w['frames']//2,w['toFrame']-1,min(n-1,w['toFrame'])])
 (B/'qa/render-frames').mkdir(exist_ok=True)
 for i in range(n):
  ok,frame=cap.read();assert ok,i
  while sceneIndex+1<len(p['scenes']) and i>=round(p['scenes'][sceneIndex+1]['start']*30):sceneIndex+=1
  scene=p['scenes'][sceneIndex];local=(i-round(scene['start']*30))/30;w=next((w for w in windows if w['fromFrame']<=i<w['toFrame']),None)
  if w:
   if active!=w['id']:
    if footCap is not None:footCap.release()
    footCap=cv2.VideoCapture(assets[w['asset']]['path']);footCap.set(cv2.CAP_PROP_POS_FRAMES,round(w['sourceOffset']*30));active=w['id']
   ok,foot=footCap.read();assert ok,('footage end',w,i)
   if foot.shape[:2]!=(1080,1920):foot=cv2.resize(foot,(1920,1080),interpolation=cv2.INTER_AREA)
   if w['layout']=='full':frame=foot;counts['full']+=1
   else:
    x,y,ww,hh=850,150,400,225;frame[y:y+hh,x:x+ww]=cv2.resize(foot,(ww,hh),interpolation=cv2.INTER_AREA);cv2.rectangle(frame,(x-3,y-3),(x+ww+3,y+hh+3),(48,26,11),3);counts['inset']+=1
   pose=next((q['pose'] for q in reversed(scene['poseCues']) if local>=q['time']),scene['poseCues'][0]['pose'])
   if pose not in owlCache:
    owl=cv2.imread(str(PUB/'owl'/(pose+'.png')),cv2.IMREAD_UNCHANGED);h,ww=owl.shape[:2];sc=min(255/ww,300/h);ow,oh=round(ww*sc),round(h*sc);owl=cv2.resize(owl,(ow,oh),interpolation=cv2.INTER_LINEAR);owlCache[pose]=(owl,45+round((255-ow)/2),750+round((300-oh)/2))
   if w['layout']=='full':
    owl,x,y=owlCache[pose];h,ww=owl.shape[:2];alpha=owl[:,:,3:4].astype(np.float32)/255;roi=frame[y:y+h,x:x+ww];frame[y:y+h,x:x+ww]=(owl[:,:,:3]*alpha+roi*(1-alpha)).astype(np.uint8)
   label=w['label']
   if label not in overlayCache:
    box=Image.new('RGBA',(900,58));d=ImageDraw.Draw(box);tw=d.textbbox((0,0),label,font=font)[2];d.rounded_rectangle((0,0,tw+28,52),radius=7,fill='#0B1A30');d.text((14,8),label,font=font,fill='#FFFDF5');overlayCache[label]=np.array(box)[:,:tw+30]
   over=overlayCache[label];h,ww=over.shape[:2];x=1860-ww;y=990;aa=over[:,:,3:4].astype(np.float32)/255;frame[y:y+h,x:x+ww]=(over[:,:,:3][:,:,::-1]*aa+frame[y:y+h,x:x+ww]*(1-aa)).astype(np.uint8)
  else:
   counts['unchanged']+=1;raw=frame.tobytes();hashBase.update(raw);hashOutput.update(raw)
  if i in selected:
   file=B/'qa/render-frames'/f'{i:06}.jpg';cv2.imwrite(str(file),frame,[cv2.IMWRITE_JPEG_QUALITY,93]);samples.append((file,f'frame{i} /{i/30:.3f}s'))
  proc.stdin.write(frame.tobytes())
  if i%900==0:print('COMPOSITE',i,'/',n,flush=True)
 cap.release()
 if footCap is not None:footCap.release()
 proc.stdin.close();assert proc.wait()==0;assert counts['full']+counts['inset']==1422 and counts['unchanged']==n-1422
 receipt=dict(totalFrames=n,liveFrames=1422,liveSeconds=1422/30,livePercent=1422/n*100,fullFrameLiveSeconds=counts['full']/30,insetLiveSeconds=counts['inset']/30,counts=counts,outsideWindowBaseSHA256=hashBase.hexdigest(),outsideWindowOutputSHA256=hashOutput.hexdigest(),outsideWindowPreEncodeIdentical=hashBase.hexdigest()==hashOutput.hexdigest(),baseSHA256=sha(OLD/'exports/Samsung-r02-16x9.mp4'),scope='Decodedbase retained outside windows before encoding; compression may change final pixels. Temporal coverage, not area-weighted. No photo/report counted.')
 save(B/'qa/coverage.json',receipt)
 for i in range(4):
  if samples[i*32:(i+1)*32]:sheet(samples[i*32:(i+1)*32],B/'qa'/f'composite-seams-{i+1}.jpg')
 print('RENDERED',json.dumps(receipt),flush=True)
def mix():
 from samsung_sound import decode,write,ff
 p=load(B/'timeline.json');n=round(p['durationFrames']/30*48000);voice=decode(OLD/'audio/voice-normalized.wav')[:n];music=decode(OLD/'audio/music-bed.wav')[:n];fx=decode(OLD/'audio/sfx-stem.wav')[:n];gain=np.ones(n,dtype=np.float32)
 for w in p['liveWindows']:
  if w['layout']!='full':continue
  a=round(w['start']*48000);z=round(w['end']*48000);gain[a:z]=0;k=960;gain[max(0,a-k):a]=np.minimum(gain[max(0,a-k):a],np.linspace(1,0,min(k,a)));gain[z:min(n,z+k)]=np.minimum(gain[z:min(n,z+k)],np.linspace(0,1,min(k,n-z)))
 fx*=gain[:,None];write(B/'audio/sfx-stem.wav',fx);write(B/'audio/mix-raw.wav',voice+music+fx);ff('-i',B/'audio/mix-raw.wav','-af','loudnorm=I=-16:TP=-5:LRA=8','-ar','48000','-ac','2',B/'audio/final-mix.wav');save(B/'audio/audio-revision.json',dict(voiceSHA256=sha(OLD/'audio/voice-normalized.wav'),voiceChanged=False,newTTS=False,timeStretch=False,musicChanged=False,sfxRevision='Simulation Foley muted under full-frame live footage;20ms edgefades. Insets retain native pictured-action Foley; new final normalization.'))
 print('MIXED Foley for visible actions',flush=True)
def mux():
 r=subprocess.run([FF,'-v','error','-y','-i',str(B/'renders/Samsung-real20-picture.mp4'),'-i',str(B/'audio/final-mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(load(B/'timeline.json')['durationFrames']/30),'-movflags','+faststart',str(VIDEO)],capture_output=True);r.check_returncode();print('MUXED',VIDEO,flush=True)
def qa():
 import samsung_energy_delivery as d
 d.B=B;d.PUB=PUB;d.VIDEO=VIDEO;d.encoded_qa();p=load(B/'timeline.json');cap=cv2.VideoCapture(str(VIDEO));items=[]
 for w in p['liveWindows']:
  for i in [w['fromFrame'],w['fromFrame']+w['frames']//2,w['toFrame']-1]:items.append((readframe(cap,i),f"{w['id']} {w['asset']} {i/30:.3f}s"))
 cap.release()
 for k in range(3):sheet(items[k*21:(k+1)*21],B/'qa'/f'final-live-{k+1}.jpg',3,480)
 print('Final live intervals sampled',len(items),flush=True)
def pack():
 q=load(B/'qa/final-qa.json');assert q['sha256']==sha(VIDEO) and q['fullDecode'] and q['owlPerFrame']['framesOver28']==0
 for src in (OLD/'exports').iterdir():
  if src.suffix=='.mp4' or src.name=='FINAL-QA.md':continue
  shutil.copy2(src,B/'exports'/src.name)
 assets=load(B/'assets/media-manifest.json');windows=load(B/'media-windows.json');used=sorted({w['asset'] for w in windows})
 credits=['\n\n## Footage đời thực — bản r03\n','47,4 giây / 236,7667 giây = 20,0197% theo thời gian: 45,2 giây toàn khung và 2,2 giây ghép cùng mô phỏng. Ảnh tĩnh và báo cáo không tính vào tỷ lệ.\n','Tất cả clip dưới đây minh họa thao tác/bối cảnh chung; không phải cơ sở, nhân viên, sản phẩm được xác minh hay giao dịch Samsung. CPU không được dùng làm hình bộ nhớ/HBM; quan sát mạch không phải kiểm định HBM.\n']
 for key in used:
  a=assets[key];credits.append(f"- [{key} — {a['creator']}]({a['sourceURL']}); [{a['license']}]({a['licenseURL']}); kiểm nguồn 24/11/2026.\n")
 credits.append('\nMốc cắt, câu thoại, phạm vi minh họa và hash: footage-windows.json, footage-assets.json. Nguồn gốc được lưu trong dự án; không phân phối lại clip stock độc lập.\n')
 with (B/'exports/NGUON.md').open('a',encoding='utf-8') as f:f.write(''.join(credits))
 seo=B/'exports/SEO.txt';s=seo.read_text(encoding='utf-8');s=s.replace('Pexels: Thirdman, Video Kickstarter, ALL IZ Well, Dima Krivoy; ảnh Samsung: Imad Clicks.','Pexels footage r03: Thirdman, ALL IZ Well, Dima Krivoy, Joshua Malic, Tima Miroshnichenko, kaboompics; ảnh thumbnail Samsung: Imad Clicks. Chi tiết liên kết/quyền trong NGUON.md.');seo.write_text(s,encoding='utf-8')
 shutil.copy2(B/'media-windows.json',B/'exports/footage-windows.json');shutil.copy2(B/'assets/media-manifest.json',B/'exports/footage-assets.json')
 shutil.copy2(B/'qa/FINAL-QA.md',B/'exports/FINAL-QA.md');shutil.copy2(B/'qa/coverage.json',B/'exports/footage-coverage.json')
 for src in [Path(__file__).resolve(),B/'timeline.json',B/'media-windows.json',B/'assets/media-manifest.json']:
  dst=B/'source-snapshot'/src.relative_to(ROOT);dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
 output=Path('C:/Users/tyranno/Documents/output/Samsung-kiem-tien-r03');output.mkdir(parents=True,exist_ok=True);rec=[]
 for src in (B/'exports').iterdir():
  if not src.is_file():continue
  dst=output/src.name
  if dst.exists() and sha(dst)!=sha(src):raise RuntimeError('Preserve existing delivery '+str(dst))
  shutil.copy2(src,dst);assert sha(dst)==sha(src);rec.append(dict(file=src.name,sha256=sha(src),bytes=src.stat().st_size))
 save(B/'qa/delivery-receipt.json',dict(output=str(output),files=rec,status='r03 for user review, no publication/user aesthetic approval'));print('DELIVERED',output,flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['prepare','cropped_samples','render','mix','mux','qa','pack']);globals()[ap.parse_args().stage]()

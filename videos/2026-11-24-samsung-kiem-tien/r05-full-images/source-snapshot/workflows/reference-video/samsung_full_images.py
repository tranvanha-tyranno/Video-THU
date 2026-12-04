"""r05: complete report pages, smooth contain zoom; exact r04 sound/clock.

Only evidence intervals are rebuilt. Full original PDF pages are preserved;
display derivatives omit only the isolated corporate mark, never chart content.
"""
import argparse, json, shutil, subprocess, hashlib, math
from pathlib import Path
import fitz, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import samsung_real20 as util
ROOT=util.ROOT; PREV=util.B.parent/'r04-subtitles'; B=PREV.parent/'r05-full-images'; FF=util.FF; PUB=util.PUB
VIDEO=B/'exports/Samsung-r05-16x9.mp4';load=util.load;save=util.save;sha=util.sha;sheet=util.sheet
SPEC=[('annual','2025_4Q_conference_eng.pdf',5,'43.6T',188,279),('quarter','2026_1Q_conference_eng.pdf',5,'57.2T',279,369),('ds','2026_1Q_conference_eng.pdf',6,'53.7',1257,1441),('mx','2026_1Q_conference_eng.pdf',10,'2.8',1633,1812),('latest','2026_3Q_conference_eng.pdf',5,'107.4T',5673,5938)]

def prepare():
 for name in ['assets','qa','qa/preview-frames','qa/final-frames','renders','exports','review','source-snapshot']:(B/name).mkdir(parents=True,exist_ok=True)
 for name in ['timeline.json','captions.json','media-windows.json','script.txt','loi-doc.txt','loi-phu-de.txt']:shutil.copy2(PREV/name,B/name)
 plan=load(B/'timeline.json');manifest={}
 for key,fn,pn,term,a,z in SPEC:
  source=PREV.parent/'research'/fn;doc=fitz.open(source);page=doc[pn-1];r=page.search_for(term);assert len(r)==1,(key,r);rect=r[0]+(-7,-3,7,3)
  raw=B/'assets'/f'{key}-fullpage.png';page.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(raw)
  image=cv2.imread(str(raw));assert image.shape[:2]==(1620,2880)
  # Isolated source branding, outside title/data/axes. Preserve full page size.
  # A row-wise background sample also preserves the annual header's gradient.
  image[0:130,2500:2860]=np.median(image[0:130,2440:2480],axis=1).astype(np.uint8)[:,None,:]
  display=B/'assets'/f'{key}-display-fullpage.png';cv2.imwrite(str(display),image)
  manifest[key]=dict(sourcePDF=str(source),sourceSHA256=sha(source),page=pn,originalImage=str(raw),originalImageSHA256=sha(raw),displayImage=str(display),displaySHA256=sha(display),dimensions=[2880,1620],crop=None,sourceBoxPDF=list(rect),fromFrame=a,toFrame=z,label=plan['evidence'][key]['label'],source=plan['evidence'][key]['source'],unit=plan['evidence'][key]['unit'],brandTreatment=dict(rectPixels=[2500,0,2860,130],method='Row background continuation over isolated company wordmark; page bounds/data/title unchanged. Not a creator watermark. Original PDF/page retained.'))
 save(B/'assets/full-image-manifest.json',manifest)
 (B/'TREATMENT.md').write_text('''# r05 — ảnh đầy đủ thay crop hẹp

User rejected the narrow annual chart and requests this full-image rule for all future videos. DECISION: show all5 original report pages, aspect-correct and entirely within the1920×1080 frame, with a smooth zoom-in then zoom-out on each same complete page. No source-region crop and no chopped axes/columns. The existing no-logo constraint is retained by a separately recorded brand-only display treatment outside all data; source PDF/page bytes remain intact. Keep exact r04AAC,7103frame clock,100Vietnamese captions, continuous owl and47.4s live footage. Scope809evidenceframes only; retain decoded r04 pixels elsewhere before encoding and hash the untouched span. Preserve all earlier versions.
''',encoding='utf-8')
 print('PREPARED 5 full source pages /809frames',flush=True)

class Pages:
 def __init__(self):
  self.m=load(B/'assets/full-image-manifest.json');self.images={k:cv2.imread(v['displayImage']) for k,v in self.m.items()};self.font=ImageFont.truetype(str(PUB/'fonts/Baloo2-ExtraBold.ttf'),45);self.small=ImageFont.truetype(str(PUB/'fonts/BeVietnamPro-Bold.ttf'),24);self.header={};self.samples=[]
 def draw(self,frame,i):
  match=next(((k,v) for k,v in self.m.items() if v['fromFrame']<=i<v['toFrame']),None)
  if match is None:return frame,None
  key,m=match;u=(i-m['fromFrame'])/(m['toFrame']-m['fromFrame']-1)
  # Entire page remains contained, including at maximum zoom. One smooth arc.
  scale=.90+.10*math.sin(math.pi*u)**2;w=round(1456*scale);h=round(w*9/16);x=1120-w//2;y=550-h//2
  assert x>=350 and x+w<=1890 and y>=135 and y+h<=970
  out=np.empty_like(frame);out[:]=frame[100,100]
  # Preserve original expected owl, and actual Vietnamese caption pixels.
  out[:,0:330]=frame[:,0:330];out[980:1080,330:1920]=frame[980:1080,330:1920]
  img=cv2.resize(self.images[key],(w,h),interpolation=cv2.INTER_AREA);out[y:y+h,x:x+w]=img
  if key not in self.header:
   im=Image.new('RGBA',(1500,125));d=ImageDraw.Draw(im);d.text((0,0),m['label'],font=self.font,fill='#16345C');d.text((0,73),f"{m['source']} · trang PDF {m['page']} · {m['unit']}",font=self.small,fill='#16345C');self.header[key]=np.array(im)
  ov=self.header[key];aa=ov[:,:,3:4].astype(np.float32)/255;out[22:147,350:1850]=(ov[:,:,:3][:,:,::-1]*aa+out[22:147,350:1850]*(1-aa)).astype(np.uint8)
  r=m['sourceBoxPDF'];a=(x+round(r[0]/1440*w),y+round(r[1]/810*h));z=(x+round(r[2]/1440*w),y+round(r[3]/810*h));cv2.rectangle(out,a,z,(55,92,193),4,cv2.LINE_AA)
  return out,dict(key=key,frame=i,pageBounds=[x,y,x+w,y+h],boxBounds=[*a,*z],scale=scale)

def selected():
 result={0,7102}
 for _,_,_,_,a,z in SPEC:result.update([a-1,a,a+6,a+(z-a)//2,z-1,z])
 return sorted(result)

def preview():
 p=Pages();cap=cv2.VideoCapture(str(PREV/'exports/Samsung-r04-16x9.mp4'));items=[];geometry=[]
 for i in selected():
  im,receipt=p.draw(util.readframe(cap,i),i);file=B/'qa/preview-frames'/f'{i:06}.jpg';cv2.imwrite(str(file),im,[cv2.IMWRITE_JPEG_QUALITY,94]);items.append((im,f'f{i}/{i/30:.3f}s'))
  if receipt:geometry.append(receipt)
 cap.release()
 for k in range(math.ceil(len(items)/16)):sheet(items[k*16:(k+1)*16],B/'qa'/f'full-image-preview-{k+1}.jpg',4,480)
 save(B/'qa/preview-geometry.json',geometry);print('PREVIEWED',len(items),'frames',flush=True)

def render():
 p=Pages();cap=cv2.VideoCapture(str(PREV/'exports/Samsung-r04-16x9.mp4'));n=load(B/'timeline.json')['durationFrames'];untouchedBase=hashlib.sha256();untouchedOut=hashlib.sha256();count=0;geometry=[]
 proc=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-threads','4','-pix_fmt','yuv420p','-video_track_timescale','90000',str(B/'renders/Samsung-full-images-picture.mp4')],stdin=subprocess.PIPE,stderr=(B/'qa/render.log').open('wb'))
 for i in range(n):
  ok,base=cap.read();assert ok,i;out,receipt=p.draw(base,i)
  if receipt:count+=1;geometry.append(receipt)
  else:untouchedBase.update(base.tobytes());untouchedOut.update(out.tobytes())
  proc.stdin.write(out.tobytes())
  if i%900==0:print('FULL IMAGE RENDER',i,'/',n,flush=True)
 cap.release();proc.stdin.close();assert proc.wait()==0;assert count==809 and untouchedBase.hexdigest()==untouchedOut.hexdigest()
 save(B/'qa/render-geometry.json',geometry);save(B/'qa/change-scope.json',dict(baseSHA256=sha(PREV/'exports/Samsung-r04-16x9.mp4'),totalFrames=n,replacedEvidenceFrames=count,untouchedFrames=n-count,outsideScopePreEncodeIdentical=True,baseUntouchedSHA256=untouchedBase.hexdigest(),outputUntouchedSHA256=untouchedOut.hexdigest(),fullImageNoSourceCrop=True,allPageBoundsInsideSafeArea=True,scope='Pre-encode identity only; final compression can change pixels. Every evidence page kept complete at every zoom frame.'))
 subprocess.run([FF,'-v','error','-y','-i',str(B/'renders/Samsung-full-images-picture.mp4'),'-i',str(PREV/'exports/Samsung-r04-16x9.mp4'),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',str(VIDEO)],check=True)
 print('RENDERED',VIDEO,flush=True)

def qa():
 import samsung_energy_delivery as d
 d.B=B;d.PUB=PUB;d.VIDEO=VIDEO;d.encoded_qa();cap=cv2.VideoCapture(str(VIDEO));items=[]
 for i in selected():
  im=util.readframe(cap,i);file=B/'qa/final-frames'/f'{i:06}.jpg';cv2.imwrite(str(file),im,[cv2.IMWRITE_JPEG_QUALITY,94]);items.append((im,f'f{i}/{i/30:.3f}s'))
 cap.release()
 for k in range(math.ceil(len(items)/16)):sheet(items[k*16:(k+1)*16],B/'qa'/f'full-image-final-{k+1}.jpg',4,480)
 hashes=[]
 for source in [PREV/'exports/Samsung-r04-16x9.mp4',VIDEO]:
  r=subprocess.run([FF,'-v','error','-i',str(source),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True);hashes.append(r.stdout.strip())
 assert hashes[0]==hashes[1];save(B/'qa/audio-identity.json',dict(encodedAACIdentical=True,hashes=hashes,newTTS=False))
 print('QA PASSED, exact AAC / all page bounds',flush=True)

def repair():
 # Bounded correction: retain the already verified master and copy its video
 # packets outside the affected independently-decodable H264 keyframe range.
 m=load(B/'assets/full-image-manifest.json');item=m['mx'];image=cv2.imread(item['displayImage']);mask=np.zeros(image.shape[:2],np.uint8)
 rects=[[201,1408,255,1448],[315,1410,371,1450],[429,1410,484,1450],[576,1410,633,1450]]
 for x,y,z,t in rects:mask[y:t,x:z]=255
 fixed=cv2.inpaint(image,mask,5,cv2.INPAINT_TELEA);assert np.array_equal(image[mask==0],fixed[mask==0]);cv2.imwrite(item['displayImage'],fixed);item['displaySHA256']=sha(Path(item['displayImage']));item['additionalBrandTreatment']=dict(rectPixels=rects,method='Localized inpaint of four intrinsic phone-back company wordmarks only; no creator watermark, page crop or data change.')
 save(B/'assets/full-image-manifest.json',m)
 keep=B/'renders/pre-brand-repair';keep.mkdir(exist_ok=True)
 for path in [VIDEO,B/'qa/final-qa.json',B/'qa/full-image-final-1.jpg',B/'qa/full-image-final-2.jpg']:shutil.copy2(path,keep/path.name)
 probe=ROOT/'workflows/reference-video/cinematic/node_modules/@remotion/compositor-win32-x64-msvc/ffprobe.exe';source=B/'renders/Samsung-full-images-picture.mp4'
 def meta(path):
  r=subprocess.run([str(probe),'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,duration,time_base','-of','json',str(path)],capture_output=True,text=True,check=True);return json.loads(r.stdout)['streams'][0]
 r=subprocess.run([str(probe),'-v','error','-select_streams','v:0','-skip_frame','nokey','-show_frames','-show_entries','frame=best_effort_timestamp_time','-of','json',str(source)],capture_output=True,text=True,check=True)
 keys=sorted({0,7103}|{round(float(x['best_effort_timestamp_time'])*30) for x in json.loads(r.stdout)['frames'] if 'best_effort_timestamp_time' in x});a=max(x for x in keys if x<=1633);z=min(x for x in keys if x>=1812)
 parts=B/'renders/brand-repair-parts';parts.mkdir(exist_ok=True);p=Pages();cap=cv2.VideoCapture(str(PREV/'exports/Samsung-r04-16x9.mp4'));cap.set(cv2.CAP_PROP_POS_FRAMES,a)
 patch=parts/'part-1.mp4';proc=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-threads','4','-pix_fmt','yuv420p','-video_track_timescale','90000',str(patch)],stdin=subprocess.PIPE)
 for i in range(a,z):
  ok,base=cap.read();assert ok,i;out,_=p.draw(base,i);proc.stdin.write(out.tobytes())
 cap.release();proc.stdin.close();assert proc.wait()==0
 records=[]
 for idx,start,end,changed in [(0,0,a,False),(1,a,z,True),(2,z,7103,False)]:
  dest=parts/f'part-{idx}.mp4'
  if not changed:subprocess.run([FF,'-v','error','-y','-ss',f'{start/30:.9f}','-i',str(source),'-map','0:v:0','-frames:v',str(end-start),'-an','-c:v','copy','-video_track_timescale','90000',str(dest)],check=True)
  info=meta(dest);assert int(info['nb_frames'])==end-start,(idx,info);records.append(dict(file=dest.name,fromFrame=start,toFrame=end,frames=end-start,packetCopied=not changed,sha256=sha(dest),metadata=info))
 listing=parts/'concat.txt';listing.write_text('\n'.join("file '"+x['file']+"'\nduration "+f"{x['frames']/30:.9f}" for x in records),encoding='utf-8');target=B/'renders/Samsung-full-images-repaired.mp4'
 subprocess.run([FF,'-v','error','-y','-f','concat','-safe','0','-i',str(listing),'-an','-c:v','copy','-video_track_timescale','90000',str(target)],check=True);info=meta(target);assert int(info['nb_frames'])==7103 and abs(float(info['duration'])-7103/30)<.035,info
 subprocess.run([FF,'-v','error','-y','-i',str(target),'-i',str(PREV/'exports/Samsung-r04-16x9.mp4'),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',str(VIDEO)],check=True)
 save(B/'qa/bounded-brand-repair.json',dict(originalMaster=str(keep/'Samsung-r05-16x9.mp4'),sourcePictureSHA256=sha(source),finalPictureSHA256=sha(target),parts=records,pageDataOutsideBrandMasksUnchanged=True))
 print('BOUNDED REPAIR',a,z,'of7103frames; other video packets copied',flush=True)

def pack():
 q=load(B/'qa/final-qa.json');assert q['sha256']==sha(VIDEO) and q['fullDecode'] and q['owlPerFrame']['framesOver28']==0
 for src in (PREV/'exports').iterdir():
  if src.suffix=='.mp4' or src.name in ['FINAL-QA.md','REVIEW.md']:continue
  shutil.copy2(src,B/'exports'/src.name)
 for src,name in [(B/'qa/FINAL-QA.md','FINAL-QA.md'),(B/'assets/full-image-manifest.json','full-image-manifest.json'),(B/'qa/change-scope.json','image-change-scope.json'),(B/'review/FULL-IMAGE-REVIEW.md','REVIEW.md')]:shutil.copy2(src,B/'exports'/name)
 with (B/'exports/NGUON.md').open('a',encoding='utf-8') as f:f.write('\n\n## r05: ảnh báo cáo đầy đủ\nThay5crop hẹp bằng5trang báo cáo đầy đủ, giữ tỷ lệ, zoom mượt và đủ chỉ tiêu/kỳ/đơn vị/trục/cột. Chỉ vùng wordmark góc header được xử lý nền riêng theo yêu cầu không logo; nguyên bản PDF/ảnh trang giữ trong batch. Không cắt dữ liệu; phụ đề/giọng/footage giữ r04. Hash/ô số/khung trang ghi trong full-image-manifest.json.\n')
 for src in [Path(__file__).resolve(),B/'timeline.json',B/'captions.json',B/'assets/full-image-manifest.json']:
  dest=B/'source-snapshot'/src.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
 output=Path('C:/Users/tyranno/Documents/output/Samsung-kiem-tien-r05');output.mkdir(parents=True,exist_ok=True);records=[]
 for src in (B/'exports').iterdir():
  dest=output/src.name
  if dest.exists() and sha(dest)!=sha(src):raise RuntimeError('Keep previous delivery '+str(dest))
  shutil.copy2(src,dest);assert sha(src)==sha(dest);records.append(dict(file=src.name,sha256=sha(dest),bytes=dest.stat().st_size))
 save(B/'qa/delivery-receipt.json',dict(output=str(output),files=records,status='For user review, not aesthetic approval or publication'));print('DELIVERED',output,flush=True)

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['prepare','preview','render','repair','qa','pack']);globals()[ap.parse_args().stage]()

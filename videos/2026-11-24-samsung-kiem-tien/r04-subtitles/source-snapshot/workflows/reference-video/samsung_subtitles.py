"""r04: user's Vietnamese burned-caption / fewer illustration-label correction.

Preserves r03 frame clock, real-footage windows and exact encoded audio.
Removes only our added illustration notes, never source creator watermarks.
"""
import argparse, json, math, re, shutil, subprocess
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import samsung_real20 as prev
ROOT=prev.ROOT; OLD=prev.B; B=OLD.parent/'r04-subtitles'; PUB=prev.PUB; FF=prev.FF
VIDEO=B/'exports/Samsung-r04-16x9.mp4'
load=prev.load;save=prev.save;sha=prev.sha;sheet=prev.sheet

def init():
 for folder in ['renders','exports','qa','qa/preview-frames','qa/final-frames','review','source-snapshot']:(B/folder).mkdir(parents=True,exist_ok=True)
 for name in ['timeline.json','media-windows.json','script.txt','loi-doc.txt','loi-phu-de.txt']:shutil.copy2(OLD/name,B/name)
 raw=(OLD.parent/'r02-energy/exports/Samsung-16x9.srt').read_text(encoding='utf-8-sig')
 def ms(x):
  h,m,s,c=map(int,re.split('[:,]',x));return ((h*60+m)*60+s)*1000+c
 captions=[]
 for block in re.split(r'\n\s*\n',raw.strip()):
  lines=block.splitlines();a,z=lines[1].split(' --> ');captions.append(dict(text=' '.join(lines[2:]),startMs=ms(a),endMs=ms(z),timestampMs=None,confidence=None))
 save(B/'captions.json',captions)
 shutil.copy2(OLD.parent/'r02-energy/exports/Samsung-16x9.srt',B/'exports/Samsung-16x9.srt')
 print('PREPARED',len(captions),'Vietnamese captions',flush=True)

class Decorator:
 def __init__(self):
  self.plan=load(B/'timeline.json');self.windows=load(B/'media-windows.json');self.assets=load(OLD/'assets/media-manifest.json');self.captions=load(B/'captions.json');self.shots=[q for s in self.plan['scenes'] for q in s['shots']];self.font=ImageFont.truetype(str(PUB/'fonts/BeVietnamPro-Bold.ttf'),42);self.small=ImageFont.truetype(str(PUB/'fonts/BeVietnamPro-Bold.ttf'),25);self.cache={};self.readers={};self.coverage=dict(full=0,inset=0,captionFrames=0,sourceFooterFrames=0)
  assert len(self.captions)==100 and all(self.font.getlength(c['text'])<=1460 for c in self.captions)
  assert all(self.font.getbbox(c['text'])[3]-self.font.getbbox(c['text'])[1]+8<=68 for c in self.captions)
 def alpha(self,frame,im,x,y):
  over=np.array(im);h,w=over.shape[:2];a=over[:,:,3:4].astype(np.float32)/255;frame[y:y+h,x:x+w]=(over[:,:,:3][:,:,::-1]*a+frame[y:y+h,x:x+w]*(1-a)).astype(np.uint8)
 def apply(self,frame,i):
  w=next((w for w in self.windows if w['fromFrame']<=i<w['toFrame']),None)
  shot=next(q for q in self.shots if q['fromFrame']<=i<q['fromFrame']+q['durationFrames'])
  if w and w['layout']=='full':
   # Restore exact source pixels under our r03 label; owl lives entirely x<300.
   key=w['asset']
   if key not in self.readers:self.readers[key]=cv2.VideoCapture(self.assets[key]['path'])
   cap=self.readers[key];f=round(w['sourceOffset']*30)+i-w['fromFrame']
   if round(cap.get(cv2.CAP_PROP_POS_FRAMES))!=f:cap.set(cv2.CAP_PROP_POS_FRAMES,f)
   ok,foot=cap.read();assert ok,(key,f)
   if foot.shape[:2]!=(1080,1920):foot=cv2.resize(foot,(1920,1080),interpolation=cv2.INTER_AREA)
   frame[986:1080,350:1920]=foot[986:1080,350:1920];self.coverage['full']+=1
  else:
   # Native Note() is in the empty floor band; include its close-view position.
   color=np.median(frame[1073:1079,1760:1870],axis=(0,1)).astype(np.uint8)
   frame[990:1080,350:1920]=color
   if w:self.coverage['inset']+=1
   evidence={'evidence-ds':'ds','evidence-mx':'mx','evidence-latest':'latest','latest-result':'latest'}.get(shot['view'])
   if shot['view']=='source-pair':
    scene=self.plan['scenes'][0];phaseT=i/30-scene['start']-shot['phaseStart'];evidence='annual' if phaseT<shot['phaseDuration']/2 else 'quarter'
   if evidence:
    self.coverage['sourceFooterFrames']+=1;e=self.plan['evidence'][evidence];label=f"{e['source']} · trang PDF {e['page']} · {e['unit']}"
    if evidence=='mx':
     # Preserve the original quarter labels during the image's entrance, too.
     # Its old 870px image could extend to1035 while the caption starts990.
     frame[120:990,935:1910]=frame[110,1850]
     if 'mx-figure' not in self.cache:
      image=cv2.imread(str(PUB/e['file']));hh=790;ww=round(hh*e['ratio']);image=cv2.resize(image,(ww,hh),interpolation=cv2.INTER_AREA)
      x0,y0,bw,bh=e['box'];cv2.rectangle(image,(round(x0*ww),round(y0*hh)),(round((x0+bw)*ww),round((y0+bh)*hh)),(55,92,193),7);self.cache['mx-figure']=image
     image=self.cache['mx-figure'];hh,ww=image.shape[:2];frame[120:120+hh,940:940+ww]=image
    if evidence not in self.cache:
     im=Image.new('RGBA',(1500,120));d=ImageDraw.Draw(im)
     if evidence=='mx':
      words=label.split();line='';lines=[]
      for word in words:
       candidate=(line+' '+word).strip()
       if self.small.getlength(candidate)>485:lines.append(line);line=word
       else:line=candidate
      lines.append(line)
      for row,line in enumerate(lines):d.text((0,row*36),line,font=self.small,fill='#15354B')
     else:d.text((0,0),label,font=self.small,fill='#15354B')
     self.cache[evidence]=im
    self.alpha(frame,self.cache[evidence],390 if evidence=='mx' else 410,160 if evidence=='mx' else 135)
   if shot['view'] in ['margin-question','margin-base','margin-raise','margin-result','bill','cost-rise']:
    if 'assumption' not in self.cache:
     im=Image.new('RGBA',(440,45));ImageDraw.Draw(im).text((0,0),'VÍ DỤ GIẢ ĐỊNH',font=self.small,fill='#15354B');self.cache['assumption']=im
    self.alpha(frame,self.cache['assumption'],390,145)
  c=next((c for c in self.captions if c['startMs']<=i/30*1000<c['endMs']),None)
  if c:
   text=c['text'];key='caption:'+text
   if key not in self.cache:
    box=self.font.getbbox(text);width=math.ceil(self.font.getlength(text))+38;height=68
    im=Image.new('RGBA',(width,height));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,width-1,height-1),radius=13,fill=(7,17,30,225));d.text((19,8-box[1]),text,font=self.font,fill='white');self.cache[key]=im
   im=self.cache[key];x=1120-im.width//2;assert x>=350 and x+im.width<=1890
   self.alpha(frame,im,x,990);self.coverage['captionFrames']+=1
  return frame
 def close(self):
  for c in self.readers.values():c.release()

SELECTED=[0,188,278,369,528,890,914,1257,1349,1633,1723,1812,2074,2149,2255,3180,3659,3772,4655,4975,5008,5041,5673,5778,5884,6318,6351,6459,6619,6736,7002,7102]
def preview():
 d=Decorator();cap=cv2.VideoCapture(str(OLD/'exports/Samsung-r03-16x9.mp4'));items=[]
 for i in SELECTED:
  im=d.apply(prev.readframe(cap,i),i);file=B/'qa/preview-frames'/f'{i:06}.jpg';cv2.imwrite(str(file),im,[cv2.IMWRITE_JPEG_QUALITY,94]);items.append((im,f'{i/30:.3f}s f{i}'))
 cap.release();d.close()
 for k in range(2):sheet(items[k*16:(k+1)*16],B/'qa'/f'caption-layout-{k+1}.jpg',4,480)
 print('PREVIEWED',len(items),flush=True)

def render():
 d=Decorator();cap=cv2.VideoCapture(str(OLD/'exports/Samsung-r03-16x9.mp4'));n=d.plan['durationFrames'];dest=B/'renders/Samsung-subtitles-picture.mp4'
 log=(B/'qa/render.log').open('wb');proc=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-video_track_timescale','90000',str(dest)],stdin=subprocess.PIPE,stderr=log)
 for i in range(n):
  ok,frame=cap.read();assert ok,i;frame=d.apply(frame,i);proc.stdin.write(frame.tobytes())
  if i%900==0:print('CAPTION RENDER',i,'/',n,flush=True)
 cap.release();d.close();proc.stdin.close();assert proc.wait()==0;log.close();assert d.coverage['full']==1356 and d.coverage['inset']==66
 save(B/'qa/render-coverage.json',dict(**d.coverage,totalFrames=n,captionCount=len(d.captions),fontSize=42,captionBoxTop=990,captionBoxBottom=1058,captionLeftMinimum=350,footageSeconds=47.4,footagePercent=1422/n*100,sourceNotesMovedAboveEvidence=True,illustrationNotesRemoved=True))
 # Copy existing AAC stream exactly; no new normalization or voice generation.
 subprocess.run([FF,'-v','error','-y','-i',str(dest),'-i',str(OLD/'exports/Samsung-r03-16x9.mp4'),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',str(VIDEO)],check=True)
 print('RENDERED',VIDEO,flush=True)

def qa():
 import samsung_energy_delivery as d
 d.B=B;d.PUB=PUB;d.VIDEO=VIDEO;d.encoded_qa();cap=cv2.VideoCapture(str(VIDEO));items=[]
 for i in SELECTED:
  im=prev.readframe(cap,i);file=B/'qa/final-frames'/f'{i:06}.jpg';cv2.imwrite(str(file),im,[cv2.IMWRITE_JPEG_QUALITY,94]);items.append((im,f'{i/30:.3f}s f{i}'))
 cap.release()
 for k in range(2):sheet(items[k*16:(k+1)*16],B/'qa'/f'final-caption-{k+1}.jpg',4,480)
 hashes=[]
 for path in [OLD/'exports/Samsung-r03-16x9.mp4',VIDEO]:
  r=subprocess.run([FF,'-v','error','-i',str(path),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True);hashes.append(r.stdout.strip())
 assert hashes[0]==hashes[1];save(B/'qa/audio-stream-identity.json',dict(encodedAACIdentical=True,hashes=hashes,newTTS=False,timeStretch=False))
 print('QA PASSED, exact AAC retained',flush=True)

def pack():
 q=load(B/'qa/final-qa.json');assert q['sha256']==sha(VIDEO) and q['fullDecode'] and q['owlPerFrame']['framesOver28']==0
 for name in ['Kich-ban.txt','thumbnail-1.jpg','thumbnail-2.jpg','thumbnail-options.jpg']:shutil.copy2(OLD.parent/'r02-energy/exports'/name,B/'exports'/name)
 assets=load(OLD/'assets/media-manifest.json');used=sorted({w['asset'] for w in load(B/'media-windows.json')})
 credits=['\n\n## Footage r04 và phụ đề\n','47,4 giây footage đời thực (20,0197% thời lượng): 45,2 giây toàn khung; 2,2 giây ghép mô phỏng. Ảnh/báo cáo không cộng vào tỷ lệ. 100 cue phụ đề tiếng Việt hiện trực tiếp; SRT rời kèm theo.\n','Các clip minh họa bối cảnh/thao tác chung, không xác nhận cơ sở, nhân viên, model hay giao dịch Samsung. CPU không đại diện bộ nhớ/HBM; quan sát mạch không phải kiểm định HBM. Nhãn minh họa lặp lại đã bỏ theo yêu cầu; tên nguồn/trang/đơn vị báo cáo được giữ, chuyển lên phía trên bằng chứng.\n']
 for k in used:
  a=assets[k];credits.append(f"- [{k} — {a['creator']}]({a['sourceURL']}) · [{a['license']}]({a['licenseURL']}) · kiểm 24/11/2026.\n")
 src=(OLD.parent/'r02-energy/exports/NGUON.md').read_text(encoding='utf-8');(B/'exports/NGUON.md').write_text(src+''.join(credits),encoding='utf-8')
 seo=(OLD.parent/'r02-energy/exports/SEO.txt').read_text(encoding='utf-8').replace('Pexels: Thirdman, Video Kickstarter, ALL IZ Well, Dima Krivoy; ảnh Samsung: Imad Clicks.','Pexels footage: Thirdman, ALL IZ Well, Dima Krivoy, Joshua Malic, Tima Miroshnichenko, kaboompics; ảnh thumbnail: Imad Clicks. Chi tiết liên kết/quyền trong NGUON.md.');(B/'exports/SEO.txt').write_text(seo,encoding='utf-8')
 for src,name in [(B/'qa/FINAL-QA.md','FINAL-QA.md'),(B/'media-windows.json','footage-windows.json'),(OLD/'assets/media-manifest.json','footage-assets.json'),(B/'qa/render-coverage.json','footage-caption-coverage.json')]:shutil.copy2(src,B/'exports'/name)
 if (B/'review/CAPTION-REVIEW.md').exists():shutil.copy2(B/'review/CAPTION-REVIEW.md',B/'exports/REVIEW.md')
 for src in [Path(__file__).resolve(),B/'captions.json',B/'timeline.json',B/'media-windows.json',OLD/'assets/media-manifest.json']:
  dst=B/'source-snapshot'/src.relative_to(ROOT);dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
 output=Path('C:/Users/tyranno/Documents/output/Samsung-kiem-tien-r04');output.mkdir(parents=True,exist_ok=True);records=[]
 for src in (B/'exports').iterdir():
  dst=output/src.name
  if dst.exists() and sha(dst)!=sha(src):raise RuntimeError('Preserve existing delivery '+str(dst))
  shutil.copy2(src,dst);assert sha(dst)==sha(src);records.append(dict(file=src.name,sha256=sha(src),bytes=src.stat().st_size))
 save(B/'qa/delivery-receipt.json',dict(output=str(output),files=records,status='For user review; no publication/aesthetic approval'));print('DELIVERED',output,flush=True)

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['init','preview','render','qa','pack']);globals()[ap.parse_args().stage]()

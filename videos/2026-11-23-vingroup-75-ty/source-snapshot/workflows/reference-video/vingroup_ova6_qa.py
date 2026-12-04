"""Mux, full-decode, measured audio and rendered mascot/frame evidence."""
import argparse, hashlib, json, re, shutil, subprocess, time
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
import imageio_ffmpeg
from vingroup_ova6 import ROOT, BATCH, FPS, save, sha

FF=imageio_ffmpeg.get_ffmpeg_exe()
FINAL=BATCH/'exports/Vingroup-75-ty-moi-ngay-1080p.mp4'

def command(args):return subprocess.run([FF,'-hide_banner','-y',*map(str,args)],capture_output=True,check=True)

def mux():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'))
 command(['-i',BATCH/'renders/picture-1080p.mp4','-i',BATCH/'audio/final-mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-metadata','title=Vingroup: 75 tỷ tiền lãi mỗi ngày — mở báo cáo ra kiểm tra','-t',plan['durationFrames']/FPS,FINAL])
 print('MUXED',FINAL,FINAL.stat().st_size,flush=True)

def repair():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'))
 ids=['02','13','14','20','23','25','26','35'];shots=[s for s in plan['scenes'] if s['id'] in ids]
 base=BATCH/'renders/picture-1080p.mp4';target=BATCH/'renders/picture-repaired.mp4'
 args=['-threads','1','-i',base];filters=[];last='0:v';before=sha(BATCH/'audio/final-mix.wav')
 for i,s in enumerate(shots,1):
  patch=BATCH/f"renders/patch/{s['id']}.mp4";cap=cv2.VideoCapture(str(patch));n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT));cap.release()
  if n!=s['durationFrames']:raise RuntimeError('Patch frame mismatch '+s['id'])
  args+=['-threads','1','-i',patch]
  a=s['fromFrame']/FPS;b=(s['fromFrame']+s['durationFrames'])/FPS
  filters.append(f'[{i}:v]setpts=PTS-STARTPTS+{s["fromFrame"]}/30/TB[p{i}]')
  filters.append(f"[{last}][p{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,{a-.005})*lt(t,{b-.005})'[v{i}]")
  last=f'v{i}'
 args+=['-filter_complex_threads','1','-filter_complex',';'.join(filters),'-map',f'[{last}]','-an','-c:v','libx264','-threads','6','-preset','fast','-crf','18','-pix_fmt','yuv420p','-r','30','-fps_mode','cfr','-frames:v',str(plan['durationFrames']),'-movflags','+faststart',target]
 start=time.perf_counter();result=command(args)
 (BATCH/'qa/repair-ffmpeg.txt').write_bytes(result.stderr)
 if FINAL.exists():shutil.copy2(FINAL,BATCH/'renders/first-export-v1.mp4')
 backup=BATCH/'renders/picture-1080p-v1.mp4'
 if backup.exists():raise RuntimeError('Existing repair backup; preserve it first')
 base.rename(backup);target.rename(base)
 assert before==sha(BATCH/'audio/final-mix.wav')
 save(BATCH/'qa/repair-splice.json',{'ids':ids,'basePreserved':str(backup),'previousExportPreserved':'renders/first-export-v1.mp4','audioSHA256Unchanged':before,'frames':plan['durationFrames'],'durationSeconds':plan['durationFrames']/FPS,'wallSeconds':time.perf_counter()-start,'method':'Full-frame selected interval overlays at exact frame timestamps, followed by a single H.264 CRF18 encode. Unselected content/timing unchanged by composition, but re-encoded pixels are not claimed byte-identical.','reason':'Correct clipped city number and net-borrowing cash direction.'})
 print('REPAIRED_PICTURE',len(shots),'intervals',time.perf_counter()-start,'wall seconds',flush=True)

def verify():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'))
 start=time.perf_counter()
 result=command(['-v','error','-i',FINAL,'-map','0:v:0','-map','0:a:0','-progress','pipe:1','-nostats','-f','null','-'])
 (BATCH/'qa/full-decode-progress.txt').write_bytes(result.stdout)
 counts=[int(x) for x in re.findall(rb'frame=(\d+)',result.stdout)]
 frames=counts[-1] if counts else 0
 if frames!=plan['durationFrames']:raise RuntimeError(f'Full decode count mismatch {frames}')
 audio=command(['-nostats','-i',FINAL,'-af','loudnorm=I=-16:TP=-4.5:LRA=9:print_format=json','-f','null','-'])
 text=audio.stderr.decode('utf-8',errors='replace');(BATCH/'qa/exported-audio-loudness.txt').write_text(text,encoding='utf-8')
 match=re.search(r'\{\s*"input_i".*?\}',text,re.S)
 if not match:raise RuntimeError('No exported audio loudness measurement')
 loud=json.loads(match.group(0));peak=float(loud['input_tp']);integrated=float(loud['input_i'])
 if peak>-4.0 or not -17.5<=integrated<=-14.5:raise RuntimeError(f'Audio outside targets {loud}')
 mono=command(['-nostats','-i',FINAL,'-af','pan=mono|c0=0.5*c0+0.5*c1,loudnorm=I=-16:TP=-4.5:LRA=9:print_format=json','-f','null','-'])
 (BATCH/'qa/exported-audio-mono.txt').write_bytes(mono.stderr)
 cap=cv2.VideoCapture(str(FINAL));metadata={'width':int(cap.get(3)),'height':int(cap.get(4)),'fps':cap.get(cv2.CAP_PROP_FPS),'framesReported':cap.get(cv2.CAP_PROP_FRAME_COUNT)}
 if (metadata['width'],metadata['height'])!=(1920,1080):raise RuntimeError(metadata)
 (BATCH/'qa/exported-frames').mkdir(exist_ok=True)
 shots=[]
 for s in plan['scenes']:
  at=s['fromFrame']+int(s['durationFrames']*.93);cap.set(cv2.CAP_PROP_POS_FRAMES,at);ok,frame=cap.read()
  if not ok:raise RuntimeError('Missing final sample '+s['id'])
  file=BATCH/f"qa/exported-frames/{s['id']}.jpg";cv2.imwrite(str(file),frame)
  shots.append({'scene':s['id'],'frame':at,'time':at/FPS,'sample':str(file.relative_to(BATCH))})
 cap.set(cv2.CAP_PROP_POS_FRAMES,plan['durationFrames']-1);ok,last=cap.read();assert ok
 cv2.imwrite(str(BATCH/'qa/last-frame.jpg'),last);cap.release()
 for k in range(0,len(shots),12):
  sheet=Image.new('RGB',(1920,936),'#202a3a');d=ImageDraw.Draw(sheet)
  for i,r in enumerate(shots[k:k+12]):
   x=i%4*480;y=i//4*312;sheet.paste(Image.open(BATCH/r['sample']).resize((480,270)),(x,y));d.text((x+8,y+278),f"{r['scene']} / {r['time']:.2f}s",fill='white')
  sheet.save(BATCH/f'qa/exported-contact-{k//12+1}.jpg',quality=94)
 save(BATCH/'qa/final-metadata.json',{'file':str(FINAL),'sha256':sha(FINAL),'bytes':FINAL.stat().st_size,'metadata':metadata,'fullDecodedFrames':frames,'plannedFrames':plan['durationFrames'],'durationSeconds':frames/FPS,'exportedMixMeasurement':loud,'decodeAndMeasureWallSeconds':time.perf_counter()-start,'samples':shots,'scope':'Full decode and audio measurements, all-scene sampled rendered frames; not continuous AV listening or user aesthetic approval.'})
 print('VERIFIED',frames,'frames',frames/FPS,'seconds',integrated,'LUFS',peak,'dBTP',flush=True)

def mascot():
 # Render-template check on every decoded frame of the persistent mascot region.
 folder=ROOT/'workflows/reference-video/cinematic/src/assets/mascot-owl/sprites'
 templates=[]
 for p in sorted(folder.glob('[0-9][0-9]-*.png')):
  original=Image.open(p).convert('RGBA');w,h=original.size;scale=min(235/w,272/h)
  resized=original.resize((round(w*scale),round(h*scale)),Image.Resampling.LANCZOS)
  canvas=Image.new('RGBA',(235,272));canvas.paste(resized,((235-resized.width)//2,(272-resized.height)//2))
  angles=[0,2,4] if p.stem=='05-questioning' else [0]
  for angle in angles:
   a=np.asarray(canvas.rotate(angle,resample=Image.Resampling.BICUBIC,center=(117.5,244.8)).resize((118,136),Image.Resampling.LANCZOS))
   mask=(a[:,:,3]>250)&(a[:,:,:3].max(axis=2)>120);ys,xs=np.where(mask)
   indices=np.linspace(0,len(xs)-1,min(150,len(xs))).astype(int);ys=ys[indices];xs=xs[indices]
   templates.append((p.stem,ys,xs,a[ys,xs,:3].astype(np.int16)))
 proc=subprocess.Popen([FF,'-v','error','-i',str(FINAL),'-an','-vf','crop=235:272:1622:681,scale=118:136','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
 scores=[];worst=(1,None);count=0
 while True:
  raw=proc.stdout.read(118*136*3)
  if len(raw)!=118*136*3:break
  a=np.frombuffer(raw,np.uint8).reshape(136,118,3)
  best=0
  for name,ys,xs,expected in templates:
   distance=np.max(np.abs(a[ys,xs].astype(np.int16)-expected),axis=1)
   score=float(np.mean(distance<55));best=max(best,score)
  scores.append(best)
  if best<worst[0]:worst=(best,count);Image.fromarray(a).resize((472,544)).save(BATCH/'qa/mascot-worst-region.png')
  count+=1
 if proc.wait()!=0:raise RuntimeError('Mascot region decode failed')
 save(BATCH/'qa/mascot-continuity.json',{'decodedFrames':count,'thresholdColorDistance':55,'medianTemplateFraction':float(np.median(scores)),'minTemplateFraction':worst[0],'worstFrame':worst[1],'framesBelowHalfTemplateAgreement':sum(s<.5 for s in scores),'scope':'Approximate opaque-pixel source-template agreement in the fixed mascot region on every frame. Supports visibility continuity, does not prove aesthetic quality or identity independently of the source assets.'})
 print('MASCOT_SCAN',count,'frames; min',worst[0],'worst',worst[1],flush=True)

def archive():
 dest=Path.home()/'Documents/output/Vingroup-75-ty-moi-ngay-1080p.mp4'
 if dest.exists() and sha(dest)!=sha(FINAL):raise RuntimeError('Preserve existing user output first')
 shutil.copy2(FINAL,dest);assert sha(dest)==sha(FINAL)
 snap=BATCH/'source-snapshot';snap.mkdir(exist_ok=True)
 paths=[ROOT/'workflows/reference-video/vingroup_ova6.py',ROOT/'workflows/reference-video/vingroup_ova6_content.py',ROOT/'workflows/reference-video/vingroup_ova6_qa.py',ROOT/'workflows/reference-video/cinematic/src/vingroup-ova6',ROOT/'workflows/reference-video/cinematic/src/vingroup-ova6-entry.tsx',ROOT/'workflows/reference-video/cinematic/scripts/render-vingroup-ova6.mjs',BATCH/'timeline.json',BATCH/'content.json',BATCH/'editorial-map.json',ROOT/'workflows/reference-video/cinematic/src/assets/mascot-owl/sprites',ROOT/'workflows/reference-video/cinematic/src/economy-story/fonts',ROOT/'workflows/reference-video/cinematic/package-lock.json',VOICE_PRESET]
 receipts=[]
 for source in paths:
  target=snap/source.relative_to(ROOT);target.parent.mkdir(parents=True,exist_ok=True)
  if source.is_dir():shutil.copytree(source,target,dirs_exist_ok=True)
  else:shutil.copy2(source,target)
 for p in snap.rglob('*'):
  if p.is_file():receipts.append({'file':str(p.relative_to(snap)),'sha256':sha(p)})
 save(BATCH/'qa/archive.json',{'final':str(FINAL),'deliveryCopy':str(dest),'sameSHA256':sha(FINAL),'snapshot':receipts})
 print('ARCHIVED_AND_COPIED',dest,flush=True)

VOICE_PRESET=ROOT/'audio/voice-clones/ova6/voice-preset.json'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('phase',choices=['mux','repair','verify','mascot','archive']);args=p.parse_args();globals()[args.phase]()

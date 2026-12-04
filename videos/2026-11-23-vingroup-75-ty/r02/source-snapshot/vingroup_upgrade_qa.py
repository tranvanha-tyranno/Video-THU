"""Checks actual r02 exports; decode and visual sampling are distinct from AV listening."""
import argparse,json,math,re,shutil,time
from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from vingroup_upgrade import ROOT,BATCH,BASE,PUB,save,sha,ff

def patch():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));previous=json.loads((BATCH/'review/timeline-before-final-logo-semantic-patch.json').read_text(encoding='utf-8'))
 assert plan['durationFrames']==previous['durationFrames']
 assert [(s['start'],s['duration'],s['text'],s['captions']) for s in plan['scenes']]==[(s['start'],s['duration'],s['text'],s['captions']) for s in previous['scenes']]
 ids=['u01','u02','u10','u12','u14','u18','u19','u20','u22','u26','u29','u30'];audioHash=sha(BATCH/'audio/final-mix.wav');reports=[]
 for name in ['main','square']:
  base=BATCH/f'renderer-upgrade/{name}-picture-full.mp4';target=base.with_name(f'{name}-picture-patched.mp4');backup=base.with_name(f'{name}-picture-before-final-patch.mp4')
  if backup.exists():raise RuntimeError('Preserve prior patch before running again: '+str(backup))
  args=['-threads','1','-i',base];filters=[];last='0:v'
  for i,uid in enumerate(ids,1):
   s=next(s for s in plan['scenes'] if s['id']==uid);p=BATCH/f'renderer-patch/{name}-proof-{uid}.mp4'
   a=round(s['start']*30);b=round((s['start']+s['duration'])*30)
   cap=cv2.VideoCapture(str(p));count=cap.get(cv2.CAP_PROP_FRAME_COUNT);cap.release();assert count==b-a,(uid,count,b-a)
   args+=['-threads','1','-i',p]
   filters.append(f'[{i}:v]setpts=PTS-STARTPTS+{a}/30/TB[p{i}]')
   filters.append(f"[{last}][p{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(n,{a})*lt(n,{b})'[v{i}]");last=f'v{i}'
  args+=['-filter_complex_threads','1','-filter_complex',';'.join(filters),'-map',f'[{last}]','-an','-c:v','libx264','-threads','4','-preset','fast','-crf','18','-pix_fmt','yuv420p','-r','30','-fps_mode','cfr','-frames:v',plan['durationFrames'],'-movflags','+faststart',target]
  tick=time.perf_counter();r=ff(*args);(BATCH/f'qa/patch-{name}-ffmpeg.txt').write_bytes(r.stderr)
  base.rename(backup);target.rename(base)
  reports.append(dict(format=name,sceneIds=ids,backup=str(backup.relative_to(BATCH)),wallSeconds=time.perf_counter()-tick,frames=plan['durationFrames']))
 assert audioHash==sha(BATCH/'audio/final-mix.wav')
 save(BATCH/'qa/final-patch.json',dict(repairs=reports,audioSHA256Unchanged=audioHash,timingAndCaptionTextUnchanged=True,reason='Remove mismatched retail footage and branded robot/hotel clips; crop construction fences, equipment stickers, boat branding and entrance signage; add diagram after footage; correct common-zero baseline for negative versus positive result.',method='Exact-frame whole-scene replacement then H264 encoding; unselected composition unchanged, not claimed byte-identical pixels.'))

def boundaries():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));rows=[]
 ids=['u01','u02','u10','u12','u14','u18','u19','u20','u22','u26','u29','u30']
 for name in ['main','square']:
  cap=cv2.VideoCapture(str(BATCH/f'renderer-upgrade/{name}-picture-full.mp4'))
  for uid in ids:
   s=next(x for x in plan['scenes'] if x['id']==uid);a=round(s['start']*30);count=round(s['duration']*30)
   patch=cv2.VideoCapture(str(BATCH/f'renderer-patch/{name}-proof-{uid}.mp4'))
   for local in [0,count-1]:
    cap.set(cv2.CAP_PROP_POS_FRAMES,a+local);ok,actual=cap.read();patch.set(cv2.CAP_PROP_POS_FRAMES,local);ok2,expected=patch.read();assert ok and ok2
    delta=np.abs(actual.astype(np.float32)-expected.astype(np.float32));mad=float(delta.mean())
    rows.append(dict(format=name,unit=uid,frame=a+local,patchLocalFrame=local,meanAbsolutePixelDifference=mad))
    assert mad<6,(name,uid,local,mad)
   patch.release()
  cap.release()
 save(BATCH/'qa/patch-boundaries.json',dict(samples=rows,thresholdMAD=6,scope='First and last decoded frame of each exact-frame replacement compared with encoded patch source. Compression differences allowed; not a full-frame identity guarantee.'))

def mux():
 for name,label in [('main','16x9'),('square','1x1')]:
  p=BATCH/f'renderer-upgrade/{name}-picture-full.mp4'
  if not p.exists():continue
  dest=BATCH/f'exports/Vingroup-75-ty-nang-cap-r02-{label}.mp4'
  ff('-i',p,'-i',BATCH/'audio/final-mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',dest)
  print('MUX',dest,flush=True)

def verify():
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));expected=plan['durationFrames'];reports=[]
 for p in (BATCH/'exports').glob('*.mp4'):
  started=time.perf_counter();cap=cv2.VideoCapture(str(p));fps=cap.get(cv2.CAP_PROP_FPS);w=int(cap.get(3));h=int(cap.get(4));count=0
  # Every decoded frame is scanned for the persistent original mascot template.
  ref=cv2.imread(str(PUB/'brand/cu-den-canonical-transparent-tight.png'),cv2.IMREAD_UNCHANGED)
  targetW=200 if w==1920 else round(200*.5625);targetH=275 if w==1920 else round(275*.5625)
  ratio=min(targetW/ref.shape[1],targetH/ref.shape[0]);tw=round(ref.shape[1]*ratio);th=round(ref.shape[0]*ratio)
  ref=cv2.resize(ref,(tw,th));mask=cv2.erode((ref[:,:,3]>250).astype(np.uint8),np.ones((3,3),np.uint8))
  mask=mask.astype(bool)&(ref[:,:,:3].max(axis=2)>110)
  ys,xs=np.where(mask);selected=np.linspace(0,len(xs)-1,150).astype(int);ys,xs=ys[selected],xs[selected];expectedPixels=ref[ys,xs,:3].astype(np.int16)
  # Match only inside mascot's known box. Alpha edges and translucent lantern excluded.
  owlX=60+(targetW-tw)/2;owlY=600+(targetH-th)/2
  if w==1080:owlX=60*.5625+(targetW-tw)/2;owlY=236+600*.5625+(targetH-th)/2
  correlations=[];samples=[];sampleAt={min(expected-1,round((s['start']+s['duration']*.72)*30)):s['id'] for s in plan['scenes']}
  out=BATCH/f'qa/export-frames-{w}';out.mkdir(parents=True,exist_ok=True)
  while True:
   ok,frame=cap.read()
   if not ok:break
   score=0.
   for dy in [-1,0,1,2]:
    for dx in [-1,0,1,2]:
     actual=frame[int(owlY)+ys+dy,int(owlX)+xs+dx].astype(np.int16)
     score=max(score,float(np.mean(np.max(np.abs(actual-expectedPixels),axis=1)<65)))
   correlations.append(score)
   if count in sampleAt:
    dest=out/f'{sampleAt[count]}.jpg';cv2.imwrite(str(dest),frame);samples.append(dest)
   count+=1
  cap.release()
  assert count==expected,(p,count,expected)
  assert fps==30 and count/fps<600
  assert min(correlations)>.65,('Mascot opaque-pixel agreement below threshold',min(correlations))
  r=ff('-i',p,'-af','loudnorm=I=-16:TP=-4:LRA=9:print_format=json','-vn','-f','null','-')
  stderr=r.stderr.decode('utf-8',errors='replace');match=re.search(r'\{\s*"input_i".*?\}',stderr,re.S);loud=json.loads(match.group()) if match else {}
  save(BATCH/f'qa/loudness-{w}.json',loud)
  assert float(loud['input_tp'])<=-4,float(loud['input_tp'])
  assert abs(float(loud['input_i'])+16)<1
  # Contact sheets are a layout review aid, not continuous playback evidence.
  sheet=Image.new('RGB',(1440,230*math.ceil(len(samples)/4)), '#0b1a30');draw=ImageDraw.Draw(sheet)
  for i,sp in enumerate(samples):
   im=Image.open(sp);im.thumbnail((352,202));x=(i%4)*360;y=(i//4)*230;sheet.paste(im,(x,y));draw.text((x+5,y+205),sp.stem,fill='white')
  sheet.save(BATCH/f'qa/export-contact-{w}.jpg')
  reports.append(dict(file=str(p.relative_to(BATCH)),sha256=sha(p),width=w,height=h,fps=fps,decodedFrames=count,durationSeconds=count/fps,mascotMinOpaquePixelAgreement=min(correlations),mascotFramesBelowPoint65=sum(x<.65 for x in correlations),mascotMethod='150 eroded opaque source pixels, max BGR distance65, small position tolerance; every decoded frame',loudness=loud,wallSeconds=time.perf_counter()-started,continuousAVReview=False,directListening=False,userApproval=False))
  print('VERIFIED',p.name,count,'frames',min(correlations),'mascot min',flush=True)
 save(BATCH/'qa/export-verification.json',reports)

def archive():
 dest=BATCH/'source-snapshot';dest.mkdir(exist_ok=True)
 files=[ROOT/'workflows/reference-video'/n for n in ['vingroup_upgrade.py','vingroup_upgrade_content.py','vingroup_upgrade_qa.py','OVA_PROJECT_PROMPT.md']]
 files+=list((ROOT/'workflows/reference-video/cinematic/src/vingroup-upgrade').glob('*.tsx'))+list((ROOT/'workflows/reference-video/cinematic/src/vingroup-upgrade').glob('*.ts'))
 files+=[ROOT/'workflows/reference-video/cinematic/src/vingroup-upgrade-entry.tsx',ROOT/'workflows/reference-video/cinematic/scripts/render-vingroup-upgrade.mjs']
 files+=[BATCH/'timeline.json',BATCH/'content.json',BATCH/'editorial-map.json',BATCH/'ASSET-CREDITS.md',BATCH/'assets/logo-free-video-map.json',BATCH/'assets/logo-free-photo-crops.json',ROOT/'audio/voice-clones/ova6/voice-preset.json',ROOT/'workflows/reference-video/vingroup_upgrade_packaging.py']
 for p in files:shutil.copy2(p,dest/p.name)
 save(dest/'hashes.json',[dict(file=p.name,sha256=sha(p)) for p in files])
 plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'))
 dependencies={sh['src'] for s in plan['scenes'] for sh in s['shots'] if sh['src']}
 dependencies|={'vingroup-upgrade/brand/cu-den-canonical-transparent-tight.png'}
 dependencies|={f'vingroup-upgrade/{name}.png' for name in ['expense','paid','cfo','support']}
 public=ROOT/'workflows/reference-video/cinematic/public'
 save(dest/'public-asset-hashes.json',[dict(path=name,sha256=sha(public/name)) for name in sorted(dependencies)])
 out=Path('C:/Users/tyranno/Documents/output');out.mkdir(exist_ok=True)
 for p in (BATCH/'exports').glob('*.mp4'):shutil.copy2(p,out/p.name)
 print('ARCHIVED_AND_COPIED',flush=True)

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('phase',choices=['patch','boundaries','mux','verify','archive']);a=ap.parse_args();globals()[a.phase]()

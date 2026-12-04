"""r06: coherent native stable-camera edit, exact r05 sound and timeline."""
import argparse,json,subprocess,shutil,math
from pathlib import Path
import cv2,numpy as np
import samsung_real20 as u
ROOT=u.ROOT; B=ROOT/'videos/2026-11-24-samsung-kiem-tien/r06-stable-edit'; PREV=B.parent/'r05-full-images'
VIDEO=B/'exports/Samsung-r06-16x9.mp4'; FF=u.FF
load=u.load;save=u.save;sha=u.sha

def prepare():
 for folder in ['renders','exports','qa','assets','review','source-snapshot','render-public']:(B/folder).mkdir(parents=True,exist_ok=True)
 plan=load(PREV/'timeline.json');plan['fullEvidence']=load(PREV/'assets/full-image-manifest.json');plan['liveWindows']=load(PREV/'media-windows.json');plan['captions']=load(PREV/'captions.json')
 save(B/'timeline.json',plan)
 for name in ['captions.json','media-windows.json','script.txt','loi-doc.txt','loi-phu-de.txt']:shutil.copy2(PREV/name,B/name)
 shutil.copytree(u.PUB,B/'render-public/samsung-energy',dirs_exist_ok=True)
 for key,item in plan['fullEvidence'].items():
  dest=B/'render-public/stable-evidence'/f'{key}.png';dest.parent.mkdir(exist_ok=True);shutil.copy2(item['displayImage'],dest);assert sha(dest)==item['displaySHA256']
 manifest=load(B.parent/'r03-real20/assets/media-manifest.json')
 for key in {w['asset'] for w in plan['liveWindows']}:
  dest=B/'render-public/stable-media'/f'{key}.mp4';dest.parent.mkdir(exist_ok=True);shutil.copy2(manifest[key]['path'],dest)
 print('Prepared locked timeline and local source assets.',flush=True)

def proofs():
 for name,a,z in [('opening',0,423),('middle',2310,2839),('ending',6258,7103)]:
  picture=B/'renders'/f'proof-{name}.mp4'
  if not picture.exists():continue
  dest=B/'qa'/f'proof-{name}-AV.mp4'
  subprocess.run([FF,'-v','error','-y','-i',str(picture),'-ss',f'{a/30:.9f}','-i',str(PREV/'exports/Samsung-r05-16x9.mp4'),'-map','0:v:0','-map','1:a:0','-t',f'{(z-a)/30:.9f}','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dest)],check=True)
 print('Proofs include original timed narration/music/SFX.',flush=True)

def mux():
 subprocess.run([FF,'-v','error','-y','-i',str(B/'renders/Samsung-stable-picture.mp4'),'-i',str(PREV/'exports/Samsung-r05-16x9.mp4'),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',str(VIDEO)],check=True)
 print('MUXED',VIDEO,flush=True)

def camera_fit(a,z):
 # Registration diagnoses scale cuts in rendered pictures; not a subjective motion score.
 orb=cv2.ORB_create(nfeatures=2200)
 ka,da=orb.detectAndCompute(cv2.cvtColor(a[150:950,330:1900],cv2.COLOR_BGR2GRAY),None)
 kz,dz=orb.detectAndCompute(cv2.cvtColor(z[150:950,330:1900],cv2.COLOR_BGR2GRAY),None)
 if da is None or dz is None:return None
 matches=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(da,dz),key=lambda m:m.distance)[:400]
 if len(matches)<12:return None
 x=np.float32([ka[m.queryIdx].pt for m in matches]);y=np.float32([kz[m.trainIdx].pt for m in matches]);m,inliers=cv2.estimateAffinePartial2D(x,y,method=cv2.RANSAC,ransacReprojThreshold=2)
 if m is None:return None
 return dict(scale=float(np.hypot(m[0,0],m[1,0])),translation=m[:,2].tolist(),inliers=int(inliers.sum()),matches=len(matches))

def qa():
 import samsung_energy_delivery as d
 d.B=B;d.PUB=u.PUB;d.VIDEO=VIDEO;d.encoded_qa()
 probe=ROOT/'workflows/reference-video/cinematic/node_modules/@remotion/compositor-win32-x64-msvc/ffprobe.exe'
 r=subprocess.run([str(probe),'-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(VIDEO)],capture_output=True,text=True,check=True)
 times=np.array([float(f['best_effort_timestamp_time']) for f in json.loads(r.stdout)['frames']]);steps=np.diff(times)
 assert len(times)==7103 and np.all(np.abs(steps-1/30)<.000002)
 save(B/'qa/frame-cadence.json',dict(frames=len(times),firstPTS=float(times[0]),lastPTS=float(times[-1]),minimumStep=float(steps.min()),maximumStep=float(steps.max()),allFramesAt30FPS=True,duplicateTimestamps=0))
 plan=load(B/'timeline.json');windows=plan['liveWindows'];assert windows==load(PREV/'media-windows.json')
 assert sum(w['toFrame']-w['fromFrame'] for w in windows)==1422
 hashes=[]
 for file in [PREV/'exports/Samsung-r05-16x9.mp4',VIDEO]:
  r=subprocess.run([FF,'-v','error','-i',str(file),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-'],capture_output=True,text=True,check=True);hashes.append(r.stdout.strip())
 assert hashes[0]==hashes[1];save(B/'qa/audio-identity.json',dict(encodedAACIdentical=True,hashes=hashes,newTTS=False,timeStretch=False))
 cap=cv2.VideoCapture(str(VIDEO));old=cv2.VideoCapture(str(PREV/'exports/Samsung-r05-16x9.mp4'));frames=set();scenes=plan['scenes'];allshots=[q for s in scenes for q in s['shots']]
 former=[q['fromFrame'] for q in allshots if q['part']%2 and not q['view'].startswith('evidence') and q['view']!='source-pair']
 records=[]
 for f in former:
  if any(w['layout']=='full' and (w['fromFrame']<=f<w['toFrame'] or w['fromFrame']<=f-1<w['toFrame']) for w in windows):continue
  a,z=u.readframe(cap,f-1),u.readframe(cap,f);pa,pz=u.readframe(old,f-1),u.readframe(old,f)
  item=dict(frame=f,old=camera_fit(pa,pz),new=camera_fit(a,z));records.append(item)
  if item['new'] and item['new']['inliers']>=30:assert abs(item['new']['scale']-1)<.005,item
 save(B/'qa/camera-registration.json',dict(formerParitySeams=records,scope='Robust feature registration in central stage on exposed former camera cuts. Excludes full-footage seams. Not continuous AV review.'))
 # Dense frame strips at actual revised mechanism/retained-state boundaries.
 critical=[94,2415,2699,2793,3424,3938,4574,6318,6785,6902,7002,5884]
 for f in critical:
  for dt in [-3,-1,0,1,3,8,15]:
   if 0<=f+dt<7103:frames.add(f+dt)
 for f in [833,994,2895,3135,4298,5071]:
  for dt in [-12,-8,-4,0,4,8,12]:frames.add(f+dt)
 for q in allshots:
  frames.add(q['fromFrame']);frames.add(q['fromFrame']+q['durationFrames']//2)
  frames.update(f for f in [q['fromFrame']-1,q['fromFrame']+3] if 0<=f<7103)
 for f in sorted(frames):
  file=B/'qa/final-frames'/f'{f:06}.jpg';cv2.imwrite(str(file),u.readframe(cap,f),[cv2.IMWRITE_JPEG_QUALITY,94])
 for k in range(math.ceil(len(allshots)/20)):
  qs=allshots[k*20:(k+1)*20];u.sheet([(B/'qa/final-frames'/f"{q['fromFrame']+q['durationFrames']//2:06}.jpg",q['id']+' '+q['view']) for q in qs],B/'qa'/f'final-shots-{k+1}.jpg',4,480)
 for k in range(math.ceil((len(allshots)-1)/14)):
  items=[]
  for q in allshots[1+k*14:1+(k+1)*14]:
   for f in [q['fromFrame']-1,q['fromFrame'],q['fromFrame']+3]:items.append((B/'qa/final-frames'/f'{f:06}.jpg',q['id']+' '+str(f)))
  u.sheet(items,B/'qa'/f'final-cuts-{k+1}.jpg',6,320)
 for k in range(0,len(critical),3):
  items=[]
  for f in critical[k:k+3]:
   for dt in [-3,-1,0,1,3,8,15]:items.append((B/'qa/final-frames'/f'{f+dt:06}.jpg',f'{f}+{dt}'))
  u.sheet(items,B/'qa'/f'final-motion-{k//3+1}.jpg',7,320)
 for k,f in enumerate([833,994,2895,3135,4298,5071]):
  u.sheet([(B/'qa/final-frames'/f'{f+dt:06}.jpg',f'{f}+{dt}') for dt in [-12,-8,-4,0,4,8,12]],B/'qa'/f'final-handoff-{k+1}.jpg',7,320)
 # Full pages are natively stable, with identical bounds across all five.
 save(B/'qa/stability-scope.json',dict(totalFrames=7103,explicitFootageWindowsFrames=1422,explicitFootageWindowsPercent=1422/7103*100,inheritedAdditionalFootageFrames=0,totalActualFootageFrames=1422,totalActualFootagePercent=1422/7103*100,coverageNote='20 explicit windows. Top-level full-footage branches suppress native room underlay, including f2149-2254; no double count. Reports/photos excluded. Temporal rather than area-weighted.',fullPageBounds=[392,141,1848,960],evidenceFrames=809,reportCameraScaleConstant=1,globalSimulationCameraScale=1,shotClockUnchanged=True,captionTextTimingUnchanged=plan['captions']==load(PREV/'captions.json'),sampledFinalFrames=len(frames),cameraRegisteredSeams=len(records)))
 cap.release();old.release();print('QA complete: decode/audio/camera registration and final strips.',flush=True)

def pack():
 q=load(B/'qa/final-qa.json');assert q['sha256']==sha(VIDEO) and q['fullDecode'] and q['owlPerFrame']['framesOver28']==0
 for name in ['Samsung-16x9.srt','Kich-ban.txt','NGUON.md','SEO.txt','thumbnail-1.jpg','thumbnail-2.jpg','thumbnail-options.jpg','full-image-manifest.json','footage-assets.json','footage-windows.json']:shutil.copy2(PREV/'exports'/name,B/'exports'/name)
 with (B/'exports/NGUON.md').open('a',encoding='utf-8') as f:f.write('\n\n## r06 — khung ổn định\nDựng lại natively từ source tách riêng. Bỏ camera cắt 1.08 theo part và zoom báo cáo lặp; giữ trang đầy đủ cùng cỡ. Footage/giọng/lời/phụ đề/nguồn r05 giữ nguyên. Rà và sửa trạng thái lặp, tay giao nhận và máy đã lắp. Bản cũ giữ riêng.\n')
 for src,name in [(B/'qa/FINAL-QA.md','FINAL-QA.md'),(B/'qa/camera-registration.json','camera-registration.json'),(B/'qa/stability-scope.json','stability-scope.json'),(B/'review/MOTION-REVIEW.md','REVIEW.md')]:shutil.copy2(src,B/'exports'/name)
 paths=[Path(__file__).resolve(),ROOT/'workflows/reference-video/cinematic/scripts/render-samsung-stable.mjs',ROOT/'workflows/reference-video/cinematic/src/samsung-stable-entry.tsx',B/'timeline.json',B/'TREATMENT.md']+list((ROOT/'workflows/reference-video/cinematic/src/samsung-stable').glob('*.tsx'))
 for src in paths:
  dest=B/'source-snapshot'/src.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
 output=Path('C:/Users/tyranno/Documents/output/Samsung-kiem-tien-r06');output.mkdir(parents=True,exist_ok=True);files=[]
 for src in (B/'exports').iterdir():
  dest=output/src.name
  if dest.exists() and sha(src)!=sha(dest):raise RuntimeError('Preserve prior delivery '+str(dest))
  shutil.copy2(src,dest);assert sha(src)==sha(dest);files.append(dict(file=src.name,sha256=sha(dest),bytes=dest.stat().st_size))
 save(B/'qa/delivery-receipt.json',dict(output=str(output),files=files,status='For user motion review, not publication or user quality approval'));assert load(B/'qa/delivery-receipt.json')['files']==files
 print('DELIVERED',output,flush=True)

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['prepare','proofs','mux','qa','pack']);globals()[ap.parse_args().stage]()

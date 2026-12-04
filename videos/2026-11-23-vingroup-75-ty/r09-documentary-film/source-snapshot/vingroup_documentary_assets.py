"""Bounded illustrative action derivatives; preserve raw provider media/receipts."""
import json,shutil,subprocess,hashlib
from pathlib import Path
import imageio_ffmpeg
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
BATCH=ROOT/'videos/2026-11-23-vingroup-75-ty/r09-documentary-film'
PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-documentary-film'
ff=imageio_ffmpeg.get_ffmpeg_exe()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((BATCH/'assets/media-manifest.json').read_text(encoding='utf-8'))
records=json.loads((BATCH/'research/new-footage-sources.json').read_text(encoding='utf-8'))
for name,source,start,length in [('concrete.mp4',10210999,0,9),('concrete-detail.mp4',10210999,9,8),('slab.mp4',14117669,0,14),('materials.mp4',14117669,14,14)]:
    src=BATCH/f'assets/raw/pexels-{source}.mp4';dest=BATCH/'assets/media'/name;dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists():subprocess.run([ff,'-v','error','-y','-ss',str(start),'-i',str(src),'-t',str(length),'-an','-vf','fps=30,scale=1920:1080,setsar=1,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-video_track_timescale','90000','-movflags','+faststart',str(dest)],check=True)
    shutil.copy2(dest,PUB/'media'/name)
    r=next(r for r in records if r['pexelsID']==source)
    manifest[name]=dict(file=name,kind='video',label='Cảnh công trường minh họa · không phải dự án Vingroup',width=1920,height=1080,duration=length,sourceURL=r['pageURL'],creator='Nishant Aneja' if source==10210999 else 'CESAR A RAMIREZ VALLEJO TRAPHITHO',license=r['license'],licenseURL=r['licenseURL'],sourceSHA256=r['sha256'],sha256=sha(dest),sourceInterval=[start,start+length],inspection='Contact sheets inspected: concrete work and material handling; no visible logo observed in these crops. Illustrative operation only, not evidence of a named transaction.')
    print('DERIVED',name,flush=True)
for name,source,second in [('site-detail.jpg',10210999,7),('materials-detail.jpg',14117669,24)]:
    dest=BATCH/'assets/media'/name
    subprocess.run([ff,'-v','error','-y','-ss',str(second),'-i',str(BATCH/f'assets/raw/pexels-{source}.mp4'),'-frames:v','1','-q:v','2',str(dest)],check=True)
    shutil.copy2(dest,PUB/'media'/name)
    r=next(r for r in records if r['pexelsID']==source)
    manifest[name]=dict(file=name,kind='photo',label='Image extraite du chantier illustratif',sourceURL=r['pageURL'],creator='Nishant Aneja' if source==10210999 else 'CESAR A RAMIREZ VALLEJO TRAPHITHO',license=r['license'],licenseURL=r['licenseURL'],sourceSHA256=r['sha256'],sha256=sha(dest),sourceTime=second)
for name,r in manifest.items():
    if name.endswith('.jpg') or name.endswith('.png'):
        with Image.open(PUB/'media'/name) as im:r['width'],r['height']=im.size
    if name=='handover.mp4':r['duration']=4.4
    if name=='build-c.mp4':r['duration']=5
    if name.endswith('-detail.jpg'):r['label']='Công trường minh họa · không phải dự án Vingroup'
for name,start,length in [('concrete-safe.mp4',0,9),('concrete-detail-safe.mp4',9,8)]:
    src=BATCH/'assets/raw/pexels-10210999.mp4';dest=BATCH/'assets/media'/name
    if not dest.exists():subprocess.run([ff,'-v','error','-y','-ss',str(start),'-i',str(src),'-t',str(length),'-an','-vf','crop=1120:630:0:120,fps=30,scale=1920:1080,setsar=1,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-video_track_timescale','90000','-movflags','+faststart',str(dest)],check=True)
    shutil.copy2(dest,PUB/'media'/name)
    r=dict(manifest['concrete.mp4']);r.update(file=name,sourceInterval=[start,start+length],duration=length,cropPixels=[0,120,1120,630],sha256=sha(dest),inspection='Inspected left crop excludes the right worker with printed shirt seen in original wide frame. Source intervals retained, no logo erasure.');manifest[name]=r
dest=BATCH/'assets/media/site-detail-safe.jpg';subprocess.run([ff,'-v','error','-y','-ss','7','-i',str(BATCH/'assets/raw/pexels-10210999.mp4'),'-frames:v','1','-vf','crop=1120:630:0:120','-q:v','2',str(dest)],check=True);shutil.copy2(dest,PUB/'media'/dest.name);manifest[dest.name]=dict(manifest['site-detail.jpg'],file=dest.name,width=1120,height=630,cropPixels=[0,120,1120,630],sha256=sha(dest),inspection='Same reviewed left crop, printed-shirt worker excluded.')
text=json.dumps(manifest,ensure_ascii=False,indent=2)
(BATCH/'assets/media-manifest.json').write_text(text,encoding='utf-8');(PUB/'assets.json').write_text(text,encoding='utf-8')
print('ASSETS',len(manifest),flush=True)

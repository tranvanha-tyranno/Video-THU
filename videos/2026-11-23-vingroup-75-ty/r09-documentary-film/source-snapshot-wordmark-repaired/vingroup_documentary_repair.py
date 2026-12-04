"""Bounded no-wordmark derivative and normalized scene-splice for r09."""
import argparse,json,shutil,hashlib,subprocess
from pathlib import Path
import imageio_ffmpeg
ROOT=Path(__file__).resolve().parents[2];B=ROOT/'videos/2026-11-23-vingroup-75-ty/r09-documentary-film';P=ROOT/'workflows/reference-video/cinematic/public/vingroup-documentary-film';FF=imageio_ffmpeg.get_ffmpeg_exe()
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ff(*args):subprocess.run([FF,'-v','error','-y',*map(str,args)],check=True)
def prepare():
 m=json.loads((B/'assets/media-manifest.json').read_text(encoding='utf-8'));src=B/'assets/raw/pexels-14117669.mp4'
 for name,start,length,old in [('slab-safe.mp4',1,12,'slab.mp4'),('materials-safe.mp4',14,14,'materials.mp4')]:
  dest=B/'assets/media'/name
  ff('-ss',start,'-i',src,'-t',length,'-an','-vf','scale=1920:1080,crop=960:540:960:170,scale=1920:1080,fps=30,setsar=1,format=yuv420p','-c:v','libx264','-preset','fast','-crf',19,'-video_track_timescale',90000,'-movflags','+faststart',dest);shutil.copy2(dest,P/'media'/name)
  m[name]=dict(m[old],file=name,duration=length,sourceInterval=[start,start+length],cropPixels=[960,170,960,540],sha256=sha(dest),inspection='Right work area excludes grey ASL-shirt worker; material handling retained. Original unmodified bytes archived; no wordmark erasure.')
 dest=B/'assets/media/materials-detail-safe.jpg';ff('-ss',24,'-i',src,'-frames:v',1,'-vf','scale=1920:1080,crop=960:540:960:170','-q:v',2,dest);shutil.copy2(dest,P/'media'/dest.name);m[dest.name]=dict(m['materials-detail.jpg'],file=dest.name,sha256=sha(dest),cropPixels=[960,170,960,540],width=960,height=540)
 save(B/'assets/media-manifest.json',m);save(P/'assets.json',m)
 plan=json.loads((B/'timeline.json').read_text(encoding='utf-8'));save(B/'review/timeline-before-wordmark-repair.json',plan)
 for s in plan['scenes']:
  if s['id']=='n07':s['secondary']='slab-safe.mp4'
  if s['id']=='n08':s['secondary']='materials-safe.mp4';s['asset']='materials-detail-safe.jpg'
  if s['id']=='n14':s['asset']='materials-detail-safe.jpg'
 plan['assets']=m;save(B/'timeline.json',plan);save(P/'timeline.json',plan)
 print('PREPARED bounded wordmark repair n07,n08,n14',flush=True)
def splice():
 plan=json.loads((B/'timeline.json').read_text(encoding='utf-8'));directory=B/'renders/logo-repair2';directory.mkdir(exist_ok=True)
 src=B/'exports/Vingroup-r09-16x9.mp4';archive=B/'exports/archive-before-wordmark-repair';archive.mkdir(exist_ok=True);prior=archive/src.name
 if src.exists() and not prior.exists():shutil.move(str(src),str(prior))
 assert prior.exists()
 affected=[s for s in plan['scenes'] if s['id'] in ('n07','n08','n14')];intervals=[];cursor=0
 for s in affected:
  a=round(s['start']*30);z=a+round(s['duration']*30)
  if a>cursor:intervals.append((prior,cursor,a,False))
  intervals.append((directory/('repair-'+s['id']+'.mp4'),0,z-a,True));cursor=z
 if cursor<plan['durationFrames']:intervals.append((prior,cursor,plan['durationFrames'],False))
 segments=[]
 for i,(p,a,z,repair) in enumerate(intervals):
  out=directory/f'normalized-{i:02d}.mp4';vf='scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1' if repair else 'format=yuv420p,setsar=1'
  ff('-ss',a/30,'-i',p,'-frames:v',z-a,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',18,'-r',30,'-video_track_timescale',90000,'-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out);segments.append(out);print('NORMALIZED',i,z-a,'frames',flush=True)
 concat=directory/'concat.txt';concat.write_text('\n'.join("file '"+p.name+"'" for p in segments)+'\n',encoding='utf-8');picture=directory/'repaired-picture.mp4';ff('-f','concat','-safe',0,'-i',concat,'-an','-c:v','copy',picture)
 ff('-i',picture,'-i',B/'audio/final-mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-ar',48000,'-movflags','+faststart','-shortest',src)
 save(B/'qa/wordmark-repair.json',dict(scope=['n07','n08','n14'],previousSHA256=sha(prior),repairedSHA256=sha(src),voiceMixSHA256=sha(B/'audio/final-mix.wav'),note='Actual media crop repair only. Timeline/voice/captions unchanged; all retained/repair segments normalized to BT709 limited,30fps,90k timebase before concat.'))
 print('SPLICED',src,flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['prepare','splice']);globals()[p.parse_args().stage]()

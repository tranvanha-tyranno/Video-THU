"""Replace bounded scenes at verified keyframe boundaries; keep prior master."""
import json,subprocess,math,hashlib
from pathlib import Path
import imageio_ffmpeg
ROOT=Path(__file__).resolve().parents[2];B=ROOT/'videos/2026-11-24-samsung-kiem-tien/r02-energy';PROJECT=ROOT/'workflows/reference-video/cinematic';FF=imageio_ffmpeg.get_ffmpeg_exe();PROBE=PROJECT/'node_modules/@remotion/compositor-win32-x64-msvc/ffprobe.exe'
def probe(p):
 r=subprocess.run([str(PROBE),'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,duration,time_base,r_frame_rate','-of','json',str(p)],capture_output=True,text=True,check=True);return json.loads(r.stdout)['streams'][0]
def ff(*args):return subprocess.run([FF,'-v','error','-y',*map(str,args)],capture_output=True,check=True)
def main():
 original=B/'renders/Samsung-energy-picture-16x9.mp4';plan=json.loads((B/'timeline.json').read_text(encoding='utf-8'));total=plan['durationFrames'];out=B/'renders/final-repairs';out.mkdir(exist_ok=True)
 r=subprocess.run([str(PROBE),'-v','error','-select_streams','v:0','-skip_frame','nokey','-show_frames','-show_entries','frame=best_effort_timestamp_time','-of','json',str(original)],capture_output=True,text=True,check=True)
 keys=sorted(set([0,total]+[round(float(f['best_effort_timestamp_time'])*30) for f in json.loads(r.stdout)['frames'] if 'best_effort_timestamp_time' in f]))
 ranges=[]
 for s in plan['scenes']:
  if s['id'] not in ['e07']:continue
  first=round(s['start']*30);end=min(total,round((s['start']+s['duration'])*30)+15);start=max(k for k in keys if k<=first);stop=min(k for k in keys if k>=end);ranges.append((start,stop,s['id']))
 parts=[];cursor=0;receipt=[]
 for start,stop,id in ranges:
  if start>cursor:parts.append((cursor,start,None))
  parts.append((start,stop,id));cursor=stop
 if cursor<total:parts.append((cursor,total,None))
 for i,(start,stop,id) in enumerate(parts):
  dest=out/f'part-{i:02}.mp4';count=stop-start
  if id:
   name='repair-key-'+id
   subprocess.run(['node',str(PROJECT/'scripts/render-samsung-energy.mjs'),'range','--from',str(start),'--to',str(stop-1),'--name',name,'--bundle-name','seam-fix-bundle','--reuse-bundle','--concurrency','2'],cwd=ROOT,check=True)
   rendered=B/'renders'/(name+'.mp4');ff('-i',rendered,'-map','0:v:0','-an','-c:v','copy','-video_track_timescale','90000',dest)
  else:
   ff('-ss',f'{start/30:.9f}','-i',original,'-map','0:v:0','-frames:v',count,'-an','-c:v','copy','-video_track_timescale','90000',dest)
  meta=probe(dest)
  if int(meta['nb_frames'])!=count:
   if id:raise RuntimeError('Repair frame count mismatch')
   # Fallback only for a non-keyframe-safe copied part; never silently accept extra frames.
   ff('-ss',f'{start/30:.9f}','-i',original,'-map','0:v:0','-frames:v',count,'-an','-c:v','libx264','-preset','fast','-crf','18','-video_track_timescale','90000',dest);meta=probe(dest)
  assert int(meta['nb_frames'])==count,(dest,meta,count)
  receipt.append(dict(part=dest.name,fromFrame=start,toFrameExclusive=stop,sceneRepair=id,frames=count,timeBase=meta['time_base'],sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
  print('PATCH PART',i,start,stop,id,flush=True)
 listing=out/'concat.txt';listing.write_text('\n'.join("file '"+r['part']+"'\nduration "+f"{r['frames']/30:.9f}" for r in receipt),encoding='utf-8')
 target=B/'renders/Samsung-energy-picture-repaired-16x9.mp4';ff('-f','concat','-safe','0','-i',listing,'-map','0:v:0','-an','-c:v','copy','-video_track_timescale','90000',target)
 meta=probe(target);assert int(meta['nb_frames'])==total,(meta,total)
 if abs(float(meta['duration'])-total/30)>.035:
  normalized=B/'renders/Samsung-energy-picture-repaired-normalized-16x9.mp4';ff('-i',target,'-an','-vf','setpts=N/(30*TB)','-r','30','-c:v','libx264','-preset','fast','-crf','18','-video_track_timescale','90000',normalized);target=normalized;meta=probe(target)
 assert int(meta['nb_frames'])==total and abs(float(meta['duration'])-total/30)<.035
 (B/'qa/bounded-repair.json').write_text(json.dumps(dict(original=str(original),originalSHA256=hashlib.sha256(original.read_bytes()).hexdigest(),final=str(target),metadata=meta,parts=receipt,changes=['e07 bandwidth retains already-built vertical connections at full opacity across cut'],scope='Scene rendering changes; untouched intervals copied where frame-safe, each part normalized to 90000 timebase. Prior full picture retained.'),ensure_ascii=False,indent=2),encoding='utf-8')
 print('REPAIRED',target,flush=True)
if __name__=='__main__':main()

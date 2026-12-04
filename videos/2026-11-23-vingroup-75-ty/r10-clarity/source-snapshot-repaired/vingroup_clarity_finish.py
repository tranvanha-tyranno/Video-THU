"""Normalize base/three bounded semantic repairs, exact mix, then full QA."""
from pathlib import Path
import json,subprocess,hashlib
import imageio_ffmpeg
ROOT=Path(__file__).resolve().parents[2];B=ROOT/'videos/2026-11-23-vingroup-75-ty/r10-clarity';F=imageio_ffmpeg.get_ffmpeg_exe()
def ff(*args):subprocess.run([F,'-v','error','-y',*map(str,args)],check=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 plan=json.loads((B/'timeline.json').read_text(encoding='utf-8'));base=B/'renders/picture-full.mp4';outdir=B/'renders/clarity-repair';parts=[];cursor=0
 for s in plan['scenes']:
  if s['id'] not in ['n13','n14','n19']:continue
  start=round(s['start']*30);end=start+round(s['duration']*30)
  if start>cursor:parts.append((base,cursor,start,'retained'))
  parts.append((outdir/('repair-'+s['id']+'.mp4'),0,end-start,s['id']));cursor=end
 if cursor<plan['durationFrames']:parts.append((base,cursor,plan['durationFrames'],'retained'))
 paths=[];receipts=[]
 for i,(src,a,z,scope) in enumerate(parts):
  probe=subprocess.run([F,'-hide_banner','-i',str(src)],capture_output=True,text=True);stream=next(x for x in probe.stderr.splitlines() if 'Video:' in x)
  if 'yuvj420p' in stream and 'bt470bg' in stream:vf='scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1'
  elif 'yuv420p' in stream and 'bt709' in stream:vf='format=yuv420p,setsar=1'
  else:raise RuntimeError('Inspect color metadata: '+stream)
  dest=outdir/f'normalized-{i:02d}.mp4';ff('-ss',a/30,'-i',src,'-frames:v',z-a,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',18,'-r',30,'-video_track_timescale',90000,'-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',dest);paths.append(dest);receipts.append(dict(scope=scope,source=str(src),sourceSHA256=sha(src),sourceFrames=[a,z],frames=z-a,stream=stream,outputSHA256=sha(dest)));print('NORMALIZED',scope,z-a,flush=True)
 listing=outdir/'concat.txt';listing.write_text('\n'.join("file '"+p.name+"'" for p in paths)+'\n',encoding='utf-8');picture=outdir/'picture-corrected.mp4';ff('-f','concat','-safe',0,'-i',listing,'-an','-c:v','copy',picture)
 output=B/'exports/Vingroup-r10-16x9.mp4';ff('-i',picture,'-i',B/'audio/final-mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-ar',48000,'-movflags','+faststart','-shortest',output)
 (B/'qa/assembly.json').write_text(json.dumps(dict(parts=receipts,frames=sum(x['frames'] for x in receipts),outputSHA256=sha(output),audioSHA256=sha(B/'audio/final-mix.wav'),captionPolicy='optional external SRT, no burned full sentences'),ensure_ascii=False,indent=2),encoding='utf-8');print('ASSEMBLED',output,flush=True)
if __name__=='__main__':main()

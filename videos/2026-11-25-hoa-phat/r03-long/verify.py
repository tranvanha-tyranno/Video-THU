from pathlib import Path
import json,sys,subprocess,re,hashlib
import numpy as np
from PIL import Image,ImageOps,ImageDraw
import imageio_ffmpeg
B=Path(__file__).resolve().parent;QA=B/'qa';FF=imageio_ffmpeg.get_ffmpeg_exe();N=17550;SR=30
def cmd(args):return subprocess.run([FF,'-hide_banner',*args],check=True,capture_output=True)
def main():
 vid=B/'Hoa-Phat-9m45.mp4';tl=json.loads((B/'timeline.json').read_text(encoding='utf8'));photos=json.loads((B/'photos-final.json').read_text(encoding='utf8'))
 # Derive a visual fingerprint directly from each treated photograph, independent of the edit clock.
 # Use the inner photo area only, not labels, line art, mascot or any identity marker.
 templates=[]
 for s in photos:
  im=Image.open(B/'public/long'/(s['id']+'.jpg')).convert('RGB')
  canvas=Image.new('RGB',(1920,1080),'#102637');d=ImageOps.contain(im,(1516,1000));canvas.paste(d,(364+(1516-d.width)//2,40+(1000-d.height)//2))
  templates.append(np.array(canvas.crop((610,260,1590,810)).resize((40,24),Image.Resampling.BOX),dtype=np.float32))
 expected=np.zeros(N,dtype=np.int16)
 for i,s in enumerate(photos,1):expected[s['startFrame']:s['endFrameExclusive']]=i
 ref=np.array(templates);detected=[];distances=[]
 p=subprocess.Popen([FF,'-loglevel','error','-i',str(vid),'-map','0:v:0','-an','-vf','crop=980:550:610:260,scale=40:24:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
 while True:
  raw=p.stdout.read(40*24*3)
  if not raw:break
  im=np.frombuffer(raw,np.uint8).reshape(24,40,3);dist=np.abs(ref-im).mean(axis=(1,2,3));idx=dist.argmin();detected.append(idx+1 if dist[idx]<8 else 0);distances.append(float(dist[idx]))
 assert p.wait()==0 and len(detected)==N
 detected=np.asarray(detected);wrong=np.flatnonzero(detected!=expected)
 data=dict(frames=len(detected),photoFrames=int((detected>0).sum()),percent=float((detected>0).mean()*100),decodedClassMismatches=wrong[:50].tolist(),sourceTemplateMAE_maxInside=round(max(np.asarray(distances)[expected>0]),3),minOutside=round(min(np.asarray(distances)[expected==0]),3),windows=photos)
 log=cmd(['-nostats','-i',str(vid),'-vn','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-']).stderr.decode('utf8','replace')
 data['audio']=json.loads(re.search(r'\{\s*"input_i".*?\}',log,re.S)[0]);data['sha256']=hashlib.sha256(vid.read_bytes()).hexdigest();data['meta']=[l.strip() for l in log.splitlines() if 'Duration:' in l or 'Stream #0:' in l][:3]
 (QA/'verified.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf8')
 print({k:v for k,v in data.items() if k!='windows'},flush=True);assert not len(wrong) and data['photoFrames']==3510
 assert -17<float(data['audio']['input_i'])<-15 and float(data['audio']['input_tp'])<=-4
if __name__=='__main__':main()

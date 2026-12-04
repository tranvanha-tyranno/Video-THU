import json,hashlib,subprocess,concurrent.futures
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
B=Path(__file__).resolve().parent
PUBLIC=B.parents[3]/'workflows/reference-video/cinematic/public/vingroup-upgrade/media'
FF=imageio_ffmpeg.get_ffmpeg_exe()
specs=[('construction-cranes-14059249-12s.mp4',(0,0,1280,620)),('pexels-14059249-s012-024.mp4',(0,0,1280,620)),('construction-workers-9991145-12s.mp4',(0,0,1280,620)),('construction-process-disjoint-12s.mp4',(0,0,1280,620)),('vietnam-saigon-twilight-3450024-12s.mp4',(0,0,1280,540)),('vietnam-coastal-city-4388349-12s.mp4',(800,250,400,350)),('pexels-4388349-s012-024.mp4',(800,250,400,350))]
def job(spec):
 name,(x,y,w,h)=spec;src=B/'derivatives'/name;new=src.stem+'-logo-free-crop.mp4';dst=B/'derivatives'/new;assert not dst.exists(),dst
 before=hashlib.sha256(src.read_bytes()).hexdigest()
 vf=f'crop={w}:{h}:{x}:{y},scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1'
 subprocess.run([FF,'-v','error','-n','-i',str(src),'-vf',vf,'-an','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],check=True)
 c=cv2.VideoCapture(str(dst));fps=c.get(cv2.CAP_PROP_FPS);n=int(c.get(cv2.CAP_PROP_FRAME_COUNT));duration=n/fps;times=list(np.arange(0,duration,1))+[duration-1/fps]
 if 'disjoint' in name:times+= [5.9666667,6.0]
 times=sorted(set(float(t) for t in times));thumbw=480;thumbh=270
 sheet=np.zeros((((len(times)+2)//3)*300,1440,3),np.uint8)
 for i,t in enumerate(times):
  c.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,f=c.read();assert ok
  xx=i%3*thumbw;yy=i//3*300;sheet[yy+30:yy+300,xx:xx+thumbw]=cv2.resize(f,(thumbw,thumbh));cv2.putText(sheet,f'{t:.3f}s',(xx+5,yy+22),0,.6,(255,255,255),1)
 c.release();contact=dst.with_suffix('.contact.jpg');cv2.imwrite(str(contact),sheet)
 # Native output stills expose small facade marks hidden by contact-sheet scaling.
 for t in [0,min(6,duration-1/fps),duration-1/fps]:
  c=cv2.VideoCapture(str(dst));c.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,f=c.read();c.release();assert ok;cv2.imwrite(str(dst.with_name(dst.stem+f'-t{t:.3f}.jpg')),f)
 chk=subprocess.run([FF,'-v','error','-i',str(dst),'-f','null','-'],capture_output=True,text=True);assert chk.returncode==0 and not chk.stderr.strip()
 assert hashlib.sha256(src.read_bytes()).hexdigest()==before
 d={'originalFilename':name,'newFilename':new,'sourceDerivativePath':str(src),'outputDerivativePath':str(dst),'publicPath':str(PUBLIC/new),'sourceSHA256':before,'outputSHA256':hashlib.sha256(dst.read_bytes()).hexdigest(),'cropCoordinatesXYWH':[x,y,w,h],'cropCoordinateSpace':'Original 1280x720 derivative pixels','filter':vf,'transform':'Source crop then uniform aspect-preserving upscale and centered 1280x720 crop; no stretching, blur, inpainting or generated content.','frames':n,'fps':fps,'durationSeconds':duration,'inspection':{'contactSheet':str(contact),'sampleTimesSeconds':times,'reviewed':False,'continuousWatching':False},'fullDecode':'passed'}
 (B/(dst.stem+'.json')).write_text(json.dumps(d,indent=2),encoding='utf8');print('CROP_READY',new,flush=True);return d
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:results=list(p.map(job,specs))
 (B/'logo-free-crop-pending.json').write_text(json.dumps(results,indent=2),encoding='utf8')

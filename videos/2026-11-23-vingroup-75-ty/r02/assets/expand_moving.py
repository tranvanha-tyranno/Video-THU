import json,copy,hashlib,subprocess,concurrent.futures
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
BASE=Path(__file__).resolve().parent
manifest=json.loads((BASE/'manifest.json').read_text(encoding='utf8'))
def cut(spec):
 sourceID,start,end,subject=spec
 parent=next(a for a in manifest['assets'] if a['id']==sourceID)
 for a in manifest['assets']:
  if a['kind']=='video' and a['rawPath']==parent['rawPath']:
   v=a['selectedInterval'];assert end<=v['sourceStartSeconds'] or start>=v['sourceEndSeconds'],f'overlap {sourceID}'
 ident=f'{sourceID}-s{start:03d}-{end:03d}';dst=BASE/'derivatives'/f'{ident}.mp4'
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-ss',str(start),'-i',str(BASE/parent['rawPath']),'-t',str(end-start),'-vf','scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1','-r','30','-an','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],check=True)
 cap=cv2.VideoCapture(str(dst));count=int(cap.get(cv2.CAP_PROP_FRAME_COUNT));duration=count/30;times=list(np.arange(0,duration,1))+[duration-1/30];sheet=np.zeros((((len(times)+3)//4)*205,1280,3),np.uint8)
 for i,t in enumerate(times):
  cap.set(cv2.CAP_PROP_POS_MSEC,float(t)*1000);ok,frame=cap.read();assert ok
  x=i%4*320;y=i//4*205;sheet[y+25:y+205,x:x+320]=cv2.resize(frame,(320,180));cv2.putText(sheet,f'{sourceID} src {start+t:.2f}s',(x+4,y+17),0,.37,(255,255,255),1)
 cap.release();sheetpath=dst.with_suffix('.contact.jpg');cv2.imwrite(str(sheetpath),sheet)
 d=copy.deepcopy(parent);d['id']=ident;d['parentAssetID']=sourceID;d['actualSubject']=subject;d['derivativePath']=dst.relative_to(BASE).as_posix();d['hash']['derivative']=hashlib.sha256(dst.read_bytes()).hexdigest();d['selectedInterval']={'sourceStartSeconds':start,'sourceEndSeconds':end,'derivativeDurationSeconds':duration};d['derivative']['frames']=count
 d['inspection']={'method':'OpenCV 1Hz plus final frame across full selected interval','contactSheet':sheetpath.relative_to(BASE).as_posix(),'sampleTimesSeconds':[round(float(t),3) for t in times],'sourceSampleTimesSeconds':[round(float(start+t),3) for t in times],'reviewed':False,'continuousWatching':False,'listened':False}
 (BASE/f'{ident}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8');print('READY',ident,duration,flush=True)
if __name__=='__main__':
 specs=[('pexels-7735858',12,24,'Further hand counting and sorting of US-dollar banknotes on wooden table; not VND.'),('pexels-8731467',12,24,'Later continuation of suited men reviewing paperwork; no readable financial statement text.'),('pexels-14059249',12,24,'Later moving perspective on unfinished high-rise apartment structures and cranes; illustrative construction.')]
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:list(p.map(cut,specs))

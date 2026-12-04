import sys,json,hashlib,subprocess,concurrent.futures
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'workflows/reference-video'))
import bread_film_assets as source
BASE=Path(__file__).resolve().parent
source.BATCH=BASE
FF=imageio_ffmpeg.get_ffmpeg_exe()
specs=[
('7735858','close-up-shot-of-a-woman-counting-bank-notes','Mikhail Nilov','banknotes-counting'),
('9991145','people-working-at-a-construction-site','James Cheney','construction-workers'),
('4770824','apartment-buildings-in-an-urban-city','cottonbro studio','apartment-city'),
('14059249','drone-video-of-a-construction-site','utopia 36','construction-cranes'),
('8731467','businessmen-reading-a-paperwork','Mikhail Nilov','office-report'),
('5240899','salesperson-handing-over-the-product-to-customer','Kaboompics.com','customer-handover'),
('7646681','close-up-view-of-people-reading-a-document','Alena Darmel','document-closeup'),
('13761469','drone-footage-of-apartment-buildings','So Kenobi','apartments-sunset'),
]
def job(t):
 ident,slug,creator,subject=t
 cached=BASE/f'pexels-{ident}.json'
 if cached.exists():return json.loads(cached.read_text(encoding='utf8'))
 spec={'pexelsID':ident,'pageURL':f'https://www.pexels.com/video/{slug}-{ident}/','creator':creator,'intendedSubject':subject,'dimensions':['1280_720','1920_1080','3840_2160'],'fps':[25,30,24,50,60,29,23]}
 r=source.acquire(spec)
 if r.get('status')=='download_failed':return r
 raw=BASE/r['file']; cap=cv2.VideoCapture(str(raw));fps=cap.get(cv2.CAP_PROP_FPS);n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT));dur=n/fps;cap.release()
 length=min(12,dur); start=0
 dst=BASE/'derivatives'/f'{subject}-{ident}-12s.mp4'
 subprocess.run([FF,'-v','error','-y','-ss',str(start),'-i',str(raw),'-t',str(length),'-vf','scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1','-r','30','-an','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],check=True)
 cap=cv2.VideoCapture(str(dst));count=int(cap.get(cv2.CAP_PROP_FRAME_COUNT));fps=cap.get(cv2.CAP_PROP_FPS);d=count/fps
 times=list(np.arange(0,d,1))+[max(0,d-1/fps)]
 sheet=np.zeros((((len(times)+3)//4)*205,1280,3),np.uint8);stats=[]
 for i,sec in enumerate(times):
  cap.set(cv2.CAP_PROP_POS_MSEC,float(sec)*1000);ok,frame=cap.read()
  if not ok:raise RuntimeError(f'frame read failed {dst} {sec}')
  frame=cv2.resize(frame,(320,180));x=(i%4)*320;y=(i//4)*205
  sheet[y+25:y+205,x:x+320]=frame;cv2.putText(sheet,f'{subject} {sec:.2f}s',(x+4,y+17),cv2.FONT_HERSHEY_SIMPLEX,.36,(255,255,255),1)
  stats.append(float(frame.mean()))
 cap.release(); sheetpath=dst.with_suffix('.contact.jpg');cv2.imwrite(str(sheetpath),sheet)
 out={'id':f'pexels-{ident}','kind':'video','sourceURL':spec['pageURL'],'mediaURL':r['downloadURL'],'license':'Pexels License','licenseURL':'https://www.pexels.com/license/','creator':creator,'hash':{'algorithm':'sha256','raw':r['sha256'],'derivative':hashlib.sha256(dst.read_bytes()).hexdigest()},'rawPath':r['file'],'derivativePath':dst.relative_to(BASE).as_posix(),'actualSubject':'pending visual review','intendedSubject':subject,'period':None,'location':None,'limits':['Illustrative stock, not Vingroup/VinFast/Vinhomes premises, employees, customers or transactions.','No inference about Vietnamese currency, project funding, current activity or financial amounts.','Pexels restrictions include no implied endorsement and no standalone resale.'],'selectedInterval':{'sourceStartSeconds':start,'sourceEndSeconds':length,'derivativeDurationSeconds':d},'derivative':{'width':1280,'height':720,'fps':fps,'frames':count,'audio':'removed; original bytes retained','transform':'fit and pad; no crop, no watermark added'},'inspection':{'method':'OpenCV timestamped samples every 1 second plus final frame across entire selected interval','contactSheet':sheetpath.relative_to(BASE).as_posix(),'sampleTimesSeconds':[round(float(x),3) for x in times],'reviewed':False,'continuousWatching':False,'listened':False}}
 (BASE/f'{out["id"]}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
 print('DERIVATIVE_READY',out['id'],out['derivativePath'],flush=True);return out
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  for r in pool.map(job,specs): print('RESULT',r['id'],flush=True)

import json,copy,hashlib,subprocess
from pathlib import Path
import cv2,numpy as np,imageio_ffmpeg
B=Path(__file__).resolve().parent
m=json.loads((B/'manifest.json').read_text(encoding='utf8'))
parts=[('pexels-9991145',12,18.1),('pexels-14059249',24,30.1)]
segments=[]
for ident,start,end in parts:
 a=next(x for x in m['assets'] if x['id']==ident)
 for x in m['assets']:
  if x['kind']=='video' and x['rawPath']==a['rawPath']:
   v=x['selectedInterval'];assert end<=v['sourceStartSeconds'] or start>=v['sourceEndSeconds']
 segments.append({'parentAssetID':ident,'rawPath':a['rawPath'],'rawSHA256':a['hash']['raw'],'sourceURL':a['sourceURL'],'mediaURL':a['mediaURL'],'license':a['license'],'licenseURL':a['licenseURL'],'creator':a['creator'],'sourceStartSeconds':start,'sourceEndSeconds':end,'editStartSeconds':len(segments)*6,'editEndSeconds':len(segments)*6+6})
ident='construction-process-disjoint-12s';dst=B/'derivatives'/f'{ident}.mp4'
ff=imageio_ffmpeg.get_ffmpeg_exe()
if not dst.exists():subprocess.run([ff,'-v','error','-n','-ss','12','-i',str(B/segments[0]['rawPath']),'-ss','24','-i',str(B/segments[1]['rawPath']),'-filter_complex','[0:v]setpts=PTS-STARTPTS,trim=duration=6.1,scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,trim=end_frame=180[v0];[1:v]setpts=PTS-STARTPTS,trim=duration=6.1,scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,trim=end_frame=180[v1];[v0][v1]concat=n=2:v=1:a=0[out]','-map','[out]','-an','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],check=True)
c=cv2.VideoCapture(str(dst));n=int(c.get(cv2.CAP_PROP_FRAME_COUNT));assert n==360,n
times=list(np.arange(0,12,1))+[5.9666667,6.0,11.9666667];times=sorted(set(times));sheet=np.zeros((((len(times)+3)//4)*205,1280,3),np.uint8)
for i,t in enumerate(times):
 c.set(cv2.CAP_PROP_POS_MSEC,float(t)*1000);ok,f=c.read();assert ok;x=i%4*320;y=i//4*205;sheet[y+25:y+205,x:x+320]=cv2.resize(f,(320,180));cv2.putText(sheet,f'construction edit {t:.2f}s',(x+4,y+17),0,.4,(255,255,255),1)
c.release();contact=dst.with_suffix('.contact.jpg');cv2.imwrite(str(contact),sheet)
a=copy.deepcopy(next(x for x in m['assets'] if x['id']==parts[0][0]));a['id']=ident;a['creator']='James Cheney; utopia 36';a['sourceSegments']=segments
a['actualSubject']='Two-shot real construction edit: workers guide crane-lifted steel (source 9991145 12–18s), then unfinished apartment structures and crane (source 14059249 24–30s). Separate sites; no claimed continuity.'
a['derivativePath']=dst.relative_to(B).as_posix();a['hash']['derivative']=hashlib.sha256(dst.read_bytes()).hexdigest();a['selectedInterval']={'sourceStartSeconds':0,'sourceEndSeconds':12,'derivativeDurationSeconds':12,'basis':'Edited sequence clock. Actual raw source intervals are in sourceSegments; rawPath/hash.raw reference the first source only.'};a['derivative']['frames']=360;a['derivative']['transform']='Two aspect-fit real shots, hard cut at 6s; no time stretch, loop, or added watermark.'
a['limits'].append('Two separate illustrative construction sites; hard cut at 6s does not establish same-site continuity. SourceSegments contains both source/license/hash receipts.')
a['inspection']={'method':'OpenCV 1Hz plus samples on both sides of cut and final frame','contactSheet':contact.relative_to(B).as_posix(),'sampleTimesSeconds':[float(t) for t in times],'reviewed':False,'continuousWatching':False,'listened':False}
(B/f'{ident}.json').write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf8');print('READY',ident,flush=True)

from build import B,O,Q,P,F,tl,shots,smap
import subprocess as sp,numpy as np,cv2,json,re,hashlib
from PIL import Image,ImageDraw
V=B/'Hoa-Phat-canh-quay-that.mp4'
def cmd(xs):return sp.run([F,'-hide_banner',*map(str,xs)],check=True,capture_output=True)
def small(path):return np.frombuffer(cmd(['-loglevel','error','-i',path,'-an','-vf','scale=96:54:flags=area','-pix_fmt','gray','-f','rawvideo','-']).stdout,'uint8').reshape(-1,54,96)
def check():
 a=small(V);assert len(a)==17550,len(a);n=0;tested=[];imgs=[];mins=[];old=np.load(Q/'old.npy') if (Q/'old.npy').exists() else None
 srcs={k:cv2.VideoCapture(str(B/'originals'/file)) for k,file in [('film','dungquat.mp4'),('qsp','qsp-full.mp4')]}
 cap=cv2.VideoCapture(str(V));assert cap.get(3)==1920 and cap.get(4)==1080 and abs(cap.get(5)-30)<.001
 for key,entries in shots.items():
  f=smap[key]['fromFrame']
  for i,(name,t,count) in enumerate(entries):
   clip=small(P/(key+'-'+str(i)+'.mp4'));assert len(clip)==count
   err=np.abs(a[f:f+count].astype('int16')-clip).mean(axis=(1,2));assert np.max(err)<1.35,(key,i,np.max(err))
   seq=a[f:f+count,2:44,15:40] if name=='qsp' else a[f:f+count,2:44,8:88]
   ds=np.abs(seq[6:].astype('int16')-seq[:-6]).mean(axis=(1,2));assert ds.max()>.48,(key,i,ds.max())
   src=srcs[name];k=count//2;cap.set(cv2.CAP_PROP_POS_FRAMES,f+k);ok,v=cap.read();assert ok
   # Compare the photographed subject, not the editorial graphics.
   region=v[:,256:862] if name=='qsp' else v[0:900];sm=lambda im:cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(48,36),interpolation=cv2.INTER_AREA).flatten()
   rr=[]
   for dt in [-.055,0,.055]:
    src.set(cv2.CAP_PROP_POS_MSEC,(t+k/30+dt)*1000);ok,s=src.read();assert ok
    rr.append(float(np.corrcoef(sm(region),sm(s if name=='qsp' else s[0:900]))[0,1]))
   corr=max(rr)
   if corr<=.82:
    # Use the actual FFmpeg seek and fps sampler rather than OpenCV's approximate container seek at fast edits.
    movie=B/'originals'/('qsp-full.mp4' if name=='qsp' else 'dungquat.mp4')
    vf="fps=30,select=eq(n\\,"+str(k)+"),"+("crop=1920:900:0:0," if name=='film' else '')+"scale=48:36:flags=area"
    raw=cmd(['-loglevel','error','-ss',t,'-i',movie,'-an','-vf',vf,'-frames:v','1','-pix_fmt','gray','-f','rawvideo','-']).stdout
    corr=float(np.corrcoef(sm(region),np.frombuffer(raw,np.uint8))[0,1])
   assert corr>.82,(key,i,corr)
   imgs.append((key+' / '+str(round(t,1)),cv2.cvtColor(cv2.resize(v,(246,138)),cv2.COLOR_BGR2RGB)));tested.append(dict(id=key,frame=f,count=count,source=name,sourceIn=t,sourceCorrelation=round(corr,3),meanMotion=round(float(ds.mean()),2)));f+=count;n+=count
 assert n==3510
 for pg,start in enumerate(range(0,len(imgs),20)):
  fs=imgs[start:start+20];im=Image.new('RGB',(1000,158*((len(fs)+3)//4)));d=ImageDraw.Draw(im)
  for j,(s,v) in enumerate(fs):
   x=j%4*250;y=j//4*158;im.paste(Image.fromarray(v),(x,y));d.text((x,y+138),s)
  im.save(Q/f'final-{pg}.jpg',quality=93)
 for c in srcs.values():c.release()
 cap.release();log=cmd(['-nostats','-i',V,'-vn','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-']).stderr.decode('utf8','replace');aud=json.loads(re.search(r'\{\s*"input_i".*?\}',log,re.S)[0]);assert -17.4<float(aud['input_i'])<-15 and float(aud['input_tp'])<=-4
 script=(B/'loi-dan.txt').read_text('utf8').lower();assert not any(x in script for x in ['bức ảnh','trong ảnh','chụp ảnh','bức chụp','tấm ảnh','trong phòng','tham quan','phông sự kiện'])
 q=dict(frames=len(a),actualFootageFrames=n,seconds=len(a)/30,footagePercent=100*n/len(a),sources=tested,audio=aud,sha256=hashlib.sha256(V.read_bytes()).hexdigest())
 (Q/'report.json').write_text(json.dumps(q,ensure_ascii=False,indent=2),'utf8');print(q['seconds'],n,len(tested),aud['input_i'],aud['input_tp'],q['sha256'])
if __name__=='__main__':check()


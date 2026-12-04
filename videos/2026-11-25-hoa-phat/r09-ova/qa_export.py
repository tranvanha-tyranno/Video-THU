from production import *
import cv2
from PIL import ImageDraw
def gray(path,opts=()):
    data=sp.check_output([F,'-v','error','-i',str(path),'-an','-vf','scale=80:45:flags=area','-pix_fmt','gray',*opts,'-f','rawvideo','-'])
    return np.frombuffer(data,np.uint8).reshape(-1,45,80)
def verify():
    v=B/'Hoa-Phat-OVA.mp4';tl=read(B/'timeline.json');sources=read(Q/'sources.json');n=sum(x['n'] for x in tl)
    c=cv2.VideoCapture(str(v));assert c.isOpened() and (c.get(3),c.get(4),c.get(7))==(1920,1080,n) and abs(c.get(5)-30)<.00001
    grid=Image.new('RGB',(1000,((len(tl)+2+3)//4)*158));d=ImageDraw.Draw(grid)
    for j,(label,i) in enumerate([(q['id'],q['start']+q['n']//2) for q in tl]+[('00:59',1770),('04:12',7560)]):
        c.set(1,i);ok,im=c.read();assert ok,(label,i);x=j%4*250;y=j//4*158
        grid.paste(Image.fromarray(cv2.cvtColor(cv2.resize(im,(250,141)),cv2.COLOR_BGR2RGB)),(x,y));d.text((x+4,y+142),f'{label} {i/30:.1f}s',fill='white')
    c.release();grid.save(Q/'master-grid.jpg',quality=93)
    a=gray(v);assert len(a)==n
    result=[]
    for q in sources:
        f=q['start'];m=q['n'];mid=m//2
        orig=sp.check_output([F,'-v','error','-ss',str(q['sourceTime']),'-i',q['file'],'-an','-vf',f"fps=30,select=eq(n\\,{mid}),{q['filter']},scale=80:45:flags=area",'-frames:v','1','-pix_fmt','gray','-f','rawvideo','-'])
        o=np.frombuffer(orig,np.uint8).reshape(45,80);idx=np.s_[5:32,11:70]
        corr=float(np.corrcoef(o[idx].ravel(),a[f+mid][idx].ravel())[0,1]);assert corr>.92,(q,corr)
        dif=np.abs(a[f+4:f+m,5:32,11:70].astype('int16')-a[f:f+m-4,5:32,11:70]).mean((1,2));assert dif.max()>.25
        result.append(dict(start=f,n=m,source=q['source'],centralCorrelation=round(corr,4),motion=round(float(dif.max()),3)))
    real=sum(x['n'] for x in sources);assert real*5==n and any(q['scene']=='P02' and q['start']<=1770<q['start']+q['n'] for q in sources)
    audio=sp.run([F,'-hide_banner','-nostats','-i',str(v),'-vn','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-'],capture_output=True,check=True).stderr.decode('utf8','replace')
    met=json.loads(re.search(r'\{\s*"input_i".*?\}',audio,re.S)[0]);assert -17.5<float(met['input_i'])<-15 and float(met['input_tp'])<=-4,met
    assert 'nhé' not in (B/'Hoa-Phat-OVA.srt').read_text('utf8').lower()
    dest=Path.home()/'Documents/output/Hoa-Phat-r09-OVA';dest.mkdir(exist_ok=True,parents=True)
    hashes={}
    for p in [v,B/'Hoa-Phat-OVA.srt']:
        out=dest/p.name;shutil.copy2(p,out);h=hashlib.sha256(p.read_bytes()).hexdigest();assert hashlib.sha256(out.read_bytes()).hexdigest()==h;hashes[p.name]=h
    report=dict(frames=n,realFrames=real,duration=n/30,cuts=result,loudness=met,hashes=hashes);save(Q/'verified.json',report);print(n,real,met['input_i'],met['input_tp'],dest)
if __name__=='__main__':verify()

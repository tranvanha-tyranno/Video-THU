from finish import *
import hashlib, shutil
import cv2
from PIL import Image,ImageDraw
def packets(path):
    data=sp.check_output([F,'-hide_banner','-v','error','-i',str(path),'-map','0:v:0','-c','copy','-f','framehash','-hash','md5','-']).decode()
    rows=[line.split(',') for line in data.splitlines() if line and line[0]!='#']
    return [r[-1].strip() for r in sorted(rows,key=lambda r:int(r[2]))]
def compare():
    prev=packets(A/'Hoa-Phat-HRC.mp4'); cur=packets(master)
    assert len(prev)==len(cur)==17550
    verified=json.loads((A/'qa/verified.json').read_text('utf8'))['verified']
    for s in verified:
        i,n=s['start'],s['frames']; assert prev[i:i+n]==cur[i:i+n],(i,n)
    assert sum(s['frames'] for s in verified)==3510 and prev[1770]==cur[1770]
    c=cv2.VideoCapture(str(master)); assert (c.get(3),c.get(4),c.get(7))==(1920,1080,17550) and abs(c.get(5)-30)<.00001
    ims=[]
    for f in [7,50,100,176,207,229,305,389,480,592,633,634,1013,1015,1067,1277,1280,1770]:
        c.set(1,f); ok,fr=c.read();assert ok;ims.append((f,cv2.cvtColor(cv2.resize(fr,(320,180)),cv2.COLOR_BGR2RGB)))
    c.release(); sheet=Image.new('RGB',(960,1200));draw=ImageDraw.Draw(sheet)
    for j,(f,im) in enumerate(ims):
        x,y=(j%3)*320,(j//3)*200;sheet.paste(Image.fromarray(im),(x,y));draw.text((x+3,y+181),f'{f/30:.2f}s',fill='white')
    sheet.save(Q/'final-grid.jpg',quality=92)
    return {'checkedRealSections':len(verified),'realFrames':3510,'allRealVideoPacketsUnchanged':True,'frameAt59SecondsUnchanged':True,'frames':len(cur),'fps':30}
def audio():
    log=sp.run([F,'-hide_banner','-nostats','-i',str(master),'-map','0:a:0','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-'],capture_output=True,check=True).stderr.decode('utf8','replace')
    q=json.loads(re.search(r'\{\s*"input_i".*?\}',log,re.S)[0]);assert -17.5<float(q['input_i'])<-15 and float(q['input_tp'])<=-4,q
    return q
def delivery():
    v=compare(); v['audio']=audio()
    dest=Path.home()/'Documents/output/Hoa-Phat-r08-mo-kenh';dest.mkdir(exist_ok=True,parents=True); v['delivered']={}
    for p in [master,B/'Mo-dau-Su-that-an-giau.mp4',B/'Hoa-Phat-mo-kenh.srt']:
        t=dest/p.name;shutil.copy2(p,t)
        def sig(p):
            with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
        a=sig(p);assert a==sig(t);v['delivered'][t.name]=a
    dump(Q/'verified.json',v);print(json.dumps(v,indent=2))
if __name__=='__main__':delivery()

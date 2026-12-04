from film import *
import numpy as np, re, hashlib, cv2
def main():
    plan=read('plan.json');master=E/'GoPro-OVA-16x9.mp4'; total=sum(s['n'] for s in plan)
    p=sp.Popen([F,'-hide_banner','-loglevel','error','-xerror','-threads','4','-i',str(master),'-map','0:v:0','-an','-filter_threads','2','-vf','scale=320:180','-pix_fmt','rgb24','-vsync','0','-threads','1','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
    take=[];still={};sheets=[]
    for s in plan:
        a=round(s['start']*30)
        still[a+s['n']//2]=s['id']
        for v in s['shots']:
            start=a+v['at'];end=start+v['n'];take.append((start,end,v,s))
            for at in [start+2,start+v['n']//2,end-3]:still[at]=v['id']
    images={}; refs={}
    for start,end,v,s in take:
        data=sp.check_output([F,'-loglevel','error','-ss',str(v['sourceAt']),'-threads','2','-i',str(B/v['file']),'-an','-filter_threads','1','-vf','fps=30,scale=160:90:force_original_aspect_ratio=decrease,pad=160:90:(ow-iw)/2:(oh-ih)/2:color=0x173238','-frames:v',str(v['n']),'-pix_fmt','rgb24','-threads','1','-f','rawvideo','-'])
        refs[start]=np.frombuffer(data,np.uint8).reshape(-1,90,160,3)
    i=0;errs=[]
    while True:
        b=p.stdout.read(320*180*3)
        if not b:break
        assert len(b)==320*180*3
        if i in still:images[i]=Image.frombytes('RGB',(320,180),b)
        for a,z,v,s in take:
            if a<=i<z:
                actual=np.frombuffer(b,np.uint8).reshape(180,320,3)
                center=cv2.resize(actual,(160,90),interpolation=cv2.INTER_AREA)[39:76,55:107].astype(float)
                expected=refs[a][i-a,39:76,55:107].astype(float)
                errs.append(np.abs(center-expected).mean());break
        i+=1
    assert p.wait()==0 and i==total and len(errs)==total//5
    def sheet(group,path):
        out=Image.new('RGB',(3*320,math.ceil(len(group)/3)*203),'#21363d');d=ImageDraw.Draw(out)
        for j,idx in enumerate(group):
            x=j%3*320;y=j//3*203;out.paste(images[idx],(x,y));txt(d,(x+8,y+181),still[idx],13,'white')
        out.save(Q/path,quality=86)
    for j in range(0,len(take),4):sheet([i for a,z,_,_ in take[j:j+4] for i in [a+2,(a+z)//2,z-3]],f'phone-{j//4}.jpg')
    for j in range(0,len(plan),12):sheet([round(s['start']*30)+s['n']//2 for s in plan[j:j+12]],f'final-scenes-{j//12}.jpg')
    r=sp.run([F,'-hide_banner','-i',str(master),'-map','0:a:0','-af','loudnorm=I=-16:LRA=8:TP=-4:print_format=json','-f','null','-'],capture_output=True,encoding='utf8',errors='replace',check=True)
    loud=json.loads(re.findall(r'\{[^}]+\}',r.stderr)[-1]);cap=cv2.VideoCapture(str(master))
    info=dict(frames=i,seconds=i/30,fps=cap.get(cv2.CAP_PROP_FPS),width=int(cap.get(3)),height=int(cap.get(4)),full_video_decode=True,subtitleStream='mov_text' in r.stderr,originalMatches=len(errs),meanPixelDifference=round(float(np.mean(errs)),2),p95PixelDifference=round(float(np.percentile(errs,95)),2),loudness=loud['input_i'],truePeak=loud['input_tp'],size=master.stat().st_size,sha256=hashlib.file_digest(master.open('rb'),'sha256').hexdigest());cap.release()
    print(info,flush=True);save('qa/final.json',info)
    assert info['subtitleStream'] and abs(info['fps']-30)<.00001 and info['width']==1920 and info['height']==1080 and float(info['truePeak'])<=-4 and info['p95PixelDifference']<15
if __name__=='__main__':main()

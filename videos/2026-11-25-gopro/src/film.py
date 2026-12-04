"""Frame compositor. The scene clock comes exclusively from the local OVA6 takes."""
from pathlib import Path
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import math, json, sys, subprocess as sp
from PIL import Image, ImageDraw, ImageFont, ImageOps
import imageio_ffmpeg
import fitz

B=Path(__file__).resolve().parents[1]; R=B.parents[1]
REF=R/'videos/2026-11-25-hoa-phat/r09-ova/public'
F=imageio_ffmpeg.get_ffmpeg_exe(); W,H=1280,720
P=B/'parts'; Q=B/'qa'; E=B/'exports'
for d in (P,Q,E): d.mkdir(exist_ok=True)
def read(p): return json.loads((B/p).read_text('utf8'))
def save(p,v): (B/p).write_text(json.dumps(v,indent=2,ensure_ascii=False),'utf8')
def ff(*args): sp.run([F,'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
@lru_cache(None)
def font(n,display=False): return ImageFont.truetype(str(REF/'fonts'/('Baloo2-ExtraBold.ttf' if display else 'BeVietnamPro-Bold.ttf')),n)
@lru_cache(None)
def spr(path,w,h):
    im=Image.open(path).convert('RGBA'); im=im.crop(im.getbbox())
    return ImageOps.contain(im,(w,h),Image.Resampling.LANCZOS)
def paste(im,a,x,y): im.paste(a,(int(x),int(y)),a if a.mode=='RGBA' else None)
@lru_cache(None)
def opener(): return Image.open(REF/'open.png').convert('RGB').resize((W,H),Image.Resampling.LANCZOS)
INK='#172f37'; GOLD='#f4bc56'; WHITE='#fbf5e6'; TEAL='#4cae9d'; RED='#d26150'
def ease(z):
    z=min(1,max(0,z));return z*z*(3-2*z)
def txt(d,xy,s,n,c,display=False,anchor='la'):d.text(xy,s,font=font(n,display),fill=c,anchor=anchor)
POSE={'pov':('11-point-right','10-amazed'),'market':('05-questioning','14-point-up'),'retail':('11-point-right','05-questioning'),'phone':('06-idea','11-point-right'),'drone':('11-point-right','07-worried'),'service':('06-idea','16-confident'),'cash':('07-worried','11-point-right'),'deal':('05-questioning','11-point-right'),'end':('16-confident','12-waving')}
def brand(im,sc,i,t,dur):
    kind=sc['kind']; poses=POSE.get(kind,POSE['market'])
    switch= sc.get('switch',dur*.55)
    pose=poses[t>=switch];base=spr(REF/'samsung-energy/owl'/(pose+'.png'),205,219)
    y=698-base.height-2*math.sin(2.6*t)
    paste(im,base,(222-base.width)/2,y)
    a=spr(REF/'logo.png',77,69);paste(im,a,W-27-a.width,17)

@lru_cache(None)
def evidence_base(key,pg,value,title,unit,src,show=None,legend='Đơn vị: nghìn USD'):
    path=B/'evidence'/(key+'.pdf')
    doc=fitz.open(path if path.exists() else B/'research'/(key+'.pdf'));p=doc[pg-1]
    hit=p.search_for(value)[0]
    if key=='karma-recall':
        p.draw_rect(fitz.Rect(42,82,195,138),color=None,fill=(1,1,1),overlay=True)
    if key=='fy15':
        p.draw_rect(fitz.Rect(31,40,178,93),color=None,fill=(1,1,1),overlay=True)
    pix=p.get_pixmap(matrix=fitz.Matrix(2.2,2.2),alpha=False)
    page=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    im=Image.new('RGB',(W,H),'#213b40');d=ImageDraw.Draw(im)
    for y in range(0,720,32):d.line((0,y,1280,y-190),fill='#254146',width=1)
    box=ImageOps.contain(page,(470,660),Image.Resampling.LANCZOS)
    bx,by=245,30;im.paste(box,(bx,by))
    rect=(bx+hit.x0*box.width/p.rect.width-4,by+hit.y0*box.height/p.rect.height-3,bx+hit.x1*box.width/p.rect.width+4,by+hit.y1*box.height/p.rect.height+3)
    d.rectangle(rect,outline='#bc4034',width=3)
    tx=746;d.line((tx,251,1211,251),fill=GOLD,width=3)
    txt(d,(tx,168),title,37,WHITE,True);txt(d,(tx,272),unit,28,'#bbd7ca')
    txt(d,(tx,331),show or value,70,GOLD,True)
    txt(d,(tx,505),src,21,WHITE);txt(d,(tx,547),legend,19,'#bbd7ca')
    return im

def product(im,photo):
    im.paste('#203f45',(0,0,W,H));d=ImageDraw.Draw(im)
    a=spr(B/photo,670,555); paste(im,a,530+(650-a.width)//2,355-a.height//2)
    txt(d,(70,120),'GoPro',85,WHITE,True);txt(d,(74,245),'HERO đời dùng phim',26,'#a9d6ce')

def model(im,shot,f,n):
    # Place a live diagram in unused image space. One changing operation per shot.
    typ=shot['effect']; t=f/30; u=ease(f/max(1,n-1)); pos=shot.get('corner','upper-left')
    gx=225 if 'left' in pos else 1010; gy=153 if 'upper' in pos else 548
    tile=Image.new('RGBA',(220,178));x,y=110,92
    d=ImageDraw.Draw(tile)
    d.rounded_rectangle((x-105,y-88,x+105,y+79),radius=28,fill='#19343f',outline='#ddbd7d',width=3)
    def line(points,col,width):d.line([(x+int(a),y+int(b)) for a,b in points],fill=col,width=width,joint='curve')
    def camera(a,b,k=1):
        a=x+int(a);b=y+int(b)
        d.rounded_rectangle((a-22*k,b-14*k,a+22*k,b+14*k),radius=int(5*k),fill='#7ab7b0',outline=WHITE,width=2)
        d.ellipse((a,b-10*k,a+17*k,b+7*k),fill=INK,outline=WHITE,width=2)
    if typ in ('turn','hands','mount'):
        lean=0 if typ=='hands' else math.sin((u-.45)*3)*22
        line([(-68,15),(-49,15+lean),(-27,5+lean),(26,-5-lean),(49,-14-lean),(68,-13-lean)],WHITE,7)
        line([(0,8),(0,-12)],GOLD,6)
        camera(0,-20-32*(1-ease(u*2.4)))
        for side,basey in [(-1,15+lean),(1,-14-lean)]:
            grip=ease(u*2.3) if typ=='hands' else 1
            dx=side*(59+12*(1-grip));dy=basey+12*(1-grip)
            line([(dx+side*9,dy+17),(dx,dy+3)],GOLD,10)
            d.rounded_rectangle((x+dx-10,y+dy-6,x+dx+10,y+dy+6),radius=4,fill=GOLD)
        lab='Hai tay giữ lái' if typ=='hands' else 'Hướng vào cua'
    elif typ=='kite':
        points=[(-64+q*114,23-47*q+17*math.sin(4*q)) for q in (i/48 for i in range(49))]
        count=max(2,int(48*u));line(points[:count],TEAL,6);a,b=points[count-1]
        line([(a-9,b+6),(a+9,b-6)],GOLD,7);line([(a,b),(a+10,b-24)],WHITE,2)
        lab='Vệt nước sau ván'
    elif typ in ('water','pov','view'):
        a=-54+u*36;b=2-8*math.sin(u*3.14)
        line([(a+15,b),(a+68,b-25),(a+68,b+26),(a+15,b)],TEAL,3)
        camera(a,b); lab='Góc nhìn theo máy'
        d.ellipse((x+45-40*u,y-7,x+62-40*u,y+10),fill=GOLD)
    elif typ=='coast':
        for j in range(3):
            off=-94+j*83-int(u*65)
            line([(max(-88,off),19),(max(-88,min(87,off+35)),10),(max(-88,min(87,off+75)),18)],TEAL,3)
        a=-45+75*u
        line([(a-24,-16),(a,-7),(a+24,-16)],WHITE,4)
        camera(a,-8,.55);line([(a+2,3),(a-11,23),(a+16,23),(a+2,3)],GOLD,2)
        lab='Dọc đường bờ biển'
    elif typ in ('drone','lift','battery'):
        h=14-36*ease(u*1.45)
        for off in (-40,40):
            line([(0,h),(off,h-9),(off,h-20)],WHITE,5)
            line([(off-17,h-22),(off+17,h-22)],TEAL,4)
        camera(0,h+2,.75);d.line((x-68,y+35,x+68,y+35),fill=GOLD,width=3);lab='Máy lên cao'
    elif typ=='store':
        for j in range(3):
            dx=-59+j*50
            if j==2:dx+=int(22*u)
            camera(dx,0,.7)
        lab='Một máy, nhiều mùa'
    else:
        camera(-45,-4);line([(-18,-4),(20,-4),(20,-30),(66,-30),(66,21),(20,21),(20,-4)],TEAL,3)
        xx=x-16+int(57*u);d.ellipse((xx-7,y-11,xx+7,y+3),fill=GOLD);lab='Gửi đoạn quay'
    txt(d,(x,y+54),lab,19,WHITE,anchor='mm')
    tile=tile.resize((318,257),Image.Resampling.BICUBIC);paste(im,tile,gx-159,gy-129)

class Decoder:
    def __init__(self,s):
        self.proc=sp.Popen([F,'-loglevel','error','-threads','2','-ss',str(s['sourceAt']),'-i',str(B/s['file']),'-an','-filter_threads','1','-vf','fps=30,scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:color=0x173238,setsar=1','-frames:v',str(s['n']),'-pix_fmt','rgb24','-threads','1','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
    def next(self):
        data=self.proc.stdout.read(W*H*3);assert len(data)==W*H*3,'source ended before selected window';return Image.frombytes('RGB',(W,H),data)
    def close(self):
        self.proc.stdout.close(); assert self.proc.wait()==0

def render(i):
    from art import draw_scene
    plan=read('plan.json');sc=plan[i]; n=sc['n'];dur=n/30
    part=P/(sc['id']+'.mp4')
    proc=sp.Popen([F,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0','-an','-filter_threads','1','-vf','scale=1920:1080:flags=bicubic,setsar=1','-c:v','libx264','-preset','veryfast','-crf','18','-threads','3','-pix_fmt','yuv420p','-video_track_timescale','90000',str(part)],stdin=sp.PIPE)
    dec=None
    try:
        for f in range(n):
            s=next((s for s in sc['shots'] if s['at']<=f<s['at']+s['n']),None)
            ev=next((s for s in sc.get('pages',[]) if s['at']<=f<s['at']+s['n']),None)
            isphoto=sc.get('photo') and sc['photo']['at']<=f<sc['photo']['at']+sc['photo']['n']
            if s:
                if f==s['at']: dec=Decoder(s)
                im=dec.next();model(im,s,f-s['at'],s['n'])
                if f==s['at']+s['n']-1:dec.close();dec=None
            elif sc['kind']=='open':
                im=opener().copy()
                glint=ease(f/25)*(1-ease((f-37)/42))
                if glint:
                    layer=Image.new('RGBA',im.size);d=ImageDraw.Draw(layer)
                    d.polygon([(432,432),(564,359),(564,447)],fill=(255,216,112,int(28*glint)))
                    paste(im,layer,0,0)
            elif ev: im=evidence_base(*ev['args']).copy()
            elif isphoto: im=Image.new('RGB',(W,H));product(im,sc['photo']['file'])
            else:
                im=Image.new('RGB',(W,H));draw_scene(im,sc,f/30,dur,i)
            if sc['kind']!='open':brand(im,sc,i,f/30,dur)
            if f in {n//5,n//2,4*n//5}: im.resize((480,270)).save(Q/f"{sc['id']}-{f}.jpg",quality=88)
            proc.stdin.write(im.tobytes())
    finally:
        proc.stdin.close();rc=proc.wait()
    assert rc==0; print(sc['id'],n,flush=True)

def assemble():
    plan=read('plan.json')
    ls=P/'parts.ffconcat';ls.write_text('ffconcat version 1.0\n'+''.join("file '"+s['id']+".mp4'\nduration "+str(round(s['n']/30,9))+"\n" for s in plan),'utf8')
    ff('-f','concat','-safe',0,'-i',ls,'-i',B/'audio/mixed.m4a','-i',B/'GoPro.vi.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','copy','-c:s','mov_text','-metadata:s:s:0','language=vie','-disposition:s:0','0','-metadata','title=Đế chế GoPro sụp đổ thế nào?','-metadata','comment='+(B/'media/CREDITS.md').read_text('utf8'),'-movflags','+faststart',E/'GoPro-OVA-16x9.mp4')
    import shutil
    shutil.copy2(B/'GoPro.vi.srt',E/'GoPro-OVA-16x9.vi.srt')
    shutil.copy2(B/'media/CREDITS.md',E/'CREDITS.md')

if __name__=='__main__':
    if sys.argv[1]=='assemble': assemble()
    else:
        plan=read('plan.json'); jobs=list(range(len(plan))) if len(sys.argv)==2 else [int(x) for x in sys.argv[2:]]
        with ProcessPoolExecutor(max_workers=3) as ex:list(ex.map(render,jobs))

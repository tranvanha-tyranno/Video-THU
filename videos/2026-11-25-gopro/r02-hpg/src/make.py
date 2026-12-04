from pathlib import Path
import sys, json, math, subprocess as sp, shutil
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageOps
import numpy as np
V=Path(__file__).resolve().parents[1];B=V.parent;sys.path.append(str(B/'src'))
import film as old
import live
F=old.F;E=V/'exports';P=V/'parts';Q=V/'qa'
for d in (E,P,Q):d.mkdir(exist_ok=True)
def dump(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf8')
def plans():
    p=old.read('plan.json')
    # Eliminate sub-second illustrative flashes after the two long POV sequences.
    debt=0
    for s in p:
        if s['shots']:
            last=max(s['shots'],key=lambda w:w['at']);tail=s['n']-last['at']-last['n']
            if 0<tail<12:last['n']+=tail;debt+=tail
    p[13]['shots'][0]['n']-=debt
    assert sum(s['n'] for s in p)==sum(v['n'] for s in p for v in s['shots'])*5
    return p
@lru_cache(None)
def paper():
    rng=np.random.default_rng(8);grain=rng.normal(0,2.8,(720,1280,1))
    return Image.fromarray(np.clip(np.array([239,221,191])+grain,0,255).astype('uint8'))
@lru_cache(None)
def page(args):
    key,pg,val,title,unit,source,show,legend=args
    path=B/'evidence'/(key+'.pdf')
    doc=old.fitz.open(path if path.exists() else B/'research'/(key+'.pdf'));p=doc[pg-1]
    for k,box in [('karma-recall',(42,82,195,138)),('fy15',(31,40,178,93))]:
        if key==k:p.draw_rect(old.fitz.Rect(*box),color=None,fill=(1,1,1),overlay=True)
    hit=p.search_for(val)[0];pix=p.get_pixmap(matrix=old.fitz.Matrix(1.6,1.6),alpha=False)
    a=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);a=ImageOps.contain(a,(440,621),Image.Resampling.LANCZOS)
    x,y=752,56;im=paper().copy();d=ImageDraw.Draw(im)
    for j in [12,7,3]:d.rectangle((x+j,y+j,x+j+a.width,y+j+a.height),fill=['#b3a386','#c7bba5','#dbcfb8'][[12,7,3].index(j)])
    im.paste(a,(x,y));rect=[x+hit.x0*a.width/p.rect.width-3,y+hit.y0*a.height/p.rect.height-2,x+hit.x1*a.width/p.rect.width+3,y+hit.y1*a.height/p.rect.height+2]
    d.line((198,170,661,170),fill='#9c855c',width=2)
    old.txt(d,(198,110),title,46,'#213239',True);old.txt(d,(198,198),unit,25,'#526859')
    sz=72
    while d.textlength(show,font=old.font(sz,True))>491:sz-=1
    old.txt(d,(194,282),show,sz,'#256b5c',True)
    old.txt(d,(202,421),legend,23,'#485852');old.txt(d,(221,646),source,20,'#5e6054')
    return im,rect
def evidence(ev,f):
    im,rect=page(tuple(ev['args']));im=im.copy();d=ImageDraw.Draw(im);x,y,X,Y=rect
    u=old.ease((f+3)/17);seq=[(x,y),(X,y),(X,Y),(x,Y),(x,y)];count=int(u*4)
    points=seq[:count+1]
    if count<4:
        a,b=seq[count],seq[count+1];k=u*4-count;points+=[(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)]
    if len(points)>1:d.line(points,fill='#a44337',width=3)
    d.line((201,391,201+385*u,391),fill='#bb9455',width=4);return im
def art(i,im,s,f):
    if i<=9 or i==27:from early import draw
    elif i<=17:from middle import draw
    else:from late import draw
    draw(im,s,f,s['n'])
@lru_cache(None)
def photo():
    a=Image.open(B/'media/film-hero-display.jpg').convert('RGB');a=ImageOps.contain(a,(585,460),Image.Resampling.LANCZOS)
    im=paper().copy();d=ImageDraw.Draw(im);x=644+(550-a.width)//2;y=354-a.height//2
    d.rectangle((x-9,y-9,x+a.width+9,y+a.height+9),fill='#fbf3df',outline='#a2937c',width=2);im.paste(a,(x,y))
    old.txt(d,(164,177),'GoPro',91,'#283c43',True);old.txt(d,(171,318),'HERO đời dùng phim',31,'#526455')
    return im
def getframe(i,s,f,dec=None):
    for sh in s['shots']:
        if sh['at']<=f<sh['at']+sh['n']:
            if dec is None:
                dec=old.Decoder(dict(sh,sourceAt=sh['sourceAt']+(f-sh['at'])/30,n=1));im=dec.next();dec.close()
            else:im=dec.next()
            live.draw(im,sh,f-sh['at']);break
    else:
        ev=next((a for a in s.get('pages',[]) if a['at']<=f<a['at']+a['n']),None)
        if ev:im=evidence(ev,f-ev['at'])
        elif s.get('photo') and f<s['photo']['n']:im=photo().copy()
        elif i==0:im=old.opener().copy()
        else:im=Image.new('RGB',(1280,720));art(i,im,s,f)
    if i:old.brand(im,s,i,f/30,s['n']/30)
    return im
def job(i):
    s=plans()[i];n=s['n']
    if not i:
        shutil.copyfile(B/'parts/s01.mp4',P/'s01.mp4');return
    output=P/(s['id']+'.mp4');tmp=P/(s['id']+'.partial.mp4')
    proc=sp.Popen([F,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0','-an','-filter_threads','1','-vf','scale=1920:1080:flags=lanczos,setsar=1','-c:v','libx264','-preset','veryfast','-crf','17','-threads','3','-pix_fmt','yuv420p','-video_track_timescale','90000',str(tmp)],stdin=sp.PIPE)
    dec=None
    try:
        for f in range(n):
            sh=next((q for q in s['shots'] if q['at']<=f<q['at']+q['n']),None)
            if sh and sh['at']==f:dec=old.Decoder(sh)
            im=getframe(i,s,f,dec)
            if sh and f+1==sh['at']+sh['n']:dec.close();dec=None
            proc.stdin.write(im.tobytes())
    finally:
        proc.stdin.close();rc=proc.wait()
    assert rc==0;tmp.replace(output);print(s['id'],flush=True)
def assemble():
    p=plans();ls=P/'parts.ffconcat';ls.write_text('ffconcat version 1.0\n'+''.join("file '"+s['id']+".mp4'\nduration "+str(round(s['n']/30,9))+"\n" for s in p),'utf8')
    src=B/'exports/GoPro-OVA-16x9.mp4';out=E/'GoPro-OVA-16x9.mp4'
    old.ff('-f','concat','-safe',0,'-i',ls,'-i',src,'-map','0:v:0','-map','1:a:0','-map','1:s:0','-c','copy','-map_metadata','1','-movflags','+faststart',out)
    shutil.copy2(B/'GoPro.vi.srt',E/'GoPro-OVA-16x9.vi.srt');shutil.copy2(B/'media/CREDITS.md',E/'CREDITS.md');dump(V/'plan.json',p)
def proof():
    out=Image.new('RGB',(1080,640));p=plans()
    for j,(i,f) in enumerate([(2,61),(3,231),(4,104),(10,76),(13,208),(15,335)]):
        im=getframe(i,p[i],f);out.paste(im.resize((360,203)),(j%3*360,j//3*212))
    out.crop((0,0,1080,424)).save(Q/'live-proof.jpg',quality=91)
def check():
    import check as orig
    orig.E=E;orig.Q=Q;orig.read=lambda _:plans();orig.save=lambda _,vals:dump(Q/'final.json',vals);orig.main()
if __name__=='__main__':
    if sys.argv[1]=='render':
        ids=[int(s)-1 for s in sys.argv[2:]] or list(range(28))
        with ProcessPoolExecutor(max_workers=3) as ex:list(ex.map(job,ids))
    else:globals()[sys.argv[1]]()

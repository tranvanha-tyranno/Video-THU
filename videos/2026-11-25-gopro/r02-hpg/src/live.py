"""Transparent OVA props: a mounted camera, a wet housing, a foil board and a gimbal.
The live view inside the illustrated display is sampled from that same source frame.
"""
import math
from PIL import Image,ImageDraw,ImageFilter
from functools import lru_cache
S=math.sin; C=math.cos;PI=math.pi
ink='#1c3241';edge='#f4dcad';metal='#99b3b4';light='#e1e6d6';gold='#e8ae58';dark='#365264';sea='#82beb9';rubber='#31414d'
def ease(v):
    v=max(0,min(v,1));return v*v*(3-2*v)
def oval(d,box,c,out=ink,w=3):d.ellipse(box,fill=c,outline=out,width=w)
def tube(d,ps,c,w,ol=ink):
    for col,sw in [(ol,w+5),(c,w)]:
        d.line(ps,fill=col,width=sw,joint='curve')
        for x,y in (ps[0],ps[-1]):d.ellipse((x-sw/2,y-sw/2,x+sw/2,y+sw/2),fill=col)
def poly(d,pts,c,out=ink,w=3):
    d.polygon(pts,fill=c);d.line(pts+[pts[0]],fill=out,width=w,joint='curve')
def rr(d,b,r,c,w=3):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=w)
def camera(im,x,y,z=1):
    d=ImageDraw.Draw(im)
    def pt(a,b):return x+a*z,y+b*z
    poly(d,[pt(-49,-26),pt(-33,-37),pt(48,-37),pt(57,-26)],metal)
    rr(d,[*pt(-49,-26),*pt(57,35)],int(8*z),dark)
    rr(d,[*pt(-40,-17),*pt(-7,10)],int(3*z),light)
    for i in range(3):d.line([pt(-36,-10+i*5),pt(-17+i*3,-10+i*5)],fill=dark,width=2)
    rr(d,[*pt(4,-25),*pt(53,23)],int(9*z),rubber)
    for r,c in [(19,'#728b92'),(14,'#1e3d4f'),(9,'#367188'),(5,'#142733')]:
        oval(d,(*pt(28-r,-2-r),*pt(28+r,-2+r)),c,ink,1)
    oval(d,(*pt(21,-12),*pt(26,-7)),light,light,1)
    for xx in [-28,-23,-18,-13,-8]:d.line([pt(xx,18),pt(xx,25)],fill=metal,width=2)
    oval(d,(*pt(-42,17),*pt(-36,22)),'#d9765a',ink,1)
def patch(d,pts):poly(d,pts,'#536f76',edge,4)
def bicycle(im,f,n,u,typ):
    d=ImageDraw.Draw(im);t=f/30;ang=(u-.48)*.50 if typ!='hands' else .04*S(t)
    cx,cy=190,223
    # Turning wheel, fork crown and steering stem move together in one projected plane.
    shift=int(28*S(ang*2.2));ww=35+14*abs(S(ang));x=cx+shift
    for w,h,col in [(ww+9,75,ink),(ww+5,71,'#4c5c62'),(ww-1,64,metal),(ww-5,57,'#293f4c')]:
        oval(d,(x-w,cy-h,x+w,cy+h),col,edge if h==75 else ink,2)
    for i in range(12):
        a=i*PI/6+t*2.8;tube(d,[(x,cy),(x+(ww-6)*C(a),cy+57*S(a))],metal,1,metal)
    for side in (-1,1):
        tube(d,[(x+side*7,cy),(179+side*32,139),(185+side*21,114)],gold,8)
    tube(d,[(113,285),(167,166),(184,124)],sea,17)
    tube(d,[(181,125),(185,103),(201,97)],metal,12)
    def rot(a,b):return (190+a*C(ang)-b*S(ang),99+a*S(ang)+b*C(ang))
    line=[rot(-132,13),rot(-88,12),rot(-47,-1),rot(45,-1),rot(86,-14),rot(130,-17)]
    tube(d,line,metal,8)
    for side in (-1,1):
        a,b=rot(side*101,8 if side<0 else -14);a2,b2=rot(side*132,9 if side<0 else -17)
        tube(d,[(a,b),(a2,b2)],rubber,14)
        gx,gy=rot(side*114,11 if side<0 else -14)
        extra=16*(1-ease(u*4)) if typ=='hands' else 0
        tube(d,[(gx+side*(31+extra),gy+31+extra),(gx+side*6,gy+7)],'#bc7660',14)
        oval(d,(gx-13,gy-9,gx+13,gy+12),dark,edge,2)
    cx1,cy1=rot(6,-5);drop=22*(1-ease(u*3.7))
    tube(d,[(cx1,cy1),(cx1-1,cy1-22)],gold,8)
    camera(im,cx1-3,cy1-31-drop,.48)
def housing(im,bg,f,n,u):
    d=ImageDraw.Draw(im);dx=14*math.sin(u*2.8);x=int(82+dx);y=int(57-12*u)
    tube(d,[(298,260),(252,196),(239,163)],'#578f93',40)
    poly(d,[(x-8,y+9),(x+7,y-9),(x+156,y-9),(x+173,y+7),(x+169,y+114),(x+152,y+128),(x+3,y+123),(x-11,y+103)],'#9dc4c4',edge,4)
    rr(d,(x,y+4,x+161,y+119),9,dark)
    # The full real frame remains visible behind this close-up cutaway.
    sample=bg.crop((350+int(43*u),190,941+int(43*u),521)).resize((119,75),Image.Resampling.BILINEAR)
    im.paste(sample,(x+12,y+19));d=ImageDraw.Draw(im)
    rr(d,(x+44,y-15,x+113,y+3),4,rubber);d.line((x+51,y-9,x+103,y-9),fill=light,width=3)
    for yy in [25,49,73]:oval(d,(x+139,y+yy,x+151,y+yy+12),metal,ink,2)
    tube(d,[(x+63,y+121),(x+69,y+147),(x+102,y+158),(x+128,y+138)],'#71ada9',10)
    for j in range(4):
        a=x+148+j*6;b=y+88+j*7;tube(d,[(a+22,b+22),(a+4,b+7),(a-5,b+2)],rubber,9)
    for j in range(5):
        phase=(f/105+j*.17)%1;bx=x+161+17*math.sin(phase*4+j);by=y+18-64*phase
        oval(d,(bx-3,by-3,bx+3,by+3),None,'#e1eece',2)
def board(im,t,u):
    d=ImageDraw.Draw(im);points=[(22+q*260,205-83*S(q*2.6)-45*q) for q in [i/100 for i in range(101)]]
    k=max(1,min(100,round(u*100)));x,y=points[k]
    for j in range(5):
        seq=[(a-j*1.6,b+j*3.4+3*S(a*.09+j)) for a,b in points[max(0,k-35-j*3):k+1]]
        if len(seq)>1:d.line(seq,fill=[light,'#a1d1c9',light,sea,light][j],width=5-j//2)
    b=Image.new('RGBA',(98,72));g=ImageDraw.Draw(b)
    poly(g,[(7,39),(18,27),(70,23),(92,25),(86,38),(27,46),(9,45)],gold,edge,3)
    tube(g,[(30,35),(43,18),(52,24),(65,32)],dark,6);oval(g,(39,7,52,21),'#c47955',edge,2)
    g.line((51,18,78,0),fill=light,width=2);a=b.rotate(12-24*u,resample=Image.Resampling.BICUBIC)
    im.alpha_composite(a,(int(x-46),int(y-35)))
def flyer(im,t,u,coast):
    d=ImageDraw.Draw(im);x=130+int((83 if coast else 27)*u);y=160-int((18 if coast else 74)*ease(u))
    for side in (-1,1):
        tube(d,[(x+side*8,y),(x+side*51,y-22),(x+side*70,y-27)],metal,7)
        oval(d,(x+side*70-8,y-36,x+side*70+8,y-22),dark,edge,2)
        w=9+25*abs(S(t*27+side));oval(d,(x+side*70-w,y-38,x+side*70+w,y-33),light,ink,2)
    poly(d,[(x-26,y-11),(x-1,y-20),(x+30,y-13),(x+37,y-3),(x+12,y+12),(x-20,y+8)],light,ink,3)
    tube(d,[(x-14,y+9),(x-19,y+25),(x-27,y+29)],metal,5)
    tube(d,[(x+17,y+4),(x+21,y+17)],ink,5)
    camera(im,x+24,y+21,.29)
    # Three terrain contours progressively enter the field below the gimbal.
    for j in range(3):
        seq=[(44+i*4,218+j*9+10*S((i*4+u*68)*.028+j*.4)) for i in range(62)]
        d.line(seq,fill=[sea,light,gold][j],width=3)
def share(im,bg,u,t):
    d=ImageDraw.Draw(im)
    for j in range(3):
        x=26+j*44+int(35*u);y=94+j*3
        poly(d,[(x,y),(x+82,y-5),(x+82,y+62),(x,y+69)],rubber,edge,3)
        c=bg.crop((380+j*70,230,740+j*70,428)).resize((70,40));im.paste(c,(x+6,y+10))
        for k in range(4):d.rectangle((x+8+k*17,y+3,x+15+k*17,y+7),fill=light)
    x=212;y=62;rr(d,(x,y,x+67,y+134),11,light);rr(d,(x+6,y+10,x+61,y+117),4,ink)
    if u>.43:
        w=max(2,int(48*ease((u-.43)/.34)));c=bg.crop((400,245,800,480)).resize((w,38));im.paste(c,(x+10,y+43))
    oval(d,(x+30,y+121,x+37,y+128),metal,ink,1)
def draw(bg,shot,f):
    n=shot['n'];u=ease(f/max(1,n-1));typ=shot['effect'];t=f/30
    layer=Image.new('RGBA',(385,318))
    if typ in ('hands','turn','mount'):bicycle(layer,f,n,u,typ)
    elif typ=='water':housing(layer,bg,f,n,u)
    elif typ=='kite':board(layer,t,u)
    elif typ in ('lift','coast'):flyer(layer,t,u,typ=='coast')
    else:share(layer,bg,u,t)
    pos=(888,72) if 'right' in shot['corner'] else (24,65)
    # A thin light keyline separates only the drawn silhouettes, never a panel.
    mask=layer.getchannel('A')
    shadow=mask.filter(ImageFilter.MaxFilter(5))
    rim=Image.new('RGB',layer.size,'#ecd6ac');bg.paste(rim,pos,shadow)
    bg.paste(layer,pos,mask)

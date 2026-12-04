"""Original GoPro OVA sets; the miniature cast is rasterized from the approved HPG Person rig."""
from functools import lru_cache
import math
from pathlib import Path
import re
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
FONTS = HERE.parents[2] / "workflows/reference-video/cinematic/public/vingroup-clarity"
INK, PAPER, GOLD, MINT, CORAL = "#192d40", "#fff4d7", "#ffce62", "#87deca", "#f07a62"
W, H = 1280, 720


def ease(p):
    p = min(1, max(0, p))
    return p*p*(3-2*p)


def phase(p,a,b):
    return ease((p-a)/(b-a))


def at(a,b,p):
    return a+(b-a)*p


@lru_cache(160)
def face(sz,display=False):
    return ImageFont.truetype(str(FONTS / ("Baloo2-ExtraBold.ttf" if display else "BeVietnamPro-Bold.ttf")),sz)


def txt(d,xy,text,sz,col=INK,anchor="mm",display=False):
    d.text(xy,text,font=face(int(sz),display),fill=col,anchor=anchor,stroke_width=0)


def ell(d,x,y,rx,ry,fill,outline=None,w=2):
    d.ellipse((round(x-rx),round(y-ry),round(x+rx),round(y+ry)),fill,outline,w)


def rr(d,x,y,w,h,rad,col,outline=None,sw=2):
    d.rounded_rectangle((round(x),round(y),round(x+w),round(y+h)),round(rad),col,outline,round(sw))


def line(d,points,col=INK,w=4):
    d.line([(round(x),round(y)) for x,y in points],fill=col,width=max(1,round(w)),joint="curve")


def poly(d,pts,col,outline=None,w=2):
    d.polygon(pts,fill=col)
    if outline: line(d,list(pts)+[pts[0]],outline,w)


def spr(im,asset,x,y):
    im.paste(asset,(int(x),int(y)),asset)


@lru_cache(420)
def cast(role,gesture,h,flip):
    a=Image.open(HERE/"art-assets"/f"{role}-{gesture}.png").convert("RGBA")
    if flip: a=ImageOps.mirror(a)
    return a.resize((round(h*200/323),h), Image.Resampling.LANCZOS)


def person(im,role,x,y,h,gesture,flip=False):
    a=cast(role,round(ease(gesture)*12),h,flip)
    spr(im,a,x-a.width*(.575 if flip else .425), y-h*303/323)


def glass(d,x,y,r):
    for s,c in [(1,"#172c3d"),(.87,"#586e78"),(.78,"#192e40"),(.68,"#255370"),(.54,"#42a4ad"),(.43,"#19324e"),(.32,"#091f32")]:
        ell(d,x,y,r*s,r*s,c)
    ell(d,x-r*.22,y-r*.33,r*.18,r*.095,"#c6fbf4")
    ell(d,x+r*.20,y+r*.28,r*.07,r*.065,"#c1efdd")


@lru_cache(35)
def camera(w):
    a=Image.new("RGBA",(400,292))
    d=ImageDraw.Draw(a)
    # Three-quarter upper shell, soft rubber bezel and a glass stack.
    poly(d,[(20,64),(52,35),(354,35),(381,57),(350,86)],"#7c9096",INK,7)
    rr(d,20,60,333,198,24,"#52646e",INK,7)
    poly(d,[(351,72),(379,49),(380,224),(350,255)],"#344956",INK,6)
    for yy in range(97,221,12):
        line(d,[(358,yy),(371,yy-8)],"#80959c",3)
    rr(d,37,82,298,159,17,"#647780","#38505d",3)
    rr(d,52,105,104,84,7,"#243c4c",INK,4)
    rr(d,60,113,88,66,3,"#a8c6bb")
    for xx in (71,83,95,107): rr(d,xx,151,8,16,1,"#4f706b")
    rr(d,123,120,14,8,1,"#51756f")
    for row in range(2):
        for col in range(7): ell(d,58+col*10,208+row*7,2.4,2.2,"#293f4a")
    rr(d,186,73,142,139,20,"#253d4b",INK,5)
    glass(d,257,142,61)
    rr(d,66,39,46,7,3,"#263f51")
    ell(d,88,41,12,3,"#ef7665")
    for xx in (143,180): rr(d,xx,252,21,32,6,"#596b73",INK,4)
    line(d,[(132,275),(216,275)],INK,7)
    return a.resize((w,round(w*292/400)),Image.Resampling.LANCZOS)


def cam(im,x,y,w):
    a=camera(w);spr(im,a,x-a.width/2,y-a.height/2)


def mountain(d,x,y,s=1,light="#adc4ba",dark="#729c98"):
    pts=[(x-165*s,y),(x-40*s,y-129*s),(x-16*s,y-103*s),(x+42*s,y-167*s),(x+198*s,y)]
    poly(d,pts,light)
    poly(d,[(x+42*s,y-167*s),(x+38*s,y-84*s),(x+78*s,y-57*s),(x+104*s,y),(x+198*s,y)],dark)


def sea_lines(d,x,y,w,h,c,delta=0):
    for row in range(4):
        for n in range(7):
            xx=x+((n*73+row*41+delta)%(w+42))-21
            yy=y+row*h/4
            line(d,[(xx,yy),(xx+12,yy+2),(xx+25,yy-1)],c,2)


def peg(d,x,y,w,h):
    for xx in range(x,x+w,36):
        for yy in range(y,y+h,36):
            ell(d,xx,yy,1.5,1.5,"#87a79f")


def panel_window(d,x,y,w,h,night=False):
    rr(d,x,y,w,h,15,"#759494" if not night else "#233c52",INK,5)
    rr(d,x+10,y+10,w-20,h-20,8,"#bee4df" if not night else "#345d76")
    for j in range(7):
        sx=x+14+j*((w-25)/7); sy=y+h*(.54+((j*7)%4)/12)
        d.rectangle((sx,sy,sx+(w-25)/7-2,y+h-11),fill="#7ba8a5" if not night else "#244257")
    line(d,[(x+w*.52,y+7),(x+w*.52,y+h-7)],INK,5)


def banknote(d,x,y,s=1):
    rr(d,x-60*s,y-28*s,120*s,56*s,7*s,"#88c9a6",INK,max(2,4*s))
    rr(d,x-53*s,y-21*s,106*s,42*s,4*s,None,"#547f70",max(1,2*s))
    ell(d,x,y,15*s,19*s,"#d4e4b6","#487064",max(1,2*int(s)))
    for z in (-1,1): ell(d,x+42*s*z,y,4*s,4*s,"#52786b")


def parcel(d,x,y,s=1,col="#e4b17a"):
    # Centered at baseline, with a folded tape strip over both planes.
    pts=lambda ar:[(x+xx*s,y+yy*s) for xx,yy in ar]
    poly(d,pts([(-54,-70),(-29,-85),(58,-85),(35,-70)]),"#f9d8a1",INK,3*s)
    poly(d,pts([(-54,-70),(35,-70),(35,0),(-54,0)]),col,INK,3*s)
    poly(d,pts([(35,-70),(58,-85),(58,-16),(35,0)]),"#c48d60",INK,3*s)
    poly(d,pts([(-20,-70),(4,-85),(19,-85),(-4,-70),(-4,-43),(-20,-43)]),"#faf1cc")
    line(d,pts([(-42,-15),(-27,-15)]),INK,2*s)


def phone(d,x,y,w,h,p=0,variant="clip"):
    rr(d,x,y,w,h,w*.15,"#273f53",INK,5)
    rr(d,x+8,y+10,w-16,h-21,w*.105,"#caebe0",None)
    if variant=="clip":
        ix=x+12; iy=y+h*.22; iw=w-24; ih=h*.40
        d.rectangle((ix,iy,ix+iw,iy+ih),fill="#99d3d2")
        poly(d,[(ix,iy+ih*.70),(ix+iw*.39,iy+ih*.26),(ix+iw*.53,iy+ih*.53),(ix+iw*.78,iy+ih*.30),(ix+iw,iy+ih*.63),(ix+iw,iy+ih),(ix,iy+ih)],"#417c7c")
        ell(d,ix+iw*.80,iy+ih*.24,iw*.05,iw*.05,GOLD)
        line(d,[(ix+3,y+h*.69),(x+w-14,y+h*.69)],"#679998",3)
        ell(d,ix+4+(iw-8)*p,y+h*.69,4,4,INK)
        for j in range(4): rr(d,ix+j*iw/4,y+h*.77,iw/4-3,h*.072,2,["#62aaa0","#f0ba72","#5c7e91","#7eac8b"][j])
    rr(d,x+w*.34,y+8,w*.33,7,3,INK)
    rr(d,x+w*.35,y+h-20,w*.30,3,2,"#5d7a7c")


def sun(d,x,y,r,c):
    ell(d,x,y,r,r,c)
    for i in range(12):
        z=i*math.pi/6
        line(d,[(x+math.cos(z)*(r+8),y+math.sin(z)*(r+8)),(x+math.cos(z)*(r+15),y+math.sin(z)*(r+15))],c,2)


@lru_cache(24)
def background(kind,variant):
    a=Image.new("RGB",(W,H),PAPER);d=ImageDraw.Draw(a)
    if kind in ("pov","end","drone") and variant in ("ride","flight","outro"):
        d.rectangle((0,0,W,412),fill="#c3e6e0")
        sun(d,1018,151,45,"#f5c775")
        mountain(d,220,380,1.25,"#a4c9be","#86b6af");mountain(d,675,390,1.1);mountain(d,1040,392,1.3)
        poly(d,[(0,348),(237,323),(411,368),(641,345),(895,394),(1070,332),(1280,365),(1280,572),(0,570)],"#68aca0")
        poly(d,[(0,446),(282,385),(571,402),(853,455),(1044,409),(1280,423),(1280,720),(0,720)],"#458f86")
        poly(d,[(0,600),(193,567),(422,524),(667,510),(817,460),(889,456),(854,483),(782,541),(534,610),(481,720),(0,720)],"#e8d5a8")
        for j in range(17):
            x=(j*157+21)%1280; y=475+(j*67)%231
            for k in (-1,0,1):line(d,[(x,y),(x+6*k,y-9+(j%3))],"#327d76",2)
    elif variant=="water":
        d.rectangle((0,0,W,85), fill="#c7e9dc");d.rectangle((0,85,W,H),fill="#5ab8bb")
        for y,c in [(195,"#4aa6af"),(318,"#318c9a"),(470,"#277687"),(610,"#22596f")]:
            p=[(i,y+11*math.sin(i/120+y/67)) for i in range(-10,W+30,23)]
            poly(d,p+[(W,H),(0,H)],c)
        for x in (65,385,610,991,1221):
            poly(d,[(x,85),(x+31,85),(x+188,473),(x+155,425)],"#6dc4c2")
        for j in range(18):
            x=j*79; y=670+(j*13)%49
            line(d,[(x,y),(x+7,y-27),(x-2,y-43),(x+4,y-57)],"#174f64",6)
    elif kind in ("retail","cash","drone") and variant not in ("flight",):
        base={"retail":"#efdfbd","cash":"#e5e0ca","drone":"#c4ddd3"}[kind]
        d.rectangle((0,0,W,465),fill=base)
        if kind=="retail":
            d.rectangle((0,0,W,26),fill="#427e78")
            for j in range(13):
                x=j*108-8;poly(d,[(x,26),(x+108,26),(x+98,86),(x-10,86)],"#d8996c" if j%2==0 else "#f7e8c8")
                d.pieslice((x-10,63,x+98,106),0,180,fill="#be7c57" if j%2==0 else "#e9d4ad")
            panel_window(d,-33,154,332,235);peg(d,420,142,788,222)
            for yy in (250,366):
                rr(d,648,yy,522,10,3,"#a48c68")
                for j in range(6): rr(d,683+j*74,yy-39,35+(j%2)*12,38,3,"#b9ba98" if j%2 else "#d9bf91")
        else:
            peg(d,354,77,500,200);panel_window(d,885,56,316,207)
        poly(d,[(0,435),(W,435),(W,720),(0,720)],"#ba8c66" if kind=="retail" else "#9ab8a5")
        for j in range(8):
            line(d,[(j*201-303,720),(j*162-31,435)],"#ad8261" if kind=="retail" else "#89a99b",2)
        d.rectangle((0,430,W,444),fill="#6d7468")
    elif kind=="market":
        d.rectangle((0,0,W,H),fill="#1e3e50")
        for xx in range(0,W,47):line(d,[(xx,88),(xx,596)],"#294b59",1)
        for yy in range(114,609,49):line(d,[(0,yy),(W,yy)],"#294b59",1)
        for j in range(24):
            x=j*60-20;y=589-((j*57)%106)
            rr(d,x,y,49,720-y,1,"#17384b")
            for k in range(3):line(d,[(x+8,y+12+k*16),(x+20,y+12+k*16)],"#44616a",2)
        d.rectangle((0,675,W,H),fill="#163044")
    elif kind in ("deal","service","phone"):
        bg={"deal":"#e1ded1","service":"#c4dfe0","phone":"#f0d7b3"}[kind]
        d.rectangle((0,0,W,465),fill=bg)
        panel_window(d,-60,44,390,314,kind=="deal")
        for xx in range(363,W,111):line(d,[(xx,0),(xx,419)],"#c9c6b4" if kind=="deal" else "#b4bcad",2)
        d.rectangle((0,432,W,H),fill={"deal":"#a36d56","service":"#6aa8a6","phone":"#ca996d"}[kind])
        d.rectangle((0,425,W,444),fill=INK)
        for j in range(7):
            x=j*226-20;line(d,[(x+91,448),(x-32,720)],"#91654f" if kind=="deal" else "#8b9d8b",2)
    else:
        d.rectangle((0,0,W,H),fill="#e1e5ce")
    return a


def desk(d,x,y,w,depth=68,col="#dda46e"):
    poly(d,[(x+33,y-depth),(x+w-20,y-depth),(x+w,y),(x,y)],"#f3d3a5",INK,4)
    rr(d,x,y,w,27,5,col,INK,4)
    for xx in (x+28,x+w-48):rr(d,xx,y+25,19,71,3,"#587373",INK,3)


def title(d,text,dark=False,y=61,x=271):
    if not text:return
    sz=47
    while face(sz,True).getlength(text)>915 and sz>28:sz-=1
    txt(d,(x,y),text,sz,PAPER if dark else INK,"lm",True)


def arrow(d,pts,progress=1,c=GOLD,w=5):
    if progress<=0:return
    n=len(pts);v=(n-1)*min(progress,.9999);i=int(v)
    tip=(at(pts[i][0],pts[i+1][0],v-i),at(pts[i][1],pts[i+1][1],v-i))
    line(d,pts[:i+1]+[tip],c,w)
    dx=tip[0]-pts[i][0]; dy=tip[1]-pts[i][1]; dist=math.hypot(dx,dy)
    if dist<1:return
    dx,dy=dx/dist,dy/dist
    poly(d,[tip,(tip[0]-15*dx+7*dy,tip[1]-15*dy-7*dx),(tip[0]-15*dx-7*dy,tip[1]-15*dy+7*dx)],c)


def shadow(d,x,y,w,c="#3e786f"):
    ell(d,x,y,w,max(3,w*.09),c)


def filmstrip(d,x,y,w,h,t):
    rr(d,x,y,w,h,8,"#284156",INK,3)
    for j in range(3):
        l=x+8+j*(w-16)/3; ww=(w-16)/3-4
        d.rectangle((l,y+11,l+ww,y+h-11),fill="#b8e4d6")
        poly(d,[(l,y+h*.65),(l+ww*.36,y+h*.25),(l+ww*.70,y+h*.55),(l+ww,y+h*.42),(l+ww,y+h-11),(l,y+h-11)],"#449a92")
        ell(d,l+ww*.76,y+h*.27,3,3,GOLD)
    for j in range(max(2,int(w/18))):
        rr(d,x+5+18*j,y+3,6,4,1,PAPER);rr(d,x+5+18*j,y+h-7,6,4,1,PAPER)


def route_scene(im,d,p,t,v):
    if v=="ride":
        x=740; yy=455+5*math.sin(t*1.1)
        shadow(d,x,632,193)
        # The handlebar stays under both grips while the bracket drops and locks.
        line(d,[(441,593),(573,542),(660,568),(820,568),(914,538),(1043,579)],INK,25)
        line(d,[(441,589),(573,539),(660,564),(820,564),(914,535),(1043,575)],"#91abad",13)
        for xx in (436,1007):rr(d,xx,564,76,43,12,"#405666",INK,4)
        line(d,[(727,569),(750,642)],INK,21)
        rr(d,x-53,yy+48,107,62,12,"#789298",INK,5)
        rr(d,x-13,yy+12,26,48,5,"#617780",INK,4)
        cam(im,x,yy-67-85*(1-phase(p,.02,.43)),256)
        if p>.45:
            wz=phase(p,.43,.62);arrow(d,[(867,382),(932,349),(974,306),(1049,290)],wz,GOLD)
        for j in range(2):
            l=(t*49+j*135)%250
            line(d,[(363+l,680-l*.39),(388+l,670-l*.39)],"#e9c58c",4)
    elif v=="water":
        bx=at(493,865,phase(p,0,1)); yy=397+9*math.sin(t*.58)
        poly(d,[(bx+47,yy-17),(bx+225,yy-95),(bx+225,yy+55)],"#78c3bd")
        cam(im,bx,yy,215)
        for i in range(14):
            yy1=608-((t*26+i*53)%450);xx=386+(i*103)%726+math.sin(yy1/45+i)*9
            ell(d,xx,yy1,3+(i%4),3+(i%4),None,"#a7dcce",2)
        sea_lines(d,210,100,985,84,"#b3e3d9",int(t*12))
    else:
        person(im,"buyer",404,642,286,.2+.69*phase(p,.03,.48))
        desk(d,539,563,536)
        phone(d,857,220,155,297,phase(p,.14,.90))
        camera_x=640;cam(im,camera_x,466,164)
        u=phase(p,.23,.76)
        filmstrip(d,at(622,817,u),at(351,314,u)-56*math.sin(math.pi*u),134,65,t)


def retail(im,d,p,t,num):
    person(im,"keeper",1050,557,313,.22+.64*phase(p,.45,.86),True)
    if num==7:
        person(im,"buyer",486,644,329,.25+.65*phase(p,.05,.57))
        desk(d,590,566,526)
        x=at(740,671,phase(p,.08,.58))
        cam(im,x,438,182)
        rr(d,818,381,139,131,25,"#bc805d",INK,5)
        d.arc((840,338,925,430),180,360,fill=INK,width=9)
        rr(d,838,455,97,43,12,"#dda87a",INK,4);line(d,[(850,463),(922,463)],INK,3)
    elif num==9:
        desk(d,388,565,761)
        cam(im,566,421,234);parcel(d,950,502,.79)
        u=phase(p,.12,.64);y=at(500,399,u)
        line(d,[(767,295),(775,y)],INK,3)
        poly(d,[(725,y),(771,y-20),(817,y),(817,y+54),(725,y+54)],CORAL,INK,4)
        ell(d,772,y-4,4,4,PAPER)
        line(d,[(766,y+9),(766,y+39)],PAPER,4);line(d,[(756,y+30),(766,y+40),(777,y+30)],PAPER,4)
        if p>.58:banknote(d,at(704,906,phase(p,.58,.95)),462-22*math.sin(phase(p,.58,.95)*math.pi),.55)
    else:
        desk(d,357,571,814)
        for j in range(3):
            u=phase(p,.10+j*.14,.39+j*.14)
            parcel(d,at(414+j*20,680+j*104,u),526-31*math.sin(u*math.pi),.89)
        person(im,"buyer",404,641,261,.1+.55*phase(p,.05,.45))
        if p>.63:
            rr(d,964,454,113,65,4,PAPER,INK,3)
            for j in range(2):line(d,[(978,474+j*11),(1048-j*15,474+j*11)],"#91a19b",3)


def drone(d,x,y,s,t,rot=True):
    for dx,dy in [(-84,-33),(83,-32),(-108,18),(107,18)]:
        line(d,[(x+dx*.30*s,y+1*s),(x+dx*s,y+dy*s)],INK,12*s)
        line(d,[(x+dx*.30*s,y),(x+dx*s,y+(dy-2)*s)],"#9eaeb4",6*s)
        xx=x+dx*s;yy=y+dy*s
        rr(d,xx-6*s,yy-12*s,12*s,16*s,3*s,"#8096a1",INK,max(1,3*s))
        radius=(29+11*math.sin(t*31+dx) if rot else 35)*s
        ell(d,xx,yy-12*s,radius,3.5*s,"#283f4d")
    rr(d,x-48*s,y-22*s,96*s,35*s,15*s,"#d6e3da",INK,4*s)
    line(d,[(x-29*s,y+10*s),(x-33*s,y+31*s),(x-45*s,y+31*s)],INK,4*s)
    line(d,[(x+27*s,y+9*s),(x+39*s,y+30*s),(x+53*s,y+30*s)],INK,4*s)
    rr(d,x-8*s,y+8*s,28*s,23*s,4*s,"#57646d",INK,2*s)
    glass(d,x+9*s,y+19*s,7*s)


def drones(im,d,p,t,num):
    if num==11:
        sx=at(555,891,phase(p,.08,.93));sy=at(476,223,phase(p,.02,.72))+4*math.sin(t*1.4)
        shadow(d,sx,555,at(92,36,phase(p,.03,.73)))
        drone(d,sx,sy,1.46,t)
        person(im,"buyer",481,599,225,.18+.45*phase(p,.11,.56))
        line(d,[(518,488),(535,484)],INK,7)
    else:
        person(im,"operator",409,609,299,.16+.77*phase(p,.10,.58))
        desk(d,497,563,675)
        drone(d,758,365,1.45,t,p<.38 and num==12)
        if num==12:
            x=at(817,941,phase(p,.32,.79));yy=429
            rr(d,x,yy,106,50,8,"#536b78",INK,4);rr(d,x+72,yy+5,21,40,4,"#6e8790")
            for j in range(3):rr(d,x-6,yy+10+10*j,9,5,1,GOLD)
            line(d,[(783,451),(804,451)],GOLD,5)
        else:
            parcel(d,at(1038,947,phase(p,.10,.54)),516,.95)
            banknote(d,at(727,896,phase(p,.46,.88)),453-28*math.sin(math.pi*phase(p,.46,.88)),.63)


def vault(d,x,y,s=1,opened=0):
    rr(d,x,y,196*s,158*s,11*s,"#6b8991",INK,5*s)
    rr(d,x+12*s,y+13*s,172*s,131*s,8*s,"#1d3543",INK,3*s)
    w=(161-122*opened)*s
    rr(d,x+15*s,y+17*s,w,124*s,7*s,"#a2b7b4",INK,3*s)
    cx=x+15*s+w*.52; cy=y+78*s
    ell(d,cx,cy,max(5,22*s*(1-.7*opened)),22*s,"#637f83",INK,max(1,round(3*s)))
    for j in range(3):
        z=j*math.tau/3+opened*.95
        line(d,[(cx,cy),(cx+21*s*(1-.7*opened)*math.cos(z),cy+21*s*math.sin(z))],INK,4*s)
    for j in (31,110):rr(d,x+6*s,y+j*s,12*s,17*s,3*s,"#c7d1bd",INK,2*s)


def market(im,d,p,t,num):
    if num==10:
        # Two arrows describe direction only, rather than inventing numerical bar heights.
        for j,(label,col,pts) in enumerate([
            ("Cả năm",MINT,[(450,425),(509,399),(558,409),(632,341)]),
            ("Quý cuối năm",CORAL,[(805,339),(864,359),(909,352),(1000,429)])]):
            n=phase(p,.07+j*.29,.46+j*.29)
            for k in range(3):
                yy=222+k*5; xx=413+j*358+k*3
                rr(d,xx,yy,260,250,9,["#527777","#819890","#e7dfc7"][k],INK,3)
            line(d,[(430+j*358,291),(660+j*358,291)],"#8a9e94",2)
            txt(d,(545+j*358,264),label,27,INK)
            arrow(d,pts,n,"#3b8378" if j==0 else "#b45544",7)
    else:
        safe=(num==2)
        if safe:
            cam(im,514,373,266)
            vault(d,829,365,.98,phase(p,.43,.84))
            txt(d,(916,562),"Két tiền",30,MINT)
        else:
            person(im,"buyer",421,635,275,.14+.72*phase(p,.15,.76))
            for j in range(3): 
                y=304+44*j;x=565+34*j*phase(p,.10,.85)
                rr(d,x,y,192,73,6,"#d3dcca",INK,4)
                for k in range(3):line(d,[(x+21,y+19+k*9),(x+108+(k%2)*18,y+19+k*9)],"#69857f",3)
                ell(d,x+157,y+36,17,17,"#97bc9f",INK,2)
            arrow(d,[(772,360),(838,326),(887,332),(959,274),(1029,280),(1093,232)],phase(p,.15,.86),GOLD,6)
        if safe:txt(d,(561,195),"≈ 10 tỷ USD",62,GOLD,display=True)
        else:txt(d,(703,201),"Vốn hóa",56,GOLD,display=True)


def cloud(d,x,y,s=1):
    for xx,yy,rrr in [(-33,0,28),(0,-18,38),(35,-2,27)]:
        ell(d,x+xx*s,y+yy*s,rrr*s,rrr*s,INK)
    rr(d,x-56*s,y,113*s,29*s,12*s,INK)
    for xx,yy,rrr in [(-33,0,24),(0,-18,34),(35,-2,23)]:
        ell(d,x+xx*s,y+yy*s,rrr*s,rrr*s,"#e1f4db")
    rr(d,x-51*s,y-1*s,103*s,25*s,9*s,"#e1f4db")


def devices(im,d,p,t,service=False):
    desk(d,399,575,757)
    if service:
        cam(im,481,472,144);phone(d,646,293,113,226,phase(p,.1,.87))
        cloud(d,931,268,1.50)
        u=phase(p,.10,.78)
        xx=at(514,909,u);yy=at(440,253,u)-69*math.sin(math.pi*u)
        filmstrip(d,xx-49,yy-23,107,52,t)
        for j in range(3):
            xx=894+j*39
            if p>.6+j*.09:rr(d,xx,399,27,42,3,"#94c2aa",INK,2)
    else:
        person(im,"keeper",411,643,257,.17+.69*phase(p,.13,.68))
        cam(im,623,462,153);phone(d,792,184,177,337,phase(p,.05,.96))
        u=phase(p,.16,.79)
        if u>.12:
            arrow(d,[(1016,410),(1060,378),(1078,326),(1110,302)],u,"#508a81",5)
        dotx=at(808,935,phase(p,.35,.8))
        ell(d,dotx,441,5,5,GOLD)


def cash(im,d,p,t):
    desk(d,350,575,809)
    vault(d,431,327,1.18,phase(p,.04,.38))
    for j in range(3):
        u=phase(p,.17+j*.16,.48+j*.16)
        x=at(633,935,u);y=at(448,484-8*j,u)-35*math.sin(math.pi*u)
        banknote(d,x,y,.74)
    d.polygon([(857,501),(901,476),(1023,476),(1040,500)],fill="#a7bca4",outline=INK)
    rr(d,857,494,181,29,4,"#668e82",INK,3)


def agreement(im,d,p,t,num):
    person(im,"buyer",426,581,293,.10+.59*phase(p,.14,.65))
    person(im,"keeper",1035,581,292,.16+.48*phase(p,.45,.91),True)
    desk(d,449,568,638)
    # A signature appears on the agreement, but does not close the separate ballot box.
    x=650;y=304
    poly(d,[(x-45,y),(x+119,y),(x+151,y+30),(x+151,y+210),(x-45,y+210)],PAPER,INK,4)
    poly(d,[(x+119,y),(x+119,y+34),(x+151,y+30)],"#d1c8a8",INK,3)
    for j in range(4):line(d,[(x-17,y+49+j*18),(x+87-(j%2)*19,y+49+j*18)],"#96a19a",3)
    curve=[(x-16,y+169),(x+1,y+153),(x+5,y+166),(x+31,y+139),(x+21,y+168),(x+51,y+154),(x+48,y+166),(x+91,y+158)]
    u=phase(p,.16,.72);n=u*(len(curve)-1);i=min(len(curve)-2,int(n));xx=at(curve[i][0],curve[i+1][0],n-i);yy=at(curve[i][1],curve[i+1][1],n-i)
    line(d,curve[:i+1]+[(xx,yy)],"#38756e",4)
    if u<.985:line(d,[(xx,yy),(xx+45,yy-76)],INK,9);line(d,[(xx+8,yy-14),(xx+41,yy-68)],GOLD,4)
    rr(d,881,438,106,69,5,"#759b97",INK,4)
    poly(d,[(881,438),(901,425),(998,425),(987,438)],"#c4d7bd",INK,3)
    line(d,[(914,432),(959,432)],INK,3)


def outro(im,d,p,t):
    if p<.31:
        route_scene(im,d,p/.31,t,"ride")
    elif p<.75:
        im.paste(background("retail","set"),(0,0))
        actor=.19+.68*phase(p,.33,.45)
        person(im,"buyer",426,635,291,actor)
        desk(d,532,574,616)
        cam(im,628,463,151)
        if p>.44:
            y=at(476,359,phase(p,.44,.53));phone(d,770,y,83,155,0.6)
        if p>.56:
            parcel(d,at(1148,987,phase(p,.56,.69)),523,.90)
    else:
        im.paste(background("deal","set"),(0,0))
        desk(d,382,571,776)
        person(im,"keeper",1042,552,266,.52,True)
        cam(im,605,429,185)
        u=phase(p,.78,.94)
        x=at(986,814,u); yy=482
        poly(d,[(x-75,yy),(x-47,yy-81),(x+74,yy-81),(x+49,yy)],PAPER,INK,4)
        for j in range(3):line(d,[(x-39,yy-61+j*12),(x+40-j*5,yy-61+j*12)],"#82988d",3)


def shore(d,p,t):
    d.rectangle((0,0,W,H), fill="#a6ddd2")
    # Shoreline in plan view: the tracked point looks down over sand and water.
    for off,col in [(0,"#439f9a"),(32,"#76c2b5"),(51,"#d7e8c9"),(68,"#ead29a"),(151,"#8fb187")]:
        edge=[(xx,284+math.sin(xx/175)*36+xx*.12+off) for xx in range(-20,1320,20)]
        poly(d,edge+[(W,H),(0,H)],col)
    for j in range(27):
        xx=(j*109)%1250;yy=170+(j*37)%87
        line(d,[(xx,yy),(xx+15,yy-2),(xx+38,yy)],"#d2ece0",2)
    x=at(480,937,phase(p,.02,.84)); y=at(442,292,phase(p,.03,.83))
    ell(d,x+23,y+94,46,14,"#588f81");drone(d,x,y,1.18,t)
    if p>.5:
        xx=at(1114,987,phase(p,.51,.99));parcel(d,xx,608,1.0)


def calendar(d,x,y,label,highlight):
    rr(d,x,y,185,185,11,PAPER,INK,4)
    rr(d,x,y,185,52,10,"#588a85",INK,3)
    for j in range(2):rr(d,x+35+j*104,y-11,9,28,3,"#dfc79b",INK,3)
    txt(d,(x+92,y+28),label,21,PAPER)
    for j in range(15):
        cx=x+23+(j%5)*34;cy=y+80+(j//5)*34
        if j==highlight:ell(d,cx,cy,14,14,GOLD,INK,2)
        else:ell(d,cx,cy,3,3,"#789793")


def chip(d,x,y,s):
    rr(d,x-50*s,y-24*s,100*s,48*s,7*s,"#508a77",INK,3*s)
    rr(d,x-13*s,y-14*s,28*s,28*s,3*s,"#2a424b",None)
    for j in range(4):
        xx=x+(-37+j*22)*s
        line(d,[(xx,y+24*s),(xx,y+29*s)],GOLD,3*s)
    for j in range(2):rr(d,x+(19+j*10)*s,y-11*s,6*s,8*s,1,"#cab888")


def stake(d,x,y,w=93):
    rr(d,x,y,w,w*.65,5,"#d9e2ca",INK,3)
    for j in range(3):
        line(d,[(x+w*.12,y+w*(.16+j*.09)),(x+w*(.55-j*.04),y+w*(.16+j*.09))],"#789787",2)
    ell(d,x+w*.73,y+w*.34,w*.12,w*.12,GOLD,INK,2)


def later(im,d,p,t,num):
    if num==14:
        shore(d,p,t)
    elif num==17:
        desk(d,335,581,803)
        cam(im,477,456,164);phone(d,929,254,132,270,phase(p,.08,.93))
        x,y=602,360;w=265
        filmstrip(d,x,y,w,103,t)
        u=phase(p,.08,.57);left=x+round(64*u);right=x+w-round(45*u)
        for xx in (left,right-7):rr(d,xx,y-9,8,121,3,GOLD,INK,2)
        if p>.53:
            v=phase(p,.53,.92)
            filmstrip(d,at(692,955,v),at(386,338,v)-36*math.sin(math.pi*v),80,36,t)
    elif num==19:
        desk(d,357,565,773);person(im,"keeper",445,627,265,.22+.57*phase(p,.15,.8))
        for j in range(6):
            x=548+j*94;u=phase(p,.12+j*.06,.39+j*.06)
            if j==5:cloud(d,x,at(318,420,u),.57)
            else:cam(im,x,at(319,439,u),96)
        if p>.61:
            line(d,[(516,473),(516,490),(941,490),(941,473)],"#4a817c",4)
            txt(d,(744,516),"Phần cứng",26)
    elif num==20:
        desk(d,339,585,815)
        for j,(yr,frac,c) in enumerate([("2024",1,"#5d9a8f"),("2025",651.542/801.473,"#dd9d71")]):
            x=507+266*j; y=493; u=phase(p,.05+j*.24,.47+j*.24)
            ht=max(1,round(225*frac*u))
            rr(d,x,y-ht,136,ht,5,c,INK,4)
            for k in range(1,int(ht/36)):line(d,[(x+7,y-k*36),(x+128,y-k*36)],INK,2)
            txt(d,(x+70,531),yr,27)
        if p>.58:arrow(d,[(659,275),(719,275),(755,312)],phase(p,.58,.85),"#ae6457",4)
    elif num==22:
        desk(d,348,579,826)
        calendar(d,443,240,"Tuần này",4);calendar(d,896,238,"Tháng tới",8)
        u=phase(p,.08,.48);banknote(d,at(691,530,u),483-51*math.sin(math.pi*u),.62)
        v=phase(p,.45,.92);parcel(d,at(701,965,v),513-39*math.sin(math.pi*v),.80)
    elif num==23:
        desk(d,343,573,804);vault(d,403,341,1.05,phase(p,.02,.31))
        for j in range(3):
            u=phase(p,.07+j*.15,.36+j*.15)
            banknote(d,at(557,925,u),420-43*math.sin(math.pi*u)-j*3,.55)
            if p>.34+j*.15:chip(d,861+61*j,480-j*5,.50)
        cam(im,740,466,128)
    elif num==24:
        desk(d,371,582,771); calendar(d,469,244,"30 / 09",14)
        vault(d,790,321,1.28,phase(p,.10,.58))
        for j in range(3):
            if p>.46+j*.055:banknote(d,961,462-j*7,.43)
    elif num==26:
        desk(d,343,581,807)
        stake(d,422,351,149);u=phase(p,.10,.75)
        arrow(d,[(605,410),(665,410),(715,355),(771,355)],u,"#3f837c",4)
        arrow(d,[(607,410),(665,410),(712,471),(773,471)],u,"#3f837c",4)
        banknote(d,865,352,.93);stake(d,814,437,110)
        txt(d,(1013,349),"1,14 USD",28)
        txt(d,(1028,472),"0,1 cổ phần",25)
    elif num==27:
        desk(d,327,580,820)
        u=phase(p,.04,.64)
        for j in range(10):
            xx=417+j*66;yy=at(351,406,phase(p,.04+j*.036,.29+j*.036))
            rr(d,xx,yy,60,76,7,GOLD if j<9 else MINT,INK,3)
            for k in range(2):line(d,[(xx+12,yy+22+k*8),(xx+43,yy+22+k*8)],"#8a9377",2)
        if u>.82:
            line(d,[(418,494),(418,510),(1001,510),(1001,494)],INK,3)
            txt(d,(709,541),"Bên mua · khoảng 90%",27)
        if p>.62:
            txt(d,(751,243),"Nếu hoàn tất",43,INK,display=True)
    else:
        return False
    return True


def draw_scene(im, scene, t, dur, index):
    """Fill one 1280x720 frame. t is local seconds; no hidden clocks or RNG."""
    kind=scene.get("kind","end")
    try:num=int(re.search(r"\d+",str(scene["id"])).group(0))
    except (TypeError,KeyError,AttributeError): num=index+1
    p=min(1,max(0,t/max(.03333,dur)))
    variant={"pov":{3:"ride",4:"water",5:"share"}.get(num,"ride"),"drone":"flight" if num==11 else "repair","end":"outro"}.get(kind,"set")
    if variant=="share": base=background("phone","set")
    else: base=background(kind,variant)
    im.paste(base,(0,0))
    d=ImageDraw.Draw(im)
    if later(im,d,p,t,num):pass
    elif kind=="market":market(im,d,p,t,num)
    elif kind=="pov":route_scene(im,d,p,t,variant)
    elif kind=="retail":retail(im,d,p,t,num)
    elif kind=="drone":drones(im,d,p,t,num)
    elif kind=="phone":devices(im,d,p,t,False)
    elif kind=="service":devices(im,d,p,t,True)
    elif kind=="cash":cash(im,d,p,t)
    elif kind=="deal":agreement(im,d,p,t,num)
    else:outro(im,d,p,t)
    y=139 if kind=="retail" or (num==28 and .31<=p<.75) else 61
    x=354 if kind in ("phone","deal","service") or num in (5,28) else 271
    title(d,scene.get("title","") if kind not in ("open",) else "",kind=="market",y,x)

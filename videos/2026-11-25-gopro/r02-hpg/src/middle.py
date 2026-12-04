"""Karma to cloud. Cut on a clause; one physical operation per set-up."""
from pathlib import Path
from functools import lru_cache
import math
import json
import fitz
from PIL import Image, ImageDraw, ImageFont, ImageOps

B=Path(__file__).resolve().parents[2]
R=B.parents[1]
FONT=R/'videos/2026-11-25-hoa-phat/r09-ova/public/fonts'
CAST=B/'src/art-assets'
TIMES={s['id']:[x['start']-s['start'] for x in s['lines']] for s in json.loads((B/'src/beats.json').read_text('utf8'))}
I='#18283a'; P='#f9f0d6'; G='#e5b561'; M='#80bdb5'; RED='#b95b49'
def sm(t,a,b):
    z=max(0,min(1,(t-a)/max(.001,b-a)));return z*z*(3-2*z)
def mix(a,b,u):return a+(b-a)*u
@lru_cache(550)
def vec(w,h,s,data):
    xml=f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w*s)}" height="{int(h*s)}" viewBox="0 0 {w} {h}"><g stroke-linecap="round" stroke-linejoin="round">{data}</g></svg>'
    doc=fitz.open(stream=xml.encode(),filetype='svg')
    pm=doc[0].get_pixmap(alpha=True)
    im=Image.frombytes('RGBa',(pm.width,pm.height),pm.samples).convert('RGBA')
    return im
def paint(im,x,y,a):
    im.paste(a,(round(x),round(y)),a if a.mode=='RGBA' else None)
def path(ds,fill='none',stroke=I,sw=4): return f'<path d="{ds}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def rect(x,y,w,h,fill,sw=0,rx=0,stroke=I):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def circ(x,y,r,fill,sw=0,stroke=I):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ell(x,y,rx,ry,fill,sw=0,stroke=I):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
@lru_cache(None)
def font(n):return ImageFont.truetype(str(FONT/'Baloo2-ExtraBold.ttf'),n)
def text(im,x,y,s,n,fill=P):ImageDraw.Draw(im).text((round(x),round(y)),s,font=font(n),fill=fill,anchor='mm')
@lru_cache(120)
def actor(role,h,pose,flip):
    im=Image.open(CAST/f'{role}-{pose}.png').convert('RGBA')
    im=im.resize((round(im.width*h/im.height),h),Image.Resampling.LANCZOS)
    return ImageOps.mirror(im) if flip else im
def person(im,role,x,floor,h,g,flip=False):
    a=actor(role,h,round(min(1,max(0,g))*12),flip)
    paint(im,x-a.width/2,floor-h*.96,a)
def horizontal(color1,color2):
    im=Image.new('RGB',(1,720)); px=im.load()
    c1=bytes.fromhex(color1[1:]);c2=bytes.fromhex(color2[1:])
    for y in range(720):px[0,y]=tuple(int(mix(a,b,y/719)) for a,b in zip(c1,c2))
    return im.resize((1280,720))
def label(im,x,y,t,s=34,c=P):text(im,x,y,t,s,c)

@lru_cache(None)
def plate(name):
    if name in ('shore','reef','trail'):
        sea=name=='shore';reef=name=='reef'
        im=horizontal('#203950' if sea else '#286679' if reef else '#356272','#c6a688' if sea else '#0b343f' if reef else '#e3c183');z=''
        if not reef:
            z+=circ(1075,125,41,'#f1d090')+path('M0 344L140 281 235 306 394 213 510 255 674 192 811 254 969 215 1091 277 1280 220V514H0Z','#607b82','none')
            z+=path('M0 370L172 343 300 356 493 283 602 291 801 338 965 284 1078 299 1280 264V489H0Z','#456474','none')
        if sea:
            z+=path('M0 366Q306 351 648 368T1280 355V720H0Z','#598f9a','none')
            for j in range(58):
                x=(j*257)%1250;y=376+(j*67)%216
                z+=path(f'M{x} {y}q21 -3 44 0',stroke='#83b3b6',sw=2)
            z+=path('M0 530Q190 493 321 522T644 539Q799 532 965 571T1280 606V720H0Z','#dfcba6','none')+path('M0 517Q180 482 321 513T644 531Q799 524 965 563T1280 597',stroke='#e3f0dc',sw=4)
            z+=path('M-18 657q67 -98 168 -81l157 88 65 56H0Z','#526c69','none')
            for j in range(8):z+=path(f'M{52+j*30} {641+j%3*10}l-14 -40 18 22 4 -54 6 44 13 -18 -8 53z','#3b5959','none')
        elif reef:
            for j in range(9):
                x=j*200-60;z+=path(f'M{x} 0h25l-125 430z','#337c87','none')
            z+=path('M0 588q146 -143 250 -77t180 5q219 -50 376 20t254 -23l220 43v164H0Z','#285963','none')
            for j in range(50):
                x=(j*179)%1300;y=612+(j*47)%120;r=9+j%7*3
                z+=ell(x,y,r,r*.64,['#488883','#a98971','#64948c','#497a76'][j%4])
        else:
            z+=path('M0 459l202-170 135 73 153-55 161 65 178-128 199 83 252-88v481H0Z','#4e7771','none')+path('M0 549q244-161 442-110t404-56q130 -38 434 -24v361H0Z','#729881','none')+path('M750 378q-164 54-43 89t-107 100q-112 46-288 153h445q59-75 175-117t18-79q-158-42-145-68t71-76z','#ccb58b','none')
        paint(im,0,0,vec(1280,720,1,z));return im
    if name in ('blue','mat'):
        im=horizontal('#203c4a' if name=='blue' else '#3b514f','#162c3c' if name=='blue' else '#263e42')
        d=ImageDraw.Draw(im)
        for i in range(0,1280,41):d.line((i,0,i,720),fill='#2c4855' if name=='blue' else '#405753')
        for i in range(0,720,41):d.line((0,i,1280,i),fill='#2c4855' if name=='blue' else '#405753')
        for j in range(23):
            x=70+j*53;d.line((x,662,x,651-(j%5==0)*8),fill='#7b8d86',width=2)
        return im
    cafe=name in ('cafe','edit'); im=horizontal('#735c48' if cafe else '#253c4c','#bc9776' if cafe else '#64777a')
    z=''
    # A continuous location with deep windows, night silhouette, wall fixtures and work surface.
    for j in range(9):
        yy=56+j*50
        z+=path(f'M0 {yy}h1280',stroke='#886f56' if cafe else '#4d6065',sw=1)
        for x in range(-16+(j%2)*88,1280,178):z+=path(f'M{x} {yy}v50',stroke='#886f56' if cafe else '#4d6065',sw=1)
    for x in ([24,435,850] if cafe else [112,784]):
        ww=383 if cafe else 390
        z+=rect(x,100,ww,238,'#344954',6,5)+rect(x+9,110,ww-18,216,'#607a80',0)
        z+=path(f'M{x+10} 263q83 -56 154 -18t{ww-175} -33v112H{x+10}Z','#4b656a','none')
        for j in range(7):
            xx=x+10+j*51;hh=34+(j*41)%62;z+=rect(xx,325-hh,43,hh,'#3d555c')
            z+=rect(xx+7,333-hh,5,7,'#d8ab62')
        z+=path(f'M{x+ww//2} 106v221M{x+7} 193h{ww-14}',stroke='#273c44',sw=7)+rect(x-6,324,ww+12,11,'#8d8671',3)
    for x in ([198,778] if cafe else [486,1038]):
        z+=path(f'M{x} 0v67',stroke=I,sw=4)+path(f'M{x-62} 103q10 -38 53 -38h18q43 0 53 38z','#456062',I,5)+ell(x,104,54,8,'#f9d58a',3)
    if cafe:
        z+=rect(21,402,259,12,'#543f39',3)+rect(21,474,259,13,'#543f39',3)
        for j in range(8):
            xx=30+j%4*59;yy=401+j//4*71
            z+=path(f'M{xx} {yy-30}h35q2 32-17 30t-18-30z','#ddc8a1',I,3)+path(f'M{xx+35} {yy-24}q20-7 11 7l-11 6',stroke=I,sw=3)
        for j in range(4):
            x=974+j*38
            z+=path(f'M{x} 479v-45l8-8v-14h8v14l8 8v45z',['#718a79','#ba8e61'][j%2],I,2)
        z+=rect(947,479,183,9,'#695143',3)
    else:
        z+=rect(516,184,211,111,'#526967',4,3)
        for j in range(4):
            xx=542+j*46
            z+=path(f'M{xx-10} 202l9 8 9-8 4 10-9 10v42q-2 10-10 4v-45l-10-12z','#a8ada1',I,2)
        z+=path('M29 412h141l27 23H20Z','#7d8a82',I,4)+rect(28,435,164,87,'#586e72',4)
        for j in range(3):z+=rect(40,447+j*22,137,14,'#698184',2)+rect(87,452+j*22,36,3,'#c6c5af')
    z+=rect(0,529,1280,191,'#53666a' if not cafe else '#956c50')+path('M0 529h1280',stroke=I,sw=5)
    for x in range(-600,1900,155):z+=path(f'M{640+(x-640)*.59} 533l{(x-640)*.41} 187',stroke='#697879' if not cafe else '#a17c62',sw=2)
    if name in ('shop','edit','cafe','service'):
        z+=path('M289 527l82-52h693l89 52v14H289z','#d6ad78',I,5)+path('M302 541h841v38H302z','#967453',I,4)
        for x in [331,1087]:z+=path(f'M{x} 578h23l-3 100h-21z','#5e574a',I,4)
    paint(im,0,0,vec(1280,720,1,z));return im

@lru_cache(80)
def camera(w):
    z=path('M17 33l148-14 32 18v91l-147 13-33-13Z','#485660',I,4)+path('M17 33l33 15 147-11-35-18Z','#929a93',I,4)+path('M50 48l147-11v91L50 141Z','#384953',I,4)+path('M26 45l14 7v67l-14-7z','#67716e','none')+path('M61 63l53-5v36l-53 5z','#819893',I,3)+path('M69 70l20-2m-19 9l28-3',stroke='#364d55',sw=2)
    z+=rect(128,48,57,64,'#1c303d',3,11)+circ(156,77,21,'#556e74',3)+circ(156,77,14,'#1e3848')+circ(151,70,5,'#9ed1cc')+circ(112,114,3,'#dc7354')
    return vec(210,150,w/210,z)
def cam(im,x,y,w):paint(im,x-w*.5,y-w*.34,camera(w))
@lru_cache(40)
def body(w):
    z=''
    for track in ['M174 107l-64-41-30 7','M224 99l80-45 32 8','M144 139l-93 9-28 18','M222 134l85 27 51-4']:
        z+=path(track,stroke=I,sw=19)+path(track,stroke='#aab4ae',sw=11)
    for x,y in [(77,69),(336,59),(31,163),(358,157)]:
        z+=rect(x-9,y-12,18,18,'#4e5b60',4,5)+ell(x,y-11,11,6,'#a9b4b1',3)
    z+=path('M119 114q8-15 47-26l64 3q33 3 41 25l-7 25q-28 17-79 18l-61-17z','#8a9795',I,4)+path('M121 114q16-19 51-24l58 3 21 9q24 14 4 22l-59 18q-32 3-74-11z','#e3e4d4',I,4)+path('M153 108l34-10 35 3-31 10z','#7f8885','none')
    z+=path('M139 147l-9 36 40 8m71-49 3 34 45 4',stroke=I,sw=8)+path('M139 147l-9 36 40 8m71-49 3 34 45 4',stroke='#a9b4af',sw=3)
    z+=path('M195 151v12q2 11 15 13l15 1',stroke=I,sw=7)+rect(205,153,36,30,'#3c4b50',4,5)+circ(231,166,9,'#83acae',3)+circ(231,166,5,I)
    return vec(390,221,w/390,z)
def drone(im,x,y,w,t,speed=1):
    a=body(w);left=x-w*.5;top=y-w*.31;paint(im,left,top,a);d=ImageDraw.Draw(im)
    for xx,yy in [(77,55),(336,45),(31,149),(358,143)]:
        xx=left+xx*w/390;yy=top+yy*w/390;angle=t*18*speed+(xx%9);lx=w*.10*math.cos(angle);ly=w*.017*math.sin(angle)
        d.line((xx-lx,yy-ly,xx+lx,yy+ly),fill='#263c4c',width=max(2,round(w/83)));d.ellipse((xx-3,yy-2,xx+3,yy+2),fill=P)
@lru_cache(30)
def box(w):
    z=path('M4 36l82-28 92 20-82 32Z','#e8bd83',I,3)+path('M4 36l91 24v69L4 99Z','#c69a6a',I,3)+path('M95 60l83-32v69l-83 32Z','#ab7955',I,3)+path('M41 24l94 22v25l-13 5V51L27 29Z','#efc987','none')+path('M19 70l25 7v14l-25-7z','#efe4c7',I,1)
    return vec(184,135,w/184,z)
def carton(im,x,y,w):paint(im,x-w*.5,y-w*.72,box(w))
@lru_cache(64)
def handheld(w,mode):
    z=rect(5,4,120,205,'#283e48',5,17)+rect(12,13,106,188,'#eee5c9',3,12)
    z+=rect(17,37,96,133,'#8cbdba',0,5)
    if mode in ('cafe','cafe_sent'):
        z+=rect(17,107,96,60,'#af8462')+ell(66,112,28,10,G,3)+path('M49 84q-3 24 15 27t23-27Z','#f3e8c8',I,3)+path('M82 88q19-8 13 8l-7 3',stroke=I,sw=3)
    else:z+=path('M17 116l26-32 13 8 20-32 37 58v49H17z','#557d79','none')+path('M17 142q26-23 44-16t52-20v61H17Z','#75957c','none')+path('M57 165q28-18 16-27t3-19q-4 11 13 16t-2 30z','#d3b686','none')
    z+=rect(44,17,41,7,'#243946',0,4)
    if mode in ('sent','cafe_sent'): z+=path('M48 182l10 8 20-18',stroke='#347f75',sw=5)
    else:z+=circ(64,183,8,RED if mode=='cafe' else I)
    return vec(130,215,w/130,z)
def phone(im,x,y,w,mode='trail'):paint(im,x-w/2,y-w*.83,handheld(w,mode))
def moving_photo(im,x,y,w,tag='trail'):
    a=thumbnail(w,tag);paint(im,x-w/2,y-a.height/2,a)
@lru_cache(20)
def thumbnail(w,tag):
    if tag.startswith('bend'):
        idx=int(tag[-1]);a=plate('trail').crop([(240,190,1100,674),(334,226,1180,699),(360,260,1080,710),(430,256,1160,707),(206,120,1150,708)][idx])
    else:a=plate(tag)
    a=a.resize((w-12,round(w*.55)-12),Image.Resampling.LANCZOS)
    o=Image.new('RGB',(w,round(w*.55)),P);o.paste(a,(6,5));return o

@lru_cache(None)
def latch_plate():
    # Side cutaway: pack slides out of rails; connectors and sprung latch are separate, identifiable parts.
    im=plate('blue').copy();z=path('M316 299l95-58h486l72 51-75 36H328z','#aababa',I,5)+path('M315 298l580 28v163l-578-25Z','#728e94',I,6)+path('M447 323l372 16v109l-373-17z','#243a48',I,5)+path('M467 327l341 15v10l-340-14z','#cdd6ca','none')+path('M452 426l362 13v10l-364-14Z','#a8b9af','none')+path('M895 326l74-34v161l-75 35Z','#4c6975',I,5)
    z+=path('M816 341l27-10v106l-27 11Z','#bfaa76',I,3)
    for y in [358,378,398,418]:z+=path(f'M812 {y}l25-9',stroke=G,sw=5)
    for x,y in [(341,321),(861,348),(340,440),(862,462)]:z+=circ(x,y,6,'#aab9b7',2)+path(f'M{x-3} {y+1}l6-2',stroke=I,sw=2)
    paint(im,0,0,vec(1280,720,1,z));return im
@lru_cache(None)
def pack():
    z=path('M4 35l28-23 259 7 45 19-32 20Z','#7e8e91',I,4)+path('M4 35l302 19v76l-301-18Z','#405663',I,5)+path('M306 54l31-16v73l-31 19Z','#263b49',I,4)+rect(30,58,148,23,'#738285',0,4)
    for j in range(6):z+=path(f'M{42+j*23} 61l3 14',stroke='#536a70',sw=4)
    z+=path('M20 97l259 15',stroke='#8a9b9a',sw=3)
    return vec(345,135,1,z)
def battery(im,t):
    im.paste(latch_plate());d=ImageDraw.Draw(im)
    unlatch=sm(t,10.8,12.9); slide=sm(t,14.45,16.9)
    x=498-157*slide;paint(im,x,322,pack())
    a=math.radians(-30-32*unlatch);bx,by=641,312;tip=(bx+64*math.cos(a),by+64*math.sin(a))
    d.line((bx,by,*tip),fill=I,width=17);d.line((bx,by,*tip),fill=G,width=9);d.ellipse((bx-8,by-8,bx+8,by+8),fill='#d3b777',outline=I,width=3)
    d.line((tip[0],tip[1]-9,678,205,762,205),fill=G,width=3);label(im,835,202,'Chốt pin',31)
    if slide>.36:
        d.line((818,440,864,530,958,530),fill=G,width=3);label(im,1028,530,'Hở mạch',29,G)
    lit=not slide>.58;d.ellipse((882,210,902,230),fill='#9ee0ba' if lit else '#514b49',outline=I,width=3)
    label(im,633,127,'Nguồn điện',48)

def cup(im,x,y,w):
    z=ell(58,73,54,11,'#b09b7e',2)+path('M21 21q-2 42 29 46t39-46z',P,I,4)+ell(55,23,34,7,'#5b4134',3)+path('M89 29q28-12 20 10t-23 11',stroke=I,sw=4)
    paint(im,x-w/2,y-w*.67,vec(118,90,w/118,z))
def travel(im,x1,y1,x2,y2,u):
    d=ImageDraw.Draw(im);steps=35
    pts=[(mix(x1,x2,j/steps),mix(y1,y2,j/steps)-math.sin(math.pi*j/steps)*85) for j in range(steps+1)]
    m=max(1,int(u*steps))
    for j in range(0,m-1,3):d.line((pts[j],pts[min(j+1,m)]),fill=G,width=4)
    return mix(x1,x2,u),mix(y1,y2,u)-85*math.sin(u*math.pi)
def scene11(im,t):
    im.paste(plate('shore'))
    d=ImageDraw.Draw(im);a=sm(t,.3,7.3);b=sm(t,9.3,14.2)
    person(im,'buyer',550,620,180,.2+.67*a)
    x=622+205*a+78*b;y=457-213*a-37*b
    d.ellipse((x-86+18*a,571,x+86-18*a,580),fill='#948f78')
    drone(im,x,y,450 if t<14.2 else 360,t)
    if t>14.2:
        im.paste(plate('mat'));u=sm(t,14.25,17.2);drone(im,747,305,758,t)
        d=ImageDraw.Draw(im);d.line((837,406,888,506,972,506),fill=G,width=3);label(im,1051,504,'Máy quay',30)
        label(im,543,162,'Thiết bị bay',35)
def scene12(im,t):
    if t<10.7:
        im.paste(plate('shop'));person(im,'operator',932,646,312,.27+.58*sm(t,2,7),True)
        a=sm(t,5.9,7.3);drone(im,643,327+32*a,380,t,1-a);carton(im,656+152*sm(t,8.4,10.6),554,168)
    else:battery(im,t)
def scene13(im,t):
    if t<8.25:
        im.paste(plate('blue'));d=ImageDraw.Draw(im)
        if t<2.8:
            cam(im,697,360,420);d.ellipse((760,394,778,412),fill=RED if t<1.4 else I);label(im,718,555,'Đoạn phim dừng',38)
        else:
            h=sm(t,3.1,6.5);drone(im,715,265+95*h,555,t,1-h)
            for j in range(4):
                x=519+j*112;d.line((x,476,x-16,486),fill='#b7b299',width=3)
            d.line((335,490,1050,490),fill='#9ba99c',width=4);label(im,723,549,'Mất lực nâng',38,G)
    else:
        im.paste(plate('shop'));u=sm(t,8.4,11.4);v=sm(t,11.5,14.5)
        person(im,'buyer',413,613,297,1-u)
        person(im,'operator',898,614,311,.25+.7*v,True)
        carton(im,510+244*u,511,172)
        if v:
            drone(im,756+30*v,438-56*v,225,t,0)
        if t>14.6:
            d=ImageDraw.Draw(im);d.line((788,458,861,409),fill=I,width=8);d.line((799,452,864,408),fill=G,width=4)
def scene14(im,t):
    im.paste(plate('shore') if t<14.65 else plate('shop'))
    if t<14.65:
        d=ImageDraw.Draw(im);rise=sm(t,4.5,9.7);x=605+210*sm(t,.25,14);y=385-152*rise
        d.polygon([(x,y+4),(x-94-52*rise,540),(x+98+67*rise,540)],fill='#a9b4a0')
        drone(im,x,y,236,t)
    else:
        for j in range(3):
            u=sm(t,14.8+j*.97,17.5+j*.97)
            carton(im,558+j*142+u*660,521,170)
        if t>18.1:label(im,740,296,'Rời thị trường drone',38)
def scene15(im,t):
    im.paste(plate('cafe'));u=sm(t,3.55,6.3);v=sm(t,6.45,8.5)
    person(im,'buyer',429,648,378,.13+.84*u)
    person(im,'keeper',941,632,315,.27+.5*v,True)
    cup(im,774,522,131);cup(im,600,504,100)
    if t<9.42:
        phone(im,447+76*u,517-141*u,60,'cafe')
    else:
        # Over-the-table reverse angle. The same cup survives into the recorded picture.
        im.paste(plate('mat'));cup(im,450,530,240)
        phone(im,751,359,235,'cafe' if t<14.4 else 'cafe_sent')
        d=ImageDraw.Draw(im);p=sm(t,10,13.6);d.ellipse((765-9,546-9,765+9,546+9),fill=G if p<.97 else M)
        if t>13.5:
            u=sm(t,13.6,16.3);xx,yy=travel(im,878,373,1057,286,u)
            d.polygon([(xx-14,yy-4),(xx+14,yy-11),(xx+4,yy+14)],fill=P,outline=I)
def scene16(im,t):
    sea=t>=9.48;im.paste(plate('reef' if sea else 'trail'))
    if sea:
        u=sm(t,9.6,18);x=530+230*u;y=356-32*u
        d=ImageDraw.Draw(im);d.polygon([(x,y),(x+210,y-106),(x+210,y+121)],fill='#52909a')
        cam(im,x,y,238); label(im,787,579,'Góc nhìn đi cùng mình',34)
    else:
        d=ImageDraw.Draw(im);x=691;y=388
        d.line((x-254,y+58,x-177,y+65,x-65,y+4,x+74,y-2,x+164,y-76,x+225,y-69),fill=I,width=22,joint='curve')
        cam(im,696,338,168);d.line((689,390,689,402),fill=G,width=10)
def scene17(im,t):
    im.paste(plate('mat'))
    d=ImageDraw.Draw(im)
    if t<10.05:
        # A physical filmstrip is trimmed. Unselected ends separate; the chosen bend stays registered.
        u=sm(t,2.2,5.0);v=sm(t,6.35,9.45);x=392
        for j in range(5):
            shift=(-88*v if j<2 else 88*v if j>2 else 0)
            xx=x+j*139+shift; yy=339+(37*v if j!=2 else 0)
            d.rectangle((xx-2,yy-60,xx+140,yy+62),fill=I)
            thumb=thumbnail(130,'bend'+str(j));paint(im,xx+3,yy-38,thumb)
            for k in range(6):
                for y in [yy-53,yy+43]:d.rounded_rectangle((xx+4+k*22,y,xx+15+k*22,y+7),radius=2,fill=P)
        p=sm(t,3.5,5.7);xx=mix(403,672,p)
        d.line((xx,240,xx,453),fill=G,width=4);d.polygon([(xx-12,231),(xx+12,231),(xx,249)],fill=G)
        if v>.1:
            for xx in [669,809]:d.line((xx,264,xx,413),fill=G,width=4)
            label(im,740,531,'Giữ khúc cua',40)
        else:label(im,740,526,'Tìm đúng khoảnh khắc',37)
    else:
        phone(im,988,365,196,'sent' if t>14.5 else 'trail')
        cam(im,435,416,222);u=sm(t,10.1,15.1)
        xx,yy=travel(im,543,355,960,349,u)
        if u<.98:moving_photo(im,xx,yy,96)
        if t>14.7:label(im,705,541,'Đã gửi',37,M)
def scene18(im,t):
    im.paste(plate('blue'));d=ImageDraw.Draw(im)
    # Filmed memorabilia moves from a card into a permanent archive, then returns to an edit.
    a=sm(t,2.0,6.4);b=sm(t,8.3,13);c=sm(t,13.15,17.1)
    phone(im,421,415,145,'sent' if a>.9 else 'trail')
    z=path('M34 85q-15-49 39-59 35-43 82-7 25-8 41 14 36 3 37 32 26 45-43 48H56Q10 116 10 94q0-16 24-9z','#8db8b5',I,5)+path('M47 99h144',stroke='#c7d9c7',sw=4)
    paint(im,709,186,vec(242,124,1.24,z))
    for j in range(3):
        d.rounded_rectangle((729,331+j*26,972,348+j*26),radius=4,fill='#7b9193',outline=I,width=3)
        d.ellipse((941,336+j*26,949,344+j*26),fill=G if a>j*.25 else '#455c62')
    for j in range(3):
        u=sm(t,2+j*.75,5+j*.75)
        if 0<u<1:
            xx,yy=travel(im,491,405,786,318,u);moving_photo(im,xx,yy,87,'reef' if j==1 else 'trail')
    if b:
        for j in range(3):
            u=sm(t,8.4+j*.63,11.4+j*.63);x=mix(849,640+j*130,u);y=mix(339,496,u)
            if u:moving_photo(im,x,y,127,'reef' if j==1 else 'trail' if j==2 else 'shore')
    if c:
        xx=640+130*sm(t,13.6,15.7);d.line((xx-49,543,xx+49,543),fill=G,width=5)
        label(im,786,599,'Xem lại · Biên tập',34)

def draw(im,scene,f,n):
    i=int(scene['id'][-2:]);globals()[f'scene{i}'](im,f/30)

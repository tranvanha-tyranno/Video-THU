"""HPG nocturne/paper/workshop sequences. Time is the locked local narrative frame."""
from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageOps
import math,json
A=Path(__file__).resolve().parent/'early-assets';B=A.parents[2];R=B.parents[1]
F=R/'videos/2026-11-25-hoa-phat/r09-ova/public/fonts'
I='#1b313b';G='#eabd6b';P='#f5e7c8';T='#528e82';RED='#ad5b4b'
def e(f,a,b):
    q=min(1,max(0,(f-a)/max(.01,b-a)));return q*q*(3-2*q)
def lerp(a,b,q):return a+(b-a)*q
@lru_cache(140)
def img(k,w=0,h=0):
    m=Image.open(A/(k+'.png')).convert('RGBA')
    if w:m=m.resize((w,h or round(w*m.height/m.width)),Image.Resampling.LANCZOS)
    return m
def put(im,k,x,y,w=0,h=0):
    a=img(k,round(w),round(h));im.paste(a,(round(x),round(y)),a)
def bg(im,k):im.paste(img(k),(0,0))
@lru_cache(34)
def ft(n,b):return ImageFont.truetype(str(F/('Baloo2-ExtraBold.ttf' if b else 'BeVietnamPro-Bold.ttf')),n)
def wr(d,x,y,s,size=33,color=I,b=True,anchor='la'):d.text((round(x),round(y)),s,font=ft(size,b),anchor=anchor,fill=color)
def line(d,pts,w,c):d.line([(round(x),round(y)) for x,y in pts],fill=c,width=w,joint='curve')
def poly(d,pts,c,w=3,st=I):
    d.polygon(pts,fill=c);line(d,[*pts,pts[0]],w,st)
def rect(d,coords,c,rad=0,st=I,w=3):d.rounded_rectangle(tuple(round(x) for x in coords),rad,fill=c,outline=st,width=w)
def shade(d,x,y,w):d.ellipse((x-w/2,y-8,x+w/2,y+8),fill='#415051')
@lru_cache(195)
def castsrc(role,pose,h,inv):
    a=Image.open(B/'src/art-assets'/f'{role}-{pose}.png').convert('RGBA')
    if inv:a=ImageOps.mirror(a)
    return a.resize((round(a.width*h/a.height),h),Image.Resampling.LANCZOS)
def cast(im,role,x,y,h,q,inv=False):
    a=castsrc(role,round(12*min(1,max(0,q))),h,inv);im.paste(a,(round(x-a.width*.5),round(y-a.height)),a)
def voucher(d,x,y,w=239,h=123,c=P):
    pts=[(x,y+8),(x+w-17,y),(x+w,y+14),(x+w-4,y+h),(x+4,y+h+8)]
    poly(d,pts,c);line(d,[(x+13,y+23),(x+w-11,y+17)],2,'#998d76')
    for j,l in enumerate([.7,.55,.61]):line(d,[(x+19,y+36+j*10),(x+19+w*l,y+33+j*10)],2,'#aaa28a')
def marker(d,f,a,b,x,y,w,c=RED):line(d,[(x,y),(x+w*e(f,a,b),y-2)],5,c)
def mount(im,f,variant='road'):
    bg(im,'valley');d=ImageDraw.Draw(im)
    u=e(f,15,132);v=e(f,180,325)
    path=[(324,551-8*v),(453,536),(585,571),(747,614),(864,554),(1009,516-13*v),(1174,531-14*v)]
    line(d,path,34,I);line(d,path,20,'#889c99');line(d,path,5,'#bbba9d')
    for a,b in [(323,436),(1032,1174)]:
        line(d,[(a,546 if a<400 else 521),(b,539 if a<400 else 529)],36,'#293742')
    line(d,[(740,594),(742,489)],22,I);rect(d,(709,478,778,508),'#8e9d8f',6,I,4)
    put(im,'camera',617,lerp(252,325,u),246)
    for j,(x,y) in enumerate([(393,541),(1085,525)]):
        sg=-1 if j==0 else 1
        line(d,[(x+sg*158,714),(x+sg*55,y+80),(x+sg*22,y+19)],67,'#344651')
        line(d,[(x+sg*52,y+55),(x+sg*15,y+4)],33,'#d4a278')
        rect(d,(x-26,y-14,x+27,y+21),'#e4b78c',10,I,4)
def signed(im,f):
    bg(im,'paper');d=ImageDraw.Draw(im)
    wr(d,267,71,'GOPRO',25);wr(d,1036,68,'2026',24,anchor='ra')
    wr(d,270,148,'Thỏa thuận sáp nhập',56)
    for j,width in enumerate([603,489,566,348]):line(d,[(278,283+j*26),(278+width,279+j*26)],3,'#abac90')
    curve=[(655,482),(678,465),(684,492),(708,449),(706,480),(734,475),(749,463),(755,480),(805,468)]
    q=e(f,144,232)*(len(curve)-1);a=min(len(curve)-2,int(q));pt=(lerp(curve[a][0],curve[a+1][0],q-a),lerp(curve[a][1],curve[a+1][1],q-a))
    line(d,[*curve[:a+1],pt],5,T);x,y=pt
    poly(d,[(x,y),(x+9,y-25),(x+102,y-114),(x+113,y-104),(x+22,y-12)],'#5a7f7c',3)
    line(d,[(x+92,y-106),(x+101,y-98)],5,G)
def valuation(im,f,end=False):
    bg(im,'paper');d=ImageDraw.Draw(im)
    wr(d,266,70,'GOPRO',24);wr(d,1095,65,'22 . 10 . 2014',23,anchor='ra')
    wr(d,266,133,'Vốn hóa thị trường',46)
    wr(d,262,199,'≈ 10 tỷ',110);wr(d,648,263,'USD',46,T);marker(d,f,20,91,276,366,401)
    put(im,'camera',750,224,310)
    for j in range(3):
        q=e(f,38+j*17,99+j*17);x=295+69*j;y=lerp(489,442,q)
        voucher(d,x,y,181,90,['#dcc398','#ecd6ad','#f4e9bf'][j])
    wr(d,720,471,'22 tháng 10',28);wr(d,721,514,'2014',35,T)
def safe(im,f):
    bg(im,'city');d=ImageDraw.Draw(im)
    q=e(f,276,368);wr(d,240,112,'10 tỷ USD',73,P);marker(d,f,340,408,252,220,280,G)
    shade(d,834,566,518);put(im,'vault',557,187,535)
    w=max(18,round(315*(1-.87*q)));put(im,'door',652,294,w,234)
    if f>345:wr(d,253,285,'Tiền trong két?',44,'#c4d6c3')
def phone(im,x,y,w,f,kind='road'):
    d=ImageDraw.Draw(im);h=int(w*.57)
    rect(d,(x,y,x+w,y+h),'#182d36',24,'#a4b5aa',5);rect(d,(x+12,y+13,x+w-12,y+h-14),'#80aaa2',11,I,3)
    a=img('valley' if kind=='road' else 'water',w-34,h-40);im.paste(a,(round(x+17),round(y+19)))
    xx=x+35+(w-73)*e(f,5,103);line(d,[(x+33,y+h-32),(x+w-34,y+h-32)],5,'#f5e5bc');d.ellipse((xx-5,y+h-37,xx+5,y+h-27),fill=G)
def share(im,f):
    if f<413:
        bg(im,'shelf');d=ImageDraw.Draw(im);phone(im,598,208,503,f-260)
        put(im,'camera',291,354,289);line(d,[(494,477),(551,509),(585,491)],5,'#9ca68a')
        return
    bg(im,'street');d=ImageDraw.Draw(im)
    q=e(f,412,486);v=e(f,545,629)
    cast(im,'buyer',513,652,373,.12+.83*q);cast(im,'keeper',954,650,351,.16+.76*v,True)
    phone(im,615+40*q,379-14*q,189,f-429)
    if f>603:put(im,'camera',775+37*v,489-7*v,149)
def shop(im,f,idx):
    if idx==7 and f<165:
        bg(im,'shelf');phone(im,517,193,477,f,'water');put(im,'camera',857,392,215);return
    if idx==7:
        bg(im,'shelf');d=ImageDraw.Draw(im)
        q=e(f,164,270);shade(d,794,608,382);put(im,'bag',651,298,315)
        put(im,'camera',542+153*q,249+110*q-math.sin(math.pi*q)*61,243)
        # The front of the backpack occludes the camera after it settles inside.
        bag=img('bag',315);front=bag.crop((0,137,315,bag.height));im.paste(front,(651,435),front)
        if f>272:
            put(im,'box',948,376,209);wr(d,986,588,'Máy mới',30,P)
        return
    bg(im,'street' if idx==8 and f<180 else 'shelf');d=ImageDraw.Draw(im)
    if idx==8 and f<180:
        a=e(f,10,77);b=e(f,94,161)
        cast(im,'operator',466,660,338,.2+.72*a-.68*b);cast(im,'keeper',902,646,340,.3+.64*a,True)
        put(im,'box',500+157*a+61*b,392-19*math.sin(math.pi*a)+19*b,151);return
    if idx==8:
        for j in range(3):put(im,'box',394+j*191,291-j*6,201)
        x=898+31*e(f,231,287);voucher(d,x,406,210,134)
        wr(d,x+16,476,'Đơn tới',25);line(d,[(x+18,522),(x+157-97*e(f,270,387),520)],6,RED)
        if f>350:
            cast(im,'buyer',lerp(1235,994,e(f,354,515)),676,239,.14)
        return
    put(im,'camera',361,256,399)
    put(im,'ticket',780,315,275);wr(d,822,368,'Giá cũ',37)
    q=e(f,141,202)
    if q>0:
        x=lerp(1029,792,q);y=lerp(235,322,q)-math.sin(q*math.pi)*41
        put(im,'ticket',x,y,272);wr(d,x+40,y+53,'Giá mới',37,RED)
    if f>240:
        put(im,'box',956,441,162);marker(d,f,260,311,987,600,98,G)
def annual(im,f):
    bg(im,'paper');d=ImageDraw.Draw(im);wr(d,270,69,'GOPRO',23);wr(d,1097,65,'2015',24,anchor='ra')
    wr(d,269,132,'Một năm, hai nhịp',53)
    for j,name in enumerate(['Q1','Q2','Q3','Q4']):
        x=313+172*j;q=e(f,20+j*10,57+j*11);y=lerp(387,305,q)
        voucher(d,x,y,148,111,'#e9d5ab' if j<3 else '#e7b594')
        wr(d,x+67,y+72,name,29,I,anchor='mm')
    line(d,[(332,470),(332,495),(1012,492),(1012,468)],5,'#697b71')
    if f<215:wr(d,660,540,'Cả năm',42,T,anchor='mm')
    else:
        wr(d,663,533,'Cả năm tăng',35,T,anchor='mm')
        marker(d,f,337,391,824,444,127,RED)
        wr(d,886,222,'Quý IV giảm',31,RED,anchor='mm')
def draw(im,scene,f,n):
    idx=int(str(scene['id'])[1:]);d=ImageDraw.Draw(im)
    if idx==2:
        if f<140:valuation(im,f)
        elif f<250:signed(im,f)
        else:safe(im,f)
    elif idx==3:mount(im,f)
    elif idx==4:
        bg(im,'water'); q=e(f,0,n);x=279+340*q;y=297-77*q
        put(im,'camera',x,y,291)
        for j in range(6):
            xx=x+210+j*32;yy=y-8-j*20-14*math.sin(q*4+j);d.ellipse((xx,yy,xx+8+j%3,yy+8+j%3),outline='#a5d0ba',width=2)
    elif idx==5:share(im,f)
    elif idx==6:
        if f<320:valuation(im,f)
        else:
            bg(im,'shelf');put(im,'box',667,252,337);wr(d,306,287,'Số máy',45,P);wr(d,302,352,'không đổi',52,G)
            marker(d,f,373,470,310,442,236,G)
    elif idx in (7,8,9):shop(im,f,idx)
    elif idx==10:annual(im,f)
    elif idx==28:
        if f<188:mount(im,265+f)
        elif f<333:valuation(im,f-188)
        elif f<575:shop(im,170+(f-333)*1.2,7)
        elif f<668:
            bg(im,'shelf');put(im,'camera',326,313,259);phone(im,640,284,310,f-575);put(im,'box',978,326,187)
        elif f<892:signed(im,140+(f-668)*.58)
        else:
            bg(im,'city');put(im,'camera',735,353,267);wr(d,304,241,'Sự thật',70,P);wr(d,302,315,'ẩn giấu',82,G)
if __name__=='__main__':
    plan=json.loads((B/'plan.json').read_text('utf8'));dest=B/'r02-hpg/qa';dest.mkdir(exist_ok=True)
    frames=[(2,97),(2,202),(2,366),(5,500),(7,250),(8,158),(8,334),(9,215),(10,473),(28,948)]
    sheet=Image.new('RGB',(960,5*270))
    for j,(ix,f) in enumerate(frames):
        im=Image.new('RGB',(1280,720));draw(im,plan[ix-1],f,plan[ix-1]['n'])
        if j in [0,3,7]:im.save(dest/f'early-s{ix:02}-{f}.jpg',quality=93)
        sheet.paste(im.resize((480,270)),(j%2*480,j//2*270))
    sheet.save(dest/'early-proof.jpg',quality=90)

"""Late act: HPG scenery and cast, new optical-goods mechanisms on measured speech cues."""
from pathlib import Path
from functools import lru_cache
from math import sin,cos,pi
from PIL import Image,ImageDraw,ImageFont,ImageOps

SRC=Path(__file__).resolve().parent
PLATES=SRC/'late-assets'
CAST=SRC.parents[1]/'src/art-assets'
FONTS=SRC.parents[2]/'2026-11-25-hoa-phat/r09-ova/public/fonts'
INK='#17283b'; PAPER='#fff2d3'; GOLD='#efbd68'; MINT='#98c9b6'; RED='#b85d4b'
BLUE='#6d8c9b'; WHITE='#f5edd9'; GRAY='#9eacaa'
def ease(t,a,b):
    u=max(0,min(1,(t-a)/(b-a)));return u*u*(3-2*u)
def m(a,b,u):return a+(b-a)*u
def pts(*v):return [(int(x),int(y)) for x,y in v]
def ln(d,p,c=INK,w=4):d.line(pts(*p),fill=c,width=w,joint='curve')
def poly(d,p,c,edge=INK,w=4):
    p=pts(*p);d.polygon(p,fill=c);ln(d,p+[p[0]],edge,w)
def rect(d,x,y,w,h,c,r=0,edge=INK,sw=4):
    d.rounded_rectangle((int(x),int(y),int(x+w),int(y+h)),radius=r,fill=c,outline=edge,width=sw)
def oval(d,x,y,rx,ry,c,out=INK,w=3):d.ellipse((int(x-rx),int(y-ry),int(x+rx),int(y+ry)),fill=c,outline=out,width=w)
@lru_cache(None)
def font(size,alt=False):return ImageFont.truetype(str(FONTS/('BeVietnamPro-Bold.ttf' if alt else 'Baloo2-ExtraBold.ttf')),size)
def txt(d,x,y,s,size=41,c=INK,anchor='mm',alt=False):
    d.text((int(x),int(y)),s,font=font(size,alt),fill=c,anchor=anchor,stroke_width=0)
def stamp(d,x,y,s,w=160,col='#476960'):
    rect(d,x-w/2,y-20,w,41,None,4,col,3);txt(d,x,y,s,22,col,alt=True)
@lru_cache(None)
def plate(k):return Image.open(PLATES/(k+'.png')).convert('RGB')
def bg(im,k):im.paste(plate(k));return ImageDraw.Draw(im)
def desk(d):
    poly(d,[(0,536),(1280,514),(1280,717),(0,746)],'#b68c65')
    for a in range(6):ln(d,[(0,559+a*37),(1280,538+a*37)],'#a77f59',2)
    for a in range(3):ln(d,[(310+a*415,551),(360+a*415,549),(405+a*415,550)],'#caa077',3)

@lru_cache(None)
def sprite(k,w):
    im=Image.new('RGBA',(300,230));d=ImageDraw.Draw(im)
    if k=='camera':
        poly(d,[(20,68),(49,43),(260,30),(278,44),(278,169),(258,193),(33,205),(20,193)],'#354b57',w=6)
        poly(d,[(22,69),(45,47),(258,34),(247,58)],'#6e8589',w=3)
        poly(d,[(249,59),(274,43),(273,164),(251,188)],'#263b48',w=4)
        rect(d,26,65,222,133,'#415663',11,INK,5)
        rect(d,38,86,90,69,'#203643',7,'#82959a',3);rect(d,46,94,74,50,'#93b5b3',3,INK,3)
        poly(d,[(49,134),(63,116),(77,124),(90,108),(115,136)],'#527a78','#527a78',2)
        rect(d,151,65,83,87,'#253845',13,'#8c9b9b',3)
        for r,c in [(34,'#162936'),(29,'#769498'),(25,'#2c4858'),(19,'#192d41'),(12,'#335872')]:oval(d,193,108,r,r,c,'#192e3b',2)
        oval(d,186,99,5,4,'#b7e9df','#b7e9df',1);oval(d,201,118,3,3,'#76b3bb','#76b3bb',1)
        for a in range(5):
            for b in range(2):oval(d,172+a*8,169+b*7,2,2,'#203342','#203342',1)
        rect(d,45,171,27,5,'#de906c',2,INK,1)
    elif k=='box':
        poly(d,[(23,67),(95,34),(273,56),(202,92)],'#ebcc98')
        poly(d,[(23,67),(202,92),(202,208),(23,179)],'#cba577')
        poly(d,[(202,92),(273,56),(273,169),(202,208)],'#9c785b')
        poly(d,[(93,79),(111,82),(181,44),(164,43)],'#f1d493','#c19c70',2)
        poly(d,[(93,79),(111,82),(111,117),(93,110)],'#f2d897','#bc9c72',2)
        poly(d,[(46,112),(102,119),(103,155),(46,147)],'#fcf1d3','#ac8f6b',2)
        for j in range(10):ln(d,[(54+4*j,122+j*.4),(54+4*j,138+j*.4)],INK,1+(j%3==0))
        ln(d,[(231,112),(231,91),(225,100)],INK,3);ln(d,[(231,91),(237,94)],INK,3)
    elif k=='cash':
        for i in range(3):
            y=82-i*6;poly(d,[(12,y+11),(238,y-32),(287,y+37),(61,y+83)],['#678d77','#87b291','#a8c5a2'][i],w=4)
        poly(d,[(35,85),(226,51),(262,95),(68,134)],'#b3cfab','#618473',2)
        oval(d,148,91,29,21,'#8cac8d','#537a67',3)
        for x,y in [(55,92),(237,92)]:oval(d,x,y,6,5,'#c9d9b7','#738e77',2)
        poly(d,[(123,68),(157,62),(200,125),(162,134)],'#dfcb9e','#ab946a',3)
    elif k=='sensor':
        poly(d,[(23,102),(183,52),(274,107),(113,160)],'#335950')
        for j in range(7):
            ln(d,[(54+j*17,95-j*5),(66+j*17,110-j*5),(75+j*17,110-j*5)],'#baa06c',2)
        poly(d,[(90,105),(153,85),(190,107),(125,130)],'#263946')
        for j in range(10):ln(d,[(97+j*7,105-j*2),(101+j*7,110-j*2)],'#d9c5a2',2)
        for x,y in [(54,104),(171,66),(246,108),(111,144)]:oval(d,x,y,5,4,'#d0ac70','#796b51',2)
    elif k=='disk':
        poly(d,[(32,69),(72,47),(258,55),(267,76),(264,164),(225,187),(38,178)],'#879b9c')
        poly(d,[(35,78),(225,87),(258,67),(74,56)],'#c4d1c5')
        poly(d,[(37,83),(223,93),(223,178),(37,170)],'#476675')
        for a in range(3):rect(d,54,102+a*19,125,11,'#334d60',4,INK,2);oval(d,199,107+a*19,3,3,GOLD,INK,1)
    elif k=='share':
        for j in range(3):rect(d,21+j*2,44-j*4,250,147,'#c8b28a',1,'#836d50',2)
        rect(d,28,31,251,151,'#f7e8bc',1,INK,4);rect(d,39,42,229,129,None,1,'#a78751',2)
        for x in [48,246]:
            for y in [54,151]:oval(d,x,y,5,5,'#e6c783','#998454',1)
        txt(d,153,65,'Cổ phần',32);ln(d,[(72,91),(208,91)],'#9c8b6c',3);ln(d,[(72,105),(172,105)],'#b5a285',3)
        oval(d,212,133,20,20,'#d2a85b','#8a713e',3);oval(d,212,133,13,13,None,'#f4d68e',2)
        ln(d,[(63,146),(78,137),(85,147),(107,124),(102,143),(130,136)],'#58746a',3)
    elif k=='envelope':
        poly(d,[(26,47),(272,47),(272,184),(26,184)],'#e3be80',w=5)
        ln(d,[(27,48),(150,132),(271,48)],'#8b714c',5)
        ln(d,[(27,183),(110,110)],'#a08056',4);ln(d,[(272,183),(190,110)],'#a08056',4)
        oval(d,150,127,14,13,RED,'#894b3f',2)
    return im.resize((w,round(w*230/300)),Image.Resampling.LANCZOS)
def drawobj(im,k,x,y,w):
    obj=sprite(k,w);im.paste(obj,(round(x-obj.width/2),round(y-obj.height/2)),obj)
@lru_cache(None)
def actor_pic(role,g,h,flip):
    a=Image.open(CAST/f'{role}-{g}.png').convert('RGBA');a=ImageOps.mirror(a) if flip else a
    return a.resize((round(h*a.width/a.height),h),Image.Resampling.LANCZOS)
def actor(im,role,x,foot,h,g=.25,flip=False):
    a=actor_pic(role,round(max(0,min(1,g))*12),h,flip);im.paste(a,(int(x-a.width/2),int(foot-h)),a)
def block(d,x,y,w,h,top='#d5b48c',front='#a48063',side='#88684f',dep=20):
    poly(d,[(x,y),(x+dep,y-dep),(x+w+dep,y-dep),(x+w,y)],top)
    poly(d,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],front)
    poly(d,[(x+w,y),(x+w+dep,y-dep),(x+w+dep,y+h-dep),(x+w,y+h)],side)
def gauge(d,x,y,w,fill):
    rect(d,x,y,w,15,'#304e5a',6,INK,3)
    if fill>0:rect(d,x+4,y+4,max(1,(w-8)*fill),7,GOLD,2,GOLD,1)
def receipt(d,x,y,w,h,label,tag,fill=PAPER):
    poly(d,[(x,y),(x+w,y),(x+w,y+h)]+[(x+i*w/16,y+h-(i%2)*6) for i in range(15,-1,-1)],fill,w=3)
    for k in range(3):ln(d,[(x+21,y+h*(.37+k*.12)),(x+w*(.81-k*.09),y+h*(.37+k*.12))],'#b9ab8d',2)
    txt(d,x+w*.5,y+h*.19,label,round(min(34,w*.134)));txt(d,x+w*.5,y+h*.79,tag,round(min(31,w*.11)),'#486e64')
def warehouse(im,t):
    d=bg(im,'bay');block(d,223,536,721,45,'#c5ceba','#667981','#495e68',17)
    for j in range(16):oval(d,249+j*44,555,12,12,'#9daaaa','#344959',3)
    actor(im,'operator',326,548,243,.20+.54*ease(t,5.4,8.2))
    actor(im,'keeper',1061,565,279,.12+.72*ease(t,7.8,10),True)
    for j in range(3):
        u=ease(t,2.8+j*1.05,8.6+j*.9)
        drawobj(im,'box',495+j*111+205*u,493,128)
    if t>9.9:
        s=ease(t,9.9,11.2);receipt(d,766,113+68*(1-s),256,153,'Phiếu giao','Đã xuất kho')
    if t>15.45:
        d=bg(im,'street');actor(im,'keeper',790,592,262,.5+.34*ease(t,15.45,18))
        for j in range(3):drawobj(im,'box',913+j*82,515,104)
        actor(im,'buyer',457+52*ease(t,15.47,18.9),604,251,.13+.43*ease(t,17.5,20))
        txt(d,677,116,'Xuất kho ≠ khách đã mua',46,PAPER)
def calendar(d,x,y,w,h,title):
    block(d,x,y,w,h,'#f9ecd2','#f5e6c8','#b5a183',11);rect(d,x,y,w,53,'#556d70',2,INK,3)
    for k in range(4):
        xx=x+28+k*(w-56)/3;rect(d,xx-4,y-10,9,22,'#caba92',4,INK,2)
    txt(d,x+w/2,y+28,title,25,WHITE)
    for k in range(8):
        xx=x+24+(k%4)*(w-40)/4;yy=y+76+(k//4)*27
        rect(d,xx,yy,16,11,'#c8bd9e',1,'#c8bd9e',1)
def calendar_scene(im,t):
    d=bg(im,'paper');desk(d)
    if t<9.42:
        calendar(d,336,197,256,172,'Tuần này');calendar(d,846,197,266,172,'Tháng tới')
        u=ease(t,2.6,5.2); drawobj(im,'cash',640-196*u,469-52*sin(pi*u),205)
        v=ease(t,4.4,6.8);drawobj(im,'envelope',680+278*v,465-55*sin(pi*v),186)
        if t>6.87:stamp(d,976,543,'Chờ thu',145,RED)
        txt(d,716,118,'Trả trước, thu sau',54)
    else:
        d=bg(im,'blueprint')
        block(d,285,530,827,29,'#e0c899','#698088','#425961',22)
        x=465
        for j in range(3):drawobj(im,'sensor',x+j*117,500,130)
        u=ease(t,17,19.8);drawobj(im,'cash',869+128*u,408-28*sin(pi*u),189)
        v=ease(t,18.7,20.8);drawobj(im,'sensor',822-102*v,492-74*sin(pi*v),169)
        txt(d,712,151,'Mua linh kiện trước khi lắp máy',48,PAPER)
        actor(im,'operator',350,525,232,.25+.59*u)
def assembly(im,t):
    d=bg(im,'blueprint');desk(d)
    block(d,279,518,825,23,'#bdc5b7','#697e84','#3c5260',22)
    u=ease(t,.35,4.6);v=ease(t,4.3,8.9)
    drawobj(im,'sensor',445+136*u,440-sin(pi*u)*34,197)
    drawobj(im,'camera',735-91*v,392+65*v,270)
    drawobj(im,'cash',964+337*u,397-65*sin(pi*u),182)
    for j in range(3):oval(d,389+44*j,501,8,7,'#a4b7ab',INK,2)
    if t>6.26:
        gauge(d,368,235,606,.79-.51*ease(t,6.26,9.45));txt(d,670,179,'Vốn bị giữ trong lô hàng',43,PAPER)
    if t>15.42:
        d=bg(im,'paper');desk(d)
        receipt(d,395,194,320,248,'Dòng tiền','Chín tháng');u=ease(t,15.42,18)
        drawobj(im,'cash',723+235*u,446-99*sin(pi*u),270)
        txt(d,900,252,'Tiền ra ròng',45);txt(d,898,314,'52,5 triệu USD',46,RED)
def equity(im,t):
    d=bg(im,'paper');desk(d)
    drawobj(im,'share',444,359,310)
    u=ease(t,.5,5.8);v=ease(t,5,10)
    drawobj(im,'cash',694+197*u,295-36*sin(pi*u),245)
    drawobj(im,'share',695+203*v,472-45*sin(pi*v),243)
    txt(d,890,169,'1,14 USD',45,'#527665');txt(d,882,581,'0,1 cổ phần A',39)
    if t>10:
        for yy in [295,459]:
            ln(d,[(576,367),(626,367),(675,yy),(738,yy)],'#697f72',5)
        txt(d,638,109,'Hai phần, cùng một giao dịch',42)
    if t>12.92:
        d=bg(im,'blueprint');desk(d)
        actor(im,'buyer',380,578,307,.20+.54*ease(t,13.1,16.3))
        u=ease(t,13.0,16.3);v=ease(t,16.7,19.3)
        drawobj(im,'cash',904-299*u,358-40*sin(pi*u),248)
        drawobj(im,'share',923-182*v,462-60*sin(pi*v),228)
        txt(d,676,125,'Một phần nhận bằng tiền',46,PAPER)
        if t>16.7:txt(d,719,591,'Một phần tiếp tục nắm giữ',37,INK)
def sign(im,t):
    d=bg(im,'paper');desk(d)
    if t<10.60:
        actor(im,'keeper',365,575,305,.18+.56*ease(t,.5,5.6))
        actor(im,'buyer',1028,572,308,.13+.52*ease(t,3.3,6.9),True)
        block(d,446,474,440,27,'#ddbc87','#956d53','#805f51',19)
        receipt(d,495,305,298,156,'Phương án','05 / 2026')
        if t>6.98:ln(d,[(588,445),(731,445)],'#967f61',3)
    else:
        d=bg(im,'blueprint');desk(d)
        poly(d,[(369,143),(876,118),(988,489),(445,531)],'#dfc99c',w=5)
        poly(d,[(353,130),(856,106),(966,474),(428,513)],PAPER,w=4)
        txt(d,650,198,'Thỏa thuận sáp nhập',42)
        for j in range(4):ln(d,[(433+j*4,246+j*25),(814-j%2*85,227+j*25)],'#b5a386',3)
        sig=[(588,409),(611,390),(617,407),(647,372),(636,408),(666,393),(674,400),(721,382),(755,385)]
        u=ease(t,11.4,15.6);z=(len(sig)-1)*u;idx=min(int(z),len(sig)-2);a,b=sig[idx:idx+2];cp=(m(a[0],b[0],z-idx),m(a[1],b[1],z-idx))
        ln(d,sig[:idx+1]+[cp],'#327261',5)
        if u<1:ln(d,[cp,(cp[0]+66,cp[1]-97)],INK,12);ln(d,[(cp[0]+11,cp[1]-16),(cp[0]+63,cp[1]-94)],GOLD,6)
        if t>16.47:stamp(d,824,430-17*(1-ease(t,16.47,17.2)),'06 / 11',128,RED)
        txt(d,729,602,'Đã ký · còn chờ biểu quyết',39,PAPER)
def ballot(im,t):
    d=bg(im,'blueprint')
    if t<11.32:
        drawobj(im,'camera',467,384,365)
        for j in range(10):
            u=ease(t,1+j*.22,2.7+j*.22);x=679+(j%5)*69;y=331+(j//5)*65-45*(1-u)
            rect(d,x,y,54,43,GOLD if j<9 else MINT,4,INK,4)
            ln(d,[(x+11,y+13),(x+40,y+13)],'#9c8060',3);ln(d,[(x+11,y+26),(x+27,y+26)],'#9c8060',2)
        txt(d,820,492,'≈ 90% bên mua',43,GOLD);txt(d,700,165,'Nếu thương vụ hoàn tất',52,PAPER)
    else:
        d=bg(im,'paper');desk(d)
        block(d,669,321,297,189,'#bfc5b7','#7f9a95','#5d7979',34)
        ln(d,[(726,312),(924,312)],INK,7)
        block(d,714,358,195,97,'#d1ccb0','#f4e5bf','#afb59c',4)
        txt(d,811,405,'Biểu quyết',30)
        u=ease(t,11.32,15.4);x=703+109*u;y=130+62*u
        poly(d,[(x-85,y-38),(x+63,y-53),(x+85,y+62),(x-67,y+77)],PAPER,w=4)
        ln(d,[(x-39,y-6),(x+30,y-13)],'#ab9e7f',3);rect(d,x-38,y+20,24,24,None,2,INK,3)
        drawobj(im,'share',473,427,215)
        if t>17.63:stamp(d,481,501,'Đã ký',134,'#45786c')
        txt(d,698,598,'25 / 11 / 2026  ·  Chưa hoàn tất',38,INK)
        if t>21.19:
            u=ease(t,21.19,22.85);ln(d,[(775,257),(775+91*u,247)],RED,3)
            txt(d,824,134,'Chưa có kết quả',33,RED)
def composition(im,t):
    if t<4.33:
        d=bg(im,'paper');desk(d)
        u=ease(t,.1,2.5)
        poly(d,[(411,229),(641,196),(739,227),(739,475),(646,442),(420,478)],'#c8ae7f')
        poly(d,[(739,227),(1007,190),(1026,438),(739,475)],PAPER)
        poly(d,[(m(738,423,u),m(226,229,u)),(739,226),(739,475),(m(738,432,u),m(475,481,u))],'#ecdbb5')
        txt(d,868,276,'2025',62);txt(d,865,373,'Trang 50',32)
        for j in range(4):ln(d,[(766,399+j*10),(965-(j%2)*61,376+j*10)],'#ab9f81',2)
        return
    d=bg(im,'blueprint');desk(d)
    txt(d,704,137,'Cứ sáu đồng doanh thu…',50,PAPER)
    block(d,258,461,875,21,'#b8c7b4','#58707b','#476070',11)
    for j in range(6):
        xx=327+j*142;u=ease(t,14.06+j*.30,15.45+j*.30)
        y=400+21*(1-u)-46*sin(pi*u)
        drawobj(im,'camera' if j<5 else 'disk',xx,y,139)
    yy=477;v=ease(t,16.4,17.8)
    ln(d,[(297,yy-13),(297,yy),(297+611*v,yy)],GOLD,4)
    if v>.97:ln(d,[(908,yy),(908,yy-13)],GOLD,4);txt(d,610,518,'Khoảng năm đồng phần cứng',34,PAPER)
    if t>18.1:drawobj(im,'box',1042,590-18*ease(t,18.1,20),133)
def revenue(im,t):
    d=bg(im,'blueprint')
    # Two same-scale graduated brass rules: sliding stop marks the missing span.
    txt(d,725,128,'Phần giảm sau một năm',49,PAPER)
    for y,w,yr,tone in [(319,669,'2024','#d6ad6a'),(456,544,'2025','#8eb8a7')]:
        txt(d,291,y+22,yr,33,PAPER)
        block(d,380,y,w,46,tone,tone,'#776b54',7)
        for j in range(0,w-3,18):
            ln(d,[(384+j,y+1),(384+j,y+(17 if j%90==0 else 9))],INK,2)
    pos=m(1051,925,ease(t,10.6,13.4));ln(d,[(pos,291),(pos,506)],RED,6)
    txt(d,984,571,'≈ 150 triệu USD',38,GOLD)
    if t>17.48:
        d=bg(im,'blueprint');u=ease(t,17.48,21.6)
        txt(d,723,126,'Cùng một thước doanh thu',46,PAPER)
        x=370;y=402;k=.81;hw=(694.512+(545.267-694.512)*u)*k;svc=(106.961+(106.275-106.961)*u)*k
        block(d,x,y,hw,55,'#e3c78a','#cba56a','#a1845e',9)
        block(d,x+hw,y,svc,55,'#b9d4c0','#8bb6ab','#688e85',9)
        drawobj(im,'camera',x+hw*.5,310,169)
        drawobj(im,'disk',x+hw+svc*.5,313,141)
        txt(d,700,538,'2024',35,PAPER);ln(d,[(761,536),(806,536)],GOLD,3)
        if u>.5:txt(d,869,538,'2025',35,GOLD)
def balance(im,t):
    d=bg(im,'paper');desk(d)
    calendar(d,351,220,234,180,'30 / 09 / 2026')
    drawobj(im,'cash',841,383,408)
    if t>5:txt(d,860,254,'33,5 triệu USD',46,'#427065')
    u=ease(t,6.56,10.4)
    if t>6.56:
        receipt(d,655+142*u,434+33*u,225,118,'Chín tháng','Đã tính')
    if t>10.73:
        d=bg(im,'blueprint');x0=315;y=393
        ln(d,[(x0,y),(1118,y)],'#a9babe',6)
        for j in range(15):
            ln(d,[(x0+j*54,y-8),(x0+j*54,y+13)],'#9aafb6',3)
        for j,(xx,cap,c) in enumerate([(417,'Hẹn thu',MINT),(745,'Trả nợ',GOLD),(967,'Thanh toán','#d7806a')]):
            v=ease(t,11.1+j*1.45,12.9+j*1.45)
            if v>0:
                yy=365-121*v;ln(d,[(xx,y-3),(xx,yy)],c,5);oval(d,xx,y,10,10,c,INK,3);txt(d,xx,yy-26,cap,34,c)
        txt(d,698,536,'Các hạn không cách đều nhau',42,PAPER)
        if t>18:
            v=ease(t,18,20.4);xx=417+328*v;poly(d,[(xx-12,y+39),(xx,y+20),(xx+12,y+39)],GOLD,INK,2)
def draw(im,scene,f,n):
    i=int(scene['id'][1:]); t=f/30
    {19:composition,20:revenue,21:warehouse,22:calendar_scene,23:assembly,24:balance,25:sign,26:equity,27:ballot}[i](im,t)

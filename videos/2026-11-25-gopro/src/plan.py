from film import *
def make():
    scenes=read('timeline.json'); beats=read('src/beats.json')
    media={s['id']:s for s in read('media/footage.json')}
    for s,b in zip(scenes,beats):
        s.update(n=round((s['end']-s['start'])*30),shots=[],pages=[],switch=b['lines'][len(b['lines'])//2]['start']-s['start'])
    def at(i,term):
        s=beats[i-1];l=next((l for l in s['lines'] if term.lower() in l['text'].lower()),None)
        if l is None:raise ValueError((i,term))
        return round((l['start']-s['start'])*30)
    # Source windows are distinct. A common scale fills exactly one fifth of the film;
    # limits end on the relevant clause, independently of the eventual film length.
    slots=[
      (3,0,'bike-line','turn',6.6),(3,at(3,'Hai tay'),'bike-hands','hands',11.0),
      (4,0,'reef-approach','water',17),(5,0,'board-spray','kite',10),
      (7,0,'reef-close','water',6.8),(11,0,'aerial-rise','lift',9.3),
      (14,0,'aerial-travel','lift',14),(16,0,'bike-ridge','turn',11),
      (16,at(16,'Xuống nước'),'reef-follow','water',11),(17,0,'bike-ridge','share',7),
      (28,0,'bike-line','turn',7),(5,at(5,'Một người mê'),'board-turn','share',8),
    ]
    cap=[]; consumed={}
    for i,start,k,e,maxsec in slots:
        stop=min([b for j,b,*_ in slots if j==i and b>start]+[scenes[i-1]['n']])
        used=consumed.get(k,0)
        c=min(round(maxsec*30),stop-start,int((media[k]['end']-media[k]['start'])*30)-used)
        assert c>0;cap.append(c);consumed[k]=used+c
    total=sum(s['n'] for s in scenes);assert total%5==0; target=total//5
    assert sum(cap)>=target,(sum(cap)/30,target/30)
    ns=[int(c*target/sum(cap)) for c in cap]
    for j in sorted(range(len(cap)),key=lambda j:cap[j]*target/sum(cap)-ns[j],reverse=True)[:target-sum(ns)]:ns[j]+=1
    consumed={}
    for (i,a,k,e,_),n in zip(slots,ns):
        m=media[k];off=consumed.get(k,0);consumed[k]=off+n
        prev=scenes[i-1]['shots']
        if prev and 0<a-prev[-1]['at']-prev[-1]['n']<6:a=prev[-1]['at']+prev[-1]['n']
        if k=='aerial-travel':e='coast'
        scenes[i-1]['shots'].append(dict(at=a,n=n,sourceAt=m['start']+off/30+(.7 if k=='aerial-rise' else 0),file=m['file'],id=k,action=m['action'],corner=m['placement'].split(',')[0].replace(' ','-'),effect=e,url=m['url']))
    def page(i,term,sec,*args):
        s=scenes[i-1];a=at(i,term);s['pages'].append(dict(at=a,n=min(round(sec*30),s['n']-a),args=args))
        evidence_base(*args)
    fy='GoPro · 10-K/A 2025 · tr. 50'
    page(10,'Doanh thu cả năm',5.6,'ar15',41,'1,619,971','Doanh thu','Cả năm 2015','GoPro · 10-K 2015 · tr. 35','1,62 tỷ USD','Trang gốc: nghìn USD')
    page(12,'Tháng 11',4.4,'karma-recall',1,'2500','Thu hồi Karma','Tháng 11 / 2016','GoPro · 08/11/2016 · tr. 1','≈ 2.500 máy','Chương trình hoàn tiền')
    page(19,'dòng thuê bao',5,'fy25-amended',50,'106,275','Thuê bao và dịch vụ','Cả năm 2025',fy,'106,3 triệu USD','Trang gốc: nghìn USD')
    page(19,'Kéo mắt',4.5,'fy25-amended',50,'545,267','Phần cứng','Cả năm 2025',fy,'545,3 triệu USD','Trang gốc: nghìn USD')
    page(20,'dòng tổng',5.5,'fy25-amended',50,'651,542','Tổng doanh thu','Cả năm 2025',fy,'651,5 triệu USD','Trang gốc: nghìn USD')
    page(21,'xuất đi',5,'fy25-amended',50,'1,826','Máy xuất đi','Cả năm 2025',fy,'1,826 triệu máy','Trang gốc: nghìn máy')
    page(23,'Trang 11',5,'q3-26',13,'$52.5 million','Tiền dùng ròng','Hoạt động kinh doanh · 9T/2026','GoPro · 10-Q quý III/2026 · tr. 11','52,5 triệu USD','Dòng tiền trong kỳ')
    page(24,'cuối tháng 9',5,'q3-26',13,'$33.5 million','Tiền và tương đương','Tại 30/09/2026','GoPro · 10-Q quý III/2026 · tr. 11','33,5 triệu USD','Số dư tại ngày báo cáo')
    page(26,'mỗi cổ phần',5.5,'proxy-nov23',3,'$1.14','Phần tiền mặt','Cho mỗi cổ phần đủ điều kiện','GoPro · Hồ sơ sơ bộ 23/11 · tr. ii','1,14 USD','Còn có phần bằng cổ phiếu')
    page(9,'Kết quả quý tư',7.2,'fy15',1,'$21 million','Bảo vệ giá','HERO4 Session · quý IV/2015','GoPro · KQKD 2015 · tr. 1','21 triệu USD','Khoản giảm doanh thu')
    page(10,'Nhưng riêng quý',4.4,'fy15',1,'31.1','Doanh thu quý IV','2015 so với cùng kỳ 2014','GoPro · KQKD 2015 · tr. 1','Giảm 31,1%','Không phải mức giảm của cả năm')
    scenes[9]['pages'][0]['n']=scenes[9]['pages'][1]['at']-scenes[9]['pages'][0]['at']
    page(20,'dòng tổng',5,'fy25-amended',50,'801,473','Tổng doanh thu','Cả năm 2024',fy,'801,5 triệu USD','Trang gốc: nghìn USD')
    scenes[19]['pages'][0]['at']=150
    page(26,'mỗi cổ phần',4.1,'proxy-nov23',3,'0.1 of a','Phần cổ phiếu','Cho mỗi cổ phần đủ điều kiện','GoPro · Hồ sơ sơ bộ 23/11 · tr. ii','0,1 cổ phần A','Nếu giao dịch hoàn tất')
    scenes[25]['pages'][-1]['at']=165
    page(27,'Theo cấu trúc',5.4,'proxy-nov23',5,'90%','Quyền sở hữu dự kiến','Bên mua · nếu hoàn tất','GoPro · Hồ sơ sơ bộ 23/11 · tr. iv','Khoảng 90%','Cổ phần loại A sau sáp nhập')
    scenes[1]['photo']={'at':0,'n':93,'file':'media/film-hero-display.jpg'}
    save('plan.json',scenes);print(total,target,sum(ns),flush=True)
if __name__=='__main__':make()

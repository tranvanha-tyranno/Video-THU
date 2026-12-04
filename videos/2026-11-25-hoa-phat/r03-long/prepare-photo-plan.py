"""Resolve editorial candidates on issuer pages. Inspect headers, do not fetch image bytes."""
import json
from pathlib import Path
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
PAGES = [
    'du-an-dung-quat-2-du-kien-hoan-thanh-hang-muc-dau-tien-vao-cuoi-2024',
    'hanh-trinh-toi-cot-moc-3-trieu-tan-hrc-cua-thep-hoa-phat-dung-quat',
    'sau-9-thang-hoa-phat-dat-23-746-ty-dong-loi-nhuan-sau-thue-vuot-8-ke-hoach-nam',
]
# Times are half-open editorial windows, not yet fitted to recorded takes.
ROWS = [
    (18,8,0,'d40ba1a1','Trong chuyến thăm Dung Quất năm 2024, nhà đầu tư đứng ở điểm quan sát để nhìn toàn khu liên hợp.','điểm nhìn toàn khu'),
    (49,10,0,'z529011','Đoàn dừng ở cảng chuyên dùng Hòa Phát Dung Quất. Bức ảnh ghi lại điểm dừng của chuyến đi, không phải một lô hàng đang giao.','đoàn tại cảng chuyên dùng'),
    (106,10,2,'hrc-anh-6t','Đây là ảnh Hòa Phát dùng khi công bố kết quả chín tháng, ở phần nói về thép cuộn cán nóng.','ảnh sản phẩm đi kèm kết quả 9T2026'),
    (145,8,0,'3f5ed5c6','Ở nhà máy cán QSP, đoàn tham quan được nhìn tận nơi thiết bị của Hòa Phát Dung Quất.','đoàn tại nhà máy cán QSP'),
    (170,9,0,'eb1b28e2','Điểm dừng tiếp theo là dây chuyền sản xuất thép cuộn cán nóng. Từ đây mới ra thứ mình đang theo dấu: cuộn thép.','đoàn bên dây chuyền HRC'),
    (197,9,1,'picture3.png','Trong tư liệu về buổi chạy dây chuyền năm 2020, Hòa Phát ghi lại mốc ra tấm phôi đầu tiên. Phôi tấm đi trước cuộn thành phẩm.','tư liệu mốc phôi tấm'),
    (225,10,1,'picture4.png','Cũng trong ngày đó, Hòa Phát Dung Quất ghi nhận cuộn thép cán nóng đầu tiên. Hai mốc sản xuất này không phải hai lần bán hàng.','tư liệu mốc cuộn đầu'),
    (277,11,0,'53a1377f','Trở lại chuyến thăm năm 2024. Các nhà đầu tư trao đổi với kỹ sư Hòa Phát về dây chuyền. Ảnh không nói hợp đồng kế tiếp bán với giá nào.','trao đổi với kỹ sư'),
    (335,10,1,'picture11.png','Trong tư liệu tháng mười hai năm 2021, Thép Hòa Phát Dung Quất ghi lại dấu mốc sản xuất HRC cùng những người có mặt.','mốc HRC lịch sử, không phải số kỳ 2026'),
    (389,11,0,'0d9da85d','Tại buổi gặp của Hòa Phát, nhà đầu tư đặt câu hỏi trực tiếp. Mình không gán cho người trong ảnh một dự báo hay quyết định mua bán cụ thể.','nhà đầu tư trao đổi'),
    (460,11,0,'77a9e8a3','Đây là đoàn tham quan chụp hình bên cuộn HRC đầu tiên của Hòa Phát. Một dấu mốc sản xuất có thể nhìn thấy; giá trị các cuộn chưa làm ra thì phải ước tính.','đoàn bên cuộn HRC đầu tiên'),
    (540,10,0,'123456.png','Kết thúc chuyến thăm, đoàn nhà đầu tư chụp ảnh cùng ban lãnh đạo Hòa Phát. Mình biết họ đã gặp nhau, không biết ai mua hay bán HPG sau đó.','ảnh lưu niệm cùng ban lãnh đạo'),
]

def main():
    sess=requests.Session()
    pages=[]
    for slug in PAGES:
        url='https://www.hoaphat.com.vn/tin-tuc/'+slug+'.html'
        res=sess.get(url,timeout=25);res.raise_for_status()
        pages.append((url,BeautifulSoup(res.content,'html.parser')))
    shots=[]
    for i,(sec,dur,page,key,line,subject) in enumerate(ROWS,1):
        article,soup=pages[page]
        img=next(x for x in soup.select('img[src]') if Path(urlparse(x['src']).path).name.startswith(key))
        url=img['src'];assert urlparse(url).hostname=='file.hoaphat.com.vn'
        head=sess.head(url,allow_redirects=True,timeout=20)
        size=int(head.headers.get('Content-Length',0)) or None
        if not size:
            with sess.get(url,headers={'Range':'bytes=0-0'},stream=True,timeout=20) as h:
                if h.status_code==206:size=int(h.headers['Content-Range'].split('/')[-1])
                elif h.ok:size=int(h.headers.get('Content-Length',0)) or None
        shots.append(dict(id=f'P{i:02}',startFrame=sec*30,endFrame=(sec+dur)*30,seconds=dur,subject=subject,line=line,article=article,url=url,bytesAdvertised=size,status='candidate: verify pixels, logo and reuse rights before final'))
    frames=585*30; photo=sum(s['endFrame']-s['startFrame'] for s in shots)
    assert photo*5==frames and frames<600*30
    assert all(a['endFrame']<=b['startFrame'] for a,b in zip(shots,shots[1:]))
    assert len({s['url'] for s in shots})==len(shots)
    plan=dict(status='target only; not an exported film',fps=30,totalFrames=frames,photoFrames=photo,photoSeconds=photo/30,shots=shots)
    (HERE/'photo-plan.json').write_text(json.dumps(plan,indent=2,ensure_ascii=False),encoding='utf8')
    print(len(shots),photo,frames,[s['bytesAdvertised'] for s in shots])
if __name__=='__main__': main()

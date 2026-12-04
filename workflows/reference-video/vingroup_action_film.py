"""r08: explicit action shots, fixed exact audio, horizontal output only."""
import json,hashlib,math,shutil,re
from pathlib import Path
import vingroup_ova6 as old
ROOT=old.ROOT;BASE=ROOT/'videos/2026-11-23-vingroup-75-ty';B=BASE/'r08-action-film';PUB=ROOT/'workflows/reference-video/cinematic/public/vingroup-action-film'
# Phrase -> next shot. Every action has a before/operation/after, no generic entrance/hold.
SHOTS={
 's01':[('', 'city','VINGROUP ·75,8 TỶ/NGÀY?'),('Có phải','daily','Ngày nào cũng chuyển?'),('Nhưng khoan','split-cost','Lãi vay + phí phát hành'),('Chi phí đã ghi','two-ledgers','Trên sổ khác tiền thực trả'),('Vậy tiền','funding','Tiền trả nợ từ đâu?')],
 's02':[('','city','CÚ ĐÈN'),('Hôm nay','open-report','Mở đúng báo cáo'),('cho nửa đầu','period','6T2025 · hợp nhất soát xét'),('Mình sẽ','inspect','Chỉ đúng dòng số'),('Đây là chia sẻ','scope','Chia sẻ cách đọc · không phải khuyên đầu tư')],
 's03':[('','report','Trang10 · chi phí lãi vay và phí phát hành'),('Quy ra tỷ','cost-total','13.716,558 tỷ · cả kỳ'),('Đó là tổng','period','CẢ NỬA NĂM'),('không phải một hóa đơn','daily','Không phải hóa đơn mỗi sáng')],
 's04':[('','calendar','181 NGÀY'),('Lấy tổng','divide','Chia đều để hình dung quy mô'),('Con số nghe','cost-total','≈75,8 TỶ / NGÀY'),('Nhưng phép chia','calendar-pay','Lịch trả phụ thuộc ngày hẹn')],
 's05':[('','split-cost','Tổng gồm lãi + phí'),('Ở thuyết minh','report','TM32 · trang80'),('Vì vậy','split-cost','Không gọi toàn bộ là lãi riêng')],
 's06':[('','open-report','Trang12 · báo cáo dòng tiền'),('Dòng tiền lãi','report','TIỀN LÃI VAY ĐÃ TRẢ'),('Đây là tiền','pay','≈12.085 tỷ · tiền đã ra'),('Nó khác','two-ledgers','Chi phí và tiền trả khác thời điểm')],
 's07':[('','accrual-start','Ví dụ: cùng khoản lãi'),('Cuối tháng Sáu','ledger','THÁNG SÁU · GHI CHI PHÍ'),('Đến tháng Bảy','pay','THÁNG BẢY · CHUYỂN TIỀN'),('Vậy chi phí','two-ledgers','Ghi trước → trả sau'),('Ví dụ này','scope','Ví dụ lệch ngày · không đối chiếu toàn bộ chênh lệch')],
 's08':[('','profit-question','Còn lợi nhuận không?'),('Quay lại trang','report','Trang10 · lợi nhuận sau thuế'),('Tiền lãi vay','profit-close','Chi phí lãi đã được tính'),('Mình không trừ','no-double','Không trừ lãi lần hai')],
 's09':[('','report','Trang10 · nguồn lợi nhuận'),('Dòng lợi nhuận khác','report-other','Lợi nhuận khác bù phần âm'),('Sau thuế','profit-close','Sau thuế, kết quả vẫn dương'),('Đây là số hợp nhất','group','CẢ NHÓM CÔNG TY'),('không phải riêng','group','Không suy thành riêng lỗ bán ô tô')],
 's10':[('','report','TM34 · trang81'),('Báo cáo giải thích','report-note','ĐỌC NGUYÊN CHÚ THÍCH'),('Khoản này khác','sales-support','Khác tiền khách mua xe')],
 's11':[('','ledger','THU NHẬP ĐƯỢC GHI NHẬN'),('Nhưng chỉ dòng ấy','cash-probe','Chưa biết tiền đã nhận lúc nào'),('còn lại bao nhiêu','cash-probe','Chưa biết còn lại hoặc đã dùng'),('Đó là lý do','open-report','Mở tiếp dòng tiền'),('Lợi nhuận và','two-ledgers','Lợi nhuận khác tiền sẵn có')],
 's12':[('','handover','Căn hộ bàn giao · cảnh minh họa'),('nhưng khách','customer-delay','KHÁCH HẸN TRẢ SAU'),('Cùng lúc','due','HÓA ĐƠN ĐẾN HẠN'),('Trên sổ','cash-gap','Trên sổ có lãi, tiền chưa đủ'),('Mấu chốt','dates','HAI NGÀY HẸN KHÁC NHAU')],
 's13':[('','open-report','Tiền kinh doanh trong kỳ?'),('Ở trang mười hai','report','Trang12 · tiền kinh doanh thuần'),('Số này đã trừ','cfo-net','ĐÃ TRỪ LÃI VÀ THUẾ'),('Đừng lấy','no-double','Không trừ tiền lãi thêm lần nữa')],
 's14':[('','cash-probe','Tiền dương chưa phải bán hàng lời từng ấy'),('Cũng ở trang','report','Trang12 · tăng các khoản phải trả'),('Khoản này đã nằm','included','Đã nằm trong tổng dòng tiền'),('Chưa thể','due-neutral','Chưa thể kết luận trả chậm')],
 's15':[('','construction','MỘT CÔNG TRÌNH'),('Người mua','receive','NGƯỜI MUA CHUYỂN TRƯỚC'),('Vật tư đã tới','materials','NHẬN VẬT TƯ · HÓA ĐƠN KỲ SAU'),('Hôm nay','balance-rise','Tài khoản có thể đầy hơn'),('Song nhà','build-due','VẪN PHẢI GIAO NHÀ, TRẢ HÓA ĐƠN'),('Tiền còn đó','obligations','TIỀN CÒN · NGHĨA VỤ CÒN'),('Đây là mô hình','construction-model','Mô hình minh họa · không phải mọi khoản phải trả')],
 's16':[('','open-report','TIỀN ĐẦU TƯ'),('Vẫn ở trang','report','Trang12 · tiền đầu tư thuần'),('Trong đó','investment','NHIỀU HOẠT ĐỘNG ĐẦU TƯ'),('Vì thế','cash-gap','Dòng tiền kinh doanh có thể chưa đủ bù'),('Mình cần','funding','Cần xem thêm tiền huy động')],
 's17':[('','report','Trang13 · thu từ đi vay'),('Cùng kỳ','report-other','Trả nợ gốc vay trong cùng kỳ'),('Cần nhìn','loan-both','XEM CẢ HAI CHIỀU'),('Chỉ nhìn','cash-probe','Một số dư chưa đủ giải thích')],
 's18':[('','contract','MỘT KHOẢN VAY MỚI'),('Nó thêm tiền','borrow','TIỀN VÀO HÔM NAY'),('đồng thời','new-debt','NGHĨA VỤ TRẢ SAU'),('Khoản vay có thể','bridge-time','NỐI KHOẢNG CHỜ TIỀN'),('Nhưng không vì','obligations','Tiền tăng, nghĩa vụ vẫn còn'),('Báo cáo tổng hợp','scope','Chưa truy vết khoản vay vào từng dự án')],
 's19':[('','report','Trang13 · tiền đầu và cuối kỳ'),('Kinh doanh bổ sung','waterfall','THEO ĐƯỜNG ĐI CỦA TIỀN'),('Cuối kỳ','report-other','TIỀN CUỐI KỲ'),('Phải nhìn','waterfall','CẢ ĐƯỜNG ĐI, KHÔNG CHỌN MỘT SỐ')],
 's20':[('','construction-model','TRỞ LẠI CÔNG TRÌNH'),('Một lịch','dates','NGÀY THU VÀ NGÀY TRẢ'),('Nếu tiền','delay','NGÀY THU LÙI, HẠN TRẢ GIỮ NGUYÊN'),('doanh nghiệp phải','reserve','DÙNG TIỀN DỰ TRỮ / NGUỒN KHÁC'),('Một tòa nhà','asset-not-cash','TÀI SẢN KHÔNG TỰ TRẢ HÓA ĐƠN')],
 's21':[('','rollover','VAY MỚI TRẢ CŨ?'),('Chưa thể','contract','CẦN XEM ĐIỀU KIỆN'),('Tái cấp vốn','bridge-time','DỰ ÁN CÓ THÊM THỜI GIAN'),('Điều cần theo dõi','loan-conditions','GIÁ VỐN · KHẢ NĂNG VAY · NGÀY THU'),('Các điều kiện','reserve','ĐIỀU KIỆN XẤU ĐI, ĐỆM MỎNG ĐI')],
 's22':[('','period','NỬA ĐẦU NĂM2025'),('Đừng lấy','calendar-pay','Kỳ cũ không phải hóa đơn hôm nay'),('Khi có','open-report','BÁO CÁO MỚI: ĐỌC LẠI KỲ VÀ TÊN DÒNG')],
 's23':[('','funding','TIỀN Ở ĐÂU?'),('Trong kỳ này','funding','KINH DOANH VÀ TÀI CHÍNH BỔ SUNG'),('đồng thời','investment','ĐẦU TƯ, TRẢ GỐC LẤY TIỀN RA'),('Báo cáo chưa','scope','Chưa truy vết từng đồng trả nợ'),('Còn bảy','divide','75,8 TỶ/NGÀY LÀ BÌNH QUÂN CHI PHÍ'),('Khi gặp','recap-cost','CHI PHÍ HAY TIỀN ĐÃ TRẢ?'),('Tiền đến từ đâu','recap-source','TIỀN ĐẾN TỪ ĐÂU?'),('Và có','recap-time','CÓ VỀ KỊP NGÀY PHẢI TRẢ?')],
 's24':[('','outro-report','BẠN MUỐN MỞ TIẾP TRANG NÀO?'),('Kể mình','comment','BÌNH LUẬN CÂU HỎI CỦA BẠN'),('Bạn có thể','outro-journey','CÙNG ĐỌC CÂU CHUYỆN KHÁC'),('Đèn mình','outro-lamp','ĐÈN MÌNH VẪN ĐỂ SÁNG Ở ĐÂY')]
}
def build():
 p=json.loads((BASE/'r07-directed/timeline.json').read_text(encoding='utf-8'));rows=[]
 for s in p['scenes']:
  words=[old.normalize(x) for x in s['text'].split()]
  def at(phrase):
   if not phrase:return 0.
   q=[old.normalize(x) for x in phrase.split()];idx=next((i for i in range(len(words)) if words[i:i+len(q)]==q),None)
   if idx is None:raise ValueError((s['id'],phrase))
   return round(s['wordTimes'][idx]*30)/30
  shots=[dict(start=at(phrase),mode=mode,label=label,phrase=phrase) for phrase,mode,label in SHOTS[s['id']]]
  for i,shot in enumerate(shots):
   shot['end']=shots[i+1]['start'] if i+1<len(shots) else s['duration'];shot['duration']=shot['end']-shot['start'];shot['id']=s['id']+f'-{i+1:02}'
   assert shot['duration']>.2,(s['id'],shot)
   rows.append(dict(scene=s['id'],**shot))
  s['shots']=shots
 p['revision']='r08-action-film';p['aspect']='16:9';p['width']=1920;p['height']=1080
 old.save(B/'timeline.json',p);old.save(PUB/'timeline.json',p);old.save(B/'shot-manifest.json',rows)
 # Prepare original report with enough surrounding row context, no header logos/seals.
 import fitz
 from PIL import Image
 d=fitz.open(BASE/'research/6M2025-reviewed.pdf')
 for page in [13,15,16,83,84]:
  pix=d[page-1].get_pixmap(matrix=fitz.Matrix(3,3));im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples);im.crop((int(75*3),int(102*3),int(536*3),int((445 if page==16 else 788 if page in [13,15] else 395 if page==84 else 292)*3))).save(PUB/'evidence'/f'context-{page}.png')
 receipt={'previousMixSHA256':old.sha(BASE/'r07-directed/audio/final-mix.wav'),'newMixSHA256':old.sha(B/'audio/final-mix.wav'),'narrationRegenerated':False,'timeStretch':False,'durationFrames':p['durationFrames'],'aspect':'16:9','shots':len(rows),'meanShotSeconds':sum(x['duration'] for x in rows)/len(rows),'maxShotSeconds':max(x['duration'] for x in rows),'scope':'Shot count/duration is a planning check, NOT proof of anti-slide quality.'}
 assert receipt['newMixSHA256']==receipt['previousMixSHA256'];old.save(B/'review/input-lock.json',receipt);print(receipt)
if __name__=='__main__':build()

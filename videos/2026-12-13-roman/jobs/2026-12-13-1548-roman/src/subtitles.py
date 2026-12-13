from pathlib import Path
import json, re
B=Path(__file__).resolve().parents[1]
items=json.loads((B/'timeline.json').read_text('utf8'))
# Phrase boundaries from the selected voice takes. Preserve the wording exactly.
phrases=[
[(.03,'Vì sao NASA lại muốn|“tắt” một ngôi sao?')],
[(2.67,'Bạn thử tìm con đom đóm'),(3.95,'ngay cạnh đèn pha ô tô xem.')],
[(5.61,'Đèn bật lên,|bạn còn thấy nó không?')],
[(7.64,'Che đúng chỗ chói nhất,'),(8.89,'đốm sáng nhỏ lại hiện ra.')],
[(10.55,'Chụp một hành tinh|cạnh ngôi sao của nó'),(12.25,'cũng khó như vậy.')],
[(13.70,'Bạn thấy khối bọc bạc này chứ?'),(15.36,'Đó là bộ che sáng|của kính thiên văn Roman.')],
[(17.82,'Các kỹ sư đang đưa nó|vào khung đỡ.')],
[(20.00,'Bên trong, những tấm chắn nhỏ|chặn phần lớn ánh sao.')],
[(22.99,'Nhưng ánh sáng vẫn có thể|vòng qua mép tấm chắn,'),(25.19,'tạo ra những đốm chói.')],
[(26.91,'Đó là lúc hai chiếc gương|đặc biệt vào cuộc.')],
[(29.29,'Hàng nghìn chốt tí hon|đẩy nhẹ mặt gương,'),(31.20,'làm nó cong đi từng chút một.')],
[(33.24,'Nhờ vậy, các sóng ánh sáng|lọt qua'),(34.82,'có thể triệt tiêu nhau'),(36.18,'ngay tại vùng cần quan sát.')],
[(38.04,'Đây là ảnh sao Beta Carinae'),(39.46,'mà NASA vừa công bố'),(40.94,'hôm mùng bảy tháng mười hai.')],
[(42.34,'Theo NASA, ánh sao còn lọt qua'),(44.31,'chỉ chiếm chưa tới|một phần triệu.')],
[(46.01,'Khoan. Thế hành tinh đâu?')],
[(47.84,'Quanh ngôi sao này, vẫn chưa có|hành tinh nào được xác nhận.')],
[(50.82,'NASA chọn ngôi sao sáng này'),(52.37,'để thử bộ che nhanh hơn.')],
[(54.20,'Còn khi ngắm một hệ sao khác,'),(55.79,'đốm sáng nhỏ như|con đom đóm lúc đầu'),(57.92,'có thể là cả một hành tinh.')]]
assert len(items)==len(phrases)
sub=[]
for item,parts in zip(items,phrases):
 assert item['text']==' '.join(s.replace('|',' ')for _,s in parts),item['id']
 for i,(t,txt) in enumerate(parts):
  end=parts[i+1][0] if i+1<len(parts) else min(item['end']/30-.04,item['vend']+.25)
  assert end-t>=.94 and len(txt.split('|'))<=2 and max(map(len,txt.split('|')))<=33,(txt,t,end)
  sub.append({'text':txt.replace('|','\n'),'startMs':round(t*1000),'endMs':round(end*1000),'timestampMs':None,'confidence':None})
for a,b in zip(sub,sub[1:]): assert a['endMs']<=b['startMs']
def stamp(ms):return f'00:{ms//60000:02d}:{(ms%60000)//1000:02d},{ms%1000:03d}'
(B/'src/captions.json').write_text(json.dumps(sub,ensure_ascii=False,indent=2),'utf8');p=B/'exports/Roman-Tat-mot-ngoi-sao-9x18.srt';p.write_text('\n'.join(f"{i+1}\n{stamp(s['startMs'])} --> {stamp(s['endMs'])}\n{s['text']}\n"for i,s in enumerate(sub)),'utf8');print(len(sub),'cues',p.stat().st_size,'bytes');print('SRT last',p.read_text('utf8').splitlines()[-1])


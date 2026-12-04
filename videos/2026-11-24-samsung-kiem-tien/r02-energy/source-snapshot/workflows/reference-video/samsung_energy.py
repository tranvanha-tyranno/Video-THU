"""Isolated r02 production. Never overwrite the rejected original Samsung film."""
import argparse,json,shutil,math,hashlib,re
from pathlib import Path
import samsung_production as base
from samsung_energy_content import SCENES,TITLE,QUESTION,THESIS
ROOT=Path(__file__).resolve().parents[2];OLD=ROOT/'videos/2026-11-24-samsung-kiem-tien';B=OLD/'r02-energy';PUB=ROOT/'workflows/reference-video/cinematic/public/samsung-energy'
base.BATCH=B;base.PUB=PUB;base.SCENES=SCENES;base.TITLE=TITLE;base.QUESTION=QUESTION;base.THESIS=THESIS
save=base.save

def prepare():
 base.prepare()
 for folder in ['media','evidence','fonts','owl']:
  shutil.copytree(ROOT/'workflows/reference-video/cinematic/public/samsung-film'/folder,PUB/folder,dirs_exist_ok=True)
 for name in ['media-manifest.json','evidence.json','sfx-manifest.json']:
  shutil.copy2(OLD/'assets'/name,B/'assets'/name)
 shutil.copytree(OLD/'assets/sfx',B/'assets/sfx',dirs_exist_ok=True)
 (B/'TREATMENT.md').write_text("""# Samsung r02 — thay lời và nhịp dựng theo phản hồi trực tiếp

R01 bị người dùng từ chối: lời giải thích thuật ngữ vô ích, hình quá chậm gây buồn ngủ, hiệu ứng không cảm nhận được. Giữ r01 nguyên trạng; technical QA không phải chất lượng đã duyệt.

DECISION: viết lời mới khoảng4–5phút thay vì kéo8:48; bỏ bài định nghĩa lợi nhuận, lời tự mô tả mô hình, đọc giới hạn lặp và ba đoạn tính toán nối dài. Giữ số/kỳ/loại lợi nhuận trong chính câu đang kể, nguồn chi tiết trong hồ sơ.
DECISION: theo quầy điện thoại → khách linh kiện → mảng tạo lãi → AI/cung thiếu → ví dụ giá/lãi → sản xuất/khách → điều kiện đảo chiều → trở lại cửa hàng. Giữ câu giới thiệu/kết cố định, duy nhất một CTA.
DECISION: visual beat2–4giây, một thao tác/đổi trạng thái có kết quả. Nhịp lời tự nhiên từ giọng OVA6, không tăng tốc file hoặc lấp thời lượng.
DECISION: hiệu ứng nhìn được gồm mở xuyên cửa quầy thành xưởng, tách lớp điện thoại, nối/xếp tầng bộ nhớ, hàng chờ nghẽn rồi giải phóng, tiền tách chi phí/lãi rồi lãi gấp đôi, dò/đạt/tách nhánh và lắp/kiểm/nhận. Nhấn chạm6–12khung, vệt chuyển động ngắn có vai trò dẫn mắt, máy chuyển cận theo hành động. Không hạt hoặc rung toàn phim.
DECISION: tư liệu thật ngắn gắn hành động, tài liệu thật đóng ô số và đọc nguồn, Cú Đèn mọi khung với pose theo mệnh đề. Chỉ16:9ngang1920×1080/30fps; không logo, không phụ đề đốt vào hình.

Đoạn thử phải cho thấy hành động xuyên suốt và tiếng nhấn dễ phân biệt; đánh giá độc lập theo phàn nàn thật trước xuất cả tập. Không viện dẫn số cue để tuyên bố đã hấp dẫn. Phạm vi nghe/xem được ghi đúng thực tế.
""",encoding='utf-8')
 print('NEW SCRIPT',len(SCENES),'units',sum(len(s['text'].split()) for s in SCENES),'tokens',flush=True)

def timeline():
 base.timeline()
 p=json.loads((B/'timeline.json').read_text(encoding='utf-8'));allshots=[]
 for s in p['scenes']:
  targets=SCENES[int(s['id'][1:])-1]['shots'];words=s['text'].split();tokens=[base.norm(w) for w in words]
  starts=[]
  for i,q in enumerate(targets):
   target=[base.norm(w) for w in q['phrase'].split()];idx=next((k for k in range(len(tokens)) if tokens[k:k+len(target)]==target),None)
   assert idx is not None,(s['id'],q['phrase'])
   starts.append(0 if i==0 else round(s['wordTimes'][idx]*30)/30)
  s['shots']=[]
  for i,(q,start) in enumerate(zip(targets,starts)):
   end=starts[i+1] if i+1<len(starts) else s['duration'];assert end>start,(s['id'],q)
   count=max(1,math.ceil((end-start)/4.1))
   for j in range(count):
    a=round((start+(end-start)*j/count)*30)/30;b=round((start+(end-start)*(j+1)/count)*30)/30
    shot=dict(q,id=f"{s['id']}-{i}-{j}",start=a,duration=b-a,phaseStart=start,phaseDuration=end-start,part=j,parts=count,fromFrame=round((s['start']+a)*30),durationFrames=round((b-a)*30))
    s['shots'].append(shot);allshots.append(dict(scene=s['id'],**shot))
  s['poseCues']=[dict(time=starts[i],pose=s['poses'][min(i,len(s['poses'])-1)]) for i in range(len(starts))]
 p['shotClock']='Meaningful clauses aligned to ASR; long reads split to focused subviews. No post TTS speedup.';save(B/'timeline.json',p);save(PUB/'timeline.json',p);save(B/'shot-list.json',allshots)
 print('SHOT CLOCK',len(allshots),'shots, max',max(s['duration'] for s in allshots),'seconds',flush=True)

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['prepare','speak','align','timeline']);args=ap.parse_args()
 if args.stage=='prepare':prepare()
 elif args.stage=='timeline':timeline()
 else:getattr(base,args.stage)()

"""Generate the HPG episode's local narration, frame clock and separate subtitles."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "videos/2026-11-25-hoa-phat/r01"
C = ROOT / "workflows/reference-video/cinematic"
P = C / "public/hpg-r01"
# One spoken beat per take. The local voice reads expanded numbers, not ticker symbols.
LINES = [
 ("hook","05-questioning","Lãi chín tháng của Hòa Phát tăng hơn gấp đôi. Vậy sao nhìn bảng giá ba tháng, người giữ cổ phiếu vẫn thấy một dấu trừ?"),
 ("host","12-waving","Mình là Cú Đèn của Sự Thật Ẩn Giấu. Đây là thông tin được chúng tôi tổng hợp từ nhiều nguồn, chỗ nào chưa đúng bạn góp ý ở phần bình luận giúp mình nhé. Mình bắt đầu nhé."),
 ("profit","11-point-right","Mở trang ba báo cáo tổng quan quý ba của Hòa Phát. Chín tháng năm 2026, tập đoàn lãi sau thuế 23.746 tỷ đồng."),
 ("base","11-point-right","Nhìn sang cột bên phải: cùng kỳ năm trước là 11.627 tỷ. Gấp hơn hai lần là đúng. Nhưng tăng gấp đôi không đồng nghĩa lập kỷ lục."),
 ("three","13-point-left","Còn giá thì sao? Trang một báo cáo ngày mười tháng mười một của Chứng khoán Á Châu ghi: trong ba tháng, cổ phiếu HPG giảm 5,8%."),
 ("one","13-point-left","Ngay bên cạnh, trong một tháng, giá lại tăng 6%. Hai ô cùng đúng. Đổi điểm xuất phát, dấu trừ đã thành dấu cộng."),
 ("read","05-questioning","Giờ thử ngồi vào chỗ người mua. Báo cáo cho biết cả tập đoàn đã lãi bao nhiêu. Còn người mua cổ phiếu phải ước tính doanh nghiệp sẽ kiếm được bao nhiêu trong tương lai."),
 ("sale","11-point-right","Giả sử xưởng bán một cuộn thép được mười đồng. Làm ra nó hết tám đồng. Khách nhận hàng, xưởng còn hai đồng lãi gộp."),
 ("cost","07-worried","Đến cuộn kế tiếp, khách vẫn chỉ trả mười đồng. Nhưng nguyên liệu đắt thêm một đồng. Cũng bán được một cuộn, phần còn lại chỉ bằng một nửa."),
 ("discount","06-idea","Còn một chuyện nữa: phải chờ bao lâu mới nhận được tiền? Giả sử một năm nữa bạn nhận một trăm mười đồng."),
 ("rate","14-point-up","Nếu cần sinh lời mười phần trăm, hôm nay bạn có thể trả một trăm đồng. Nếu đòi hai mươi phần trăm, bạn chỉ trả gần chín mươi hai đồng. Khoản nhận vẫn vậy."),
 ("analyst","16-confident","Trở lại trang một báo cáo của Chứng khoán Á Châu. Họ nâng dự báo lợi nhuận, nhưng dùng lãi suất chiết khấu cao hơn. Vì vậy, giá mục tiêu cuối năm hai nghìn không trăm hai mươi bảy thấp hơn mục tiêu năm trước đó."),
 ("end","06-idea","Đó là cách một nhóm phân tích tính giá, không phải lời giải cho từng lệnh bán. Lần sau thấy tin lãi lớn, bạn thử hỏi: phần lãi nào còn giữ được ở lô hàng tiếp theo?"),
 ("bye","12-waving","Nội dung mang tính chia sẻ góc nhìn, không phải lời khuyên đầu tư. Đèn mình vẫn để sáng ở đây. Hẹn bạn ở sự thật tiếp theo."),
]
def pronounce(s):
    for a,b in [('23.746','hai mươi ba nghìn bảy trăm bốn mươi sáu'),('11.627','mười một nghìn sáu trăm hai mươi bảy'),('2026','hai nghìn không trăm hai mươi sáu'),('HPG','hát pê giê'),('5,8%','năm phẩy tám phần trăm'),('6%','sáu phần trăm')]:
        s=s.replace(a,b)
    return s

def stamp(fr):
    ms=round(fr*1000/30)
    return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'

def main():
    import numpy as np
    import soundfile as sf
    from vieneu import Vieneu
    import hashlib
    preset=ROOT/'audio/voice-clones/ova6/voice-preset.json'
    v=json.loads(preset.read_text(encoding='utf8'))['preset']
    speaker={'speaker_emb':np.asarray(v['speaker_emb'],np.float32),'codes':np.asarray(v['codes'],np.int64)}
    model=None
    clock=[]; subs=[]; start=0
    for id,pose,txt in LINES:
        fr=start; parts=[]
        import re
        for i,phrase in enumerate(re.split(r'(?<=[?!.])\s+',txt)):
            spoken=pronounce(phrase)
            digest=hashlib.sha256((spoken+'v1'+hashlib.sha256(preset.read_bytes()).hexdigest()).encode()).hexdigest()[:10]
            name=f'{id}-{i}-{digest}.wav'
            dest=P/name
            if not dest.exists():
                if model is None: model=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
                signal=model.infer(spoken,voice=speaker,seed=42,max_chars=180)
                assert np.isfinite(signal).all() and np.max(np.abs(signal))>.005
                model.save(signal,str(dest))
            info=sf.info(dest); n=math.ceil(info.frames*30/info.samplerate)
            parts.append(dict(name=name,fromFrame=start-fr,frames=n,text=phrase))
            subs.append(f'{len(subs)+1}\n{stamp(start)} --> {stamp(start+n)}\n{phrase}\n')
            start+=n+4
        clock.append(dict(id=id,pose=pose,fromFrame=fr,frames=start-fr,parts=parts)); print(id,start,flush=True)
    data=json.dumps(clock,ensure_ascii=False,indent=2)
    (C/'src/hpg-clock.json').write_text(data,encoding='utf8')
    (B/'timeline.json').write_text(data,encoding='utf8')
    (B/'HPG.vi.srt').write_text('\n'.join(subs),encoding='utf8')
    for name,fn in [('loi-goc',str),('loi-phien-am',pronounce)]:
        (B/(name+'.txt')).write_text('\n\n'.join(fn(x[2]) for x in LINES),encoding='utf8')
if __name__=='__main__': main()

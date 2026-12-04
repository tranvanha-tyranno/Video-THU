# Vingroup r03 — sửa nghĩa hình và chuyển cảnh

**24/11/2026: NGƯỜI DÙNG BÁC r03** vì vẫn như slide và hầu như không có ảnh/video đời thực liên quan. Hai ảnh nhỏ không đáp ứng brief. Các nhãn pending bên dưới là lịch sử; technical QA không thay đổi rejection. Giữ nguyên bản xuất và bằng chứng; r04 phải sửa hướng dựng chứ không chỉ tăng hiệu ứng.

Người dùng bác r02 vì chuyển cảnh kém, footage lệch nội dung và mô phỏng khó hiểu. r03 thay renderer bằng Remotion riêng, giữ nguyên lời/giọng OVA-6, mix, phụ đề và timeline 440,2 giây. Giữ Cú Đèn xuyên suốt, không chèn logo. r01/r02 và bằng chứng nguồn được giữ nguyên.

## Những thay đổi

- Bỏ toàn bộ stock công trường, văn phòng, aerial và bán lẻ chung. Chỉ dùng ảnh đúng Times City / Vinhomes Central Park để định vị tài sản, trang báo cáo gốc để làm chứng cứ, mô phỏng có tên vật và điểm gửi/nhận để giải cơ chế. Không biến ảnh tài sản thành bằng chứng nguồn trả nợ.
- Thay sơ đồ hai lịch lặp lại bằng hóa đơn tháng Sáu/tháng Bảy, chứng từ vốn hóa, thu nhập tài trợ, khoản phải thu/phải trả, tiền ứng trước/nghĩa vụ bàn giao và hợp đồng tái cấp vốn. Thu nhập được ghi nhận không được vẽ thành tiền đã nhận.
- Mép giấy đục thay hình trong12frame, không hòa hai số vào nhau hoặc fade cả sân khấu tới trống. Tiêu đề, nguồn, cú và phụ đề đứng ngoài transition. Bù overlap để giữ13206frame và đúng mốc lời.
- Sửa cue trùng từ: Cuối kỳ và Một:/Ba:; sửa chiều đầu mũi tên theo hướng tiền. Số hoạt động âm/thu nhập khác dương dùng chung mốc0.

## Nguồn, bản dựng và kiểm tra

`TREATMENT.md` ghi quyết định. `timeline.json` ghi29cảnh, lời/caption/cue. `ASSET-CREDITS.md` ghi đúng nguồn thực sự dùng; các asset được chuẩn bị nhưng không được gọi không tính vào output. Số liệu/nguồn gốc ở `../r02/research/CLAIMS-R02.md` và `../research/`: đây là kỳ6T2025, không phải hóa đơn hằng ngày hiện tại.

`qa/draft-sequence-*.jpg` là116mẫu từ bản nháp đầy timeline. `qa/review-final-transitions.jpg` và `qa/Minh-hoa-moi-r03-46s.mp4` kiểm chuyển động với transition cuối. Các strip ban đầu giữ làm bằng chứng lỗi ghosting/fade trống, không dùng làm bản hiện hành.

Khi xuất xong, `qa/final-verification.json` ghi actual decode/loudness/kiểm vùng cú mọi frame; `qa/export-contact-*`, `qa/final-seams-*`, `qa/export-*/first.jpg` và `last.jpg` là mẫu từ chính MP4 cuối. `qa/FINAL-QA.md` chỉ ghi kết quả đã quan sát; `qa/delivery.json` là đường dẫn và hash bản giao.

Không khẳng định xem/nghe AV liên tục, không lấy decode đủ khung hoặc đo âm lượng làm bằng chứng nội dung dễ hiểu/giọng giống mẫu. r03 chờ phản hồi người dùng, chưa được người dùng chấp nhận.

## Chạy lại

Từ repo: `python -X utf8 workflows/reference-video/vingroup_clarity.py prepare`. Từ `workflows/reference-video/cinematic`: `node scripts/render-vingroup-clarity.mjs draft main`; kiểm mẫu và chuyển động, rồi `full main` và `full square`. Chỉ `--reuse-bundle` nếu bundle đã tạo sau lần sửa source/media cuối; không reuse bundle cũ sau chỉnh hình. Studio: `npx remotion studio src/vingroup-clarity-entry.tsx --no-open --port=3114`.

Sau hai bản picture-full: `vingroup_clarity.py mux`, `vingroup_clarity_qa.py verify`, kiểm hình thực tế, viết FINAL-QA, rồi `vingroup_clarity_qa.py archive`. Không tạo lại giọng cho việc chỉ sửa hình. Không tự publish.

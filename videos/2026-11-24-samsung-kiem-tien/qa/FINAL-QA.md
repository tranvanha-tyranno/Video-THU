# Samsung — QA bản MP4 bàn giao, 24/11/2026

Trạng thái: đã xuất bản dựng đầy đủ để người dùng xem và phản hồi; chưa được người dùng duyệt thẩm mỹ/giọng, chưa đăng lên nền tảng.

## Tệp và kết quả kỹ thuật

- Master: `exports/Samsung-kiem-tien-16x9.mp4`, 92.866.597 byte.
- SHA-256: `f867ad6422f86c47d118c58fd42c6ed8dee4573f8bb47a784c0a89f5c59e9470`.
- Chỉ 1920×1080, 16:9 ngang, 30 fps, 15,854 khung; 528.466667 giây (8:48,467). Không có bản vuông/dọc.
- Giải mã đầy đủ cả hai luồng bằng FFmpeg với `-xerror`: đạt, log full-decode.log không báo lỗi.
- Đo trên MP4/AAC cuối: -16.0 LUFS tích hợp, true peak -4.3 dBTP. Downmix trung bình L/R: −19,0 LUFS, −5,2 dBTP; không chuẩn hóa lại bản mono.
- Kiểm tương ứng điểm ảnh sáng/đục ở vùng Cú Đèn cho toàn bộ 15,854 khung theo đúng pose: max sai khác trung bình 8.501/255; không khung nào vượt ngưỡng 28. Đây là kiểm hiện diện/đúng pose theo mẫu, không chấm thẩm mỹ.
- 29 phân đoạn; 13 tư thế được sử dụng từ bộ 18 nguồn. Giọng VieNeu OVA6 local, take mới native speed, không time-stretch.
- 109 cue SFX với 16 tệp hiệu ứng nguồn, thêm nhạc nền có duck theo giọng. Cue list/nguồn/quyền/hash ở audio/sound-cues.json, assets/sfx-manifest.json và audio/music-manifest.json. Không gọi stock là âm thanh thu tại Samsung.

## Kiểm nội dung và hình xuất thực tế

Số chính đối chiếu tài liệu gốc trong qa/source-values.json và review/facts-independent.md: quý I/2026 lãi hoạt động hợp nhất 57,2 nghìn tỷ won; năm 2025 là43,6; DS53,7. MX/NW2,8 là số công bố doanh nghiệp, dẫn đúng trang PDF10. Cập nhật quý III/2026 là107,4, không nhầm cột lũy kế. DS không đồng nghĩa riêng HBM; lợi nhuận hoạt động không phải tiền mặt/lợi nhuận ròng. Ví dụ 100/80/20 →120/80/40 có ghi giả định.

Đã xem 58 khung trên 3 contact sheet final-overview (30% và90% mỗi cảnh) và84 khung ở 28 ranh giới trên4 sheet final-seams (khung−1/0/+7). 202 khung cuối đã lưu để truy xuất, không tuyên bố đã xem riêng từng ảnh lớn. Đã xem thêm15 khung cuối tại5 cue kèm waveform tổng ở final-sound-action-proof.jpg. Các proof chuyển động/strip trước đó và phạm vi nhận xét độc lập được giữ trong review/visual-independent.md.

Các sửa đã có trong master: ba lần nhận hàng s17 sau tư liệu0–6s, đúng ba người nhận và người thứ tư chờ; phiếu đơn không che mặt; mặt trăng không che tiêu đề s02/s31; liên kết dọc HBM hiện trên các lớp; s21 bỏ dòng chữ trùng. Bản gốc và các đoạn sửa vẫn được giữ. Ghép sửa có receipt bounded-repair.json, kiểm đủ khung và giải mã ở file cuối.

Trong các mẫu đã xem không thấy logo/wordmark/watermark công ty được chèn; tên doanh nghiệp là chữ nội dung thông thường. Tư liệu phòng máy/thao tác chung được ghi minh họa, không gán thành nhà máy hay giao dịch Samsung. Footage thật khoảng60 giây, ảnh thật2,7 giây theo timeline; báo cáo nguồn là loại bằng chứng riêng, không tính thành footage hành động. Mô phỏng có người mua, giao nhận, kiểm tra, phân loại, lắp/kiểm hệ thống, phân bổ năng lực và loại giao dịch nội bộ. Không áp quota50/50.

## Năm mốc nghe/xem đối chiếu

| Mốc | Điểm cần đối chiếu khi phát có tiếng |
| --- | --- |
| 00:52,12 | Thẻ chạm máy; tiếng tiếp xúc gọn, không che lời |
| 04:34,80 | Người mua thứ nhất nhận chip sau đoạn tư liệu; hai lần tiếp ở04:36,20 và04:37,60 |
| 05:06,16 | Bắt đầu thay giá trong mô hình giả định, âm nhấn dưới giọng |
| 06:22,18 | Đầu kiểm chạm chip, tiếng máy bám thao tác |
| 06:48,56 | Trạng thái từ đang kiểm tra sang được chấp nhận, tiếng xác nhận |

Giới hạn: waveform tổng không tách chứng minh nghe thấy từng SFX; ASR, strip và contact sheet không phải nghe/xem liên tục cả8:48. Không tuyên bố đã nghe liên tục hoặc người dùng duyệt độ giống giọng. Kiểm logo theo khoảng/mẫu đã lưu, không phải xác minh ngữ nghĩa từng pixel. Chữ nhỏ nguồn không bảo đảm đọc được trên mọi điện thoại. Các kiểm kỹ thuật/nhận xét độc lập không thay phản hồi thực tế của người dùng.

## Hồ sơ lưu

- Kịch bản, nguồn và SRT rời; hai thumbnail ngang và SEO đề xuất, chưa đăng.
- Source snapshot, timeline/cue list, nguồn/license/hash, các take cũ và bản picture trước sửa giữ trong batch.
- RUNBOOK.md mô tả tái tạo; raw stock không được phân phối riêng trong gói bàn giao.

# Kiểm tra bản MP4 cuối — 23/11/2026

File: `exports/Vingroup-75-ty-moi-ngay-1080p.mp4`  
SHA-256: `c5ff98d330c47dcdcceb8b46a77e0f3e6c5a149531eab38223b02edc71efd530`

## Kết quả đã đo

- **8 phút 31,6 giây**, 1920×1080, 30 fps. Giải mã đủ **15.348 khung hình**, log ghi 0 khung rơi / 0 khung lặp.
- Có hình H.264 và tiếng AAC stereo. Dung lượng **29.964.556 bytes**.
- Đo trên **MP4 sau mã hóa**: **−16,05 LUFS**, **−5,26 dBTP**, LRA 1,50 LU. Lưu cả phép đo mono.
- 36 take có nội dung và checksum khớp. Preset OVA-6 cố định, không đổi tốc độ. Timeline liên tục và dưới 600 giây.
- Đối chiếu vùng cú trên toàn bộ **15.348 khung**: trung vị 94% điểm mẫu khớp, thấp nhất 86,67%; không khung nào dưới ngưỡng 50%. Kết hợp lớp cú xuyên suốt và ảnh đầu/cuối, phép kiểm hỗ trợ xác nhận tính liên tục.
- Đã xem ảnh lấy gần cuối từng cảnh của chính MP4, cùng khung cuối và các bảng mẫu chuyển động đầu/giữa/cuối. Các số, chữ, nguồn và cú đọc được trong những ảnh đã kiểm.

## Sửa hình và bảo toàn

Tám khoảng hình được dựng lại: baseline năm cảnh phố, icon đơn vị khác, biểu đồ dòng vay ròng và ký hiệu cùng số nợ. Hai lỗi chính do rà độc lập phát hiện là số đầu tư bị cắt và nhãn tiền vay ròng đặt gần mũi tên trả nợ; ảnh sửa đã được rà lại.

Giữ nguyên lời, mix âm thanh và timeline. Bản hình và MP4 trước sửa còn trong `renders/`. Bốn mươi phép so sánh đoạn sửa và biên lân cận có sai khác trung bình tối đa 0,707/255 tại kích thước 480px. Đây là kiểm pixel sau mã hóa H.264, không phải khẳng định byte giống hoàn toàn.

## Căn cứ nội dung

Giữ bốn báo cáo gốc cùng URL và SHA-256. Các dòng dùng trong bài được đối chiếu với trang scan; OCR có lỗi nên không dùng một mình. Phép chia 181 ngày, ba mức **75,8 / 69,9 / 66,8 tỷ mỗi ngày** và cầu nối tiền mặt được kiểm từ số gốc. Không ghép bản quý II chưa soát xét với bản sáu tháng đã soát xét.

Có cập nhật báo cáo quý III/2026 với nhãn và độ dài kỳ riêng. Bài phân tích số lịch sử và cách đọc, không đưa khuyến nghị giao dịch hay kết luận khả năng thanh toán hiện tại. Xem `research/FACTS.md` và `claims.json`.

## Phạm vi kiểm tra

Không có nghe/xem AV liên tục toàn phim trong lượt này. ASR là chẩn đoán, không xác nhận hoàn toàn phát âm, cảm xúc, độ giống giọng hay sự hài lòng của người xem. Cue được ước tính theo ASR và lân cận của bản lời; không gọi là căn phoneme đã xác minh.

Kiểm kỹ thuật và xem ảnh không tương đương người dùng duyệt thẩm mỹ. Các báo cáo tài chính cũng không được kiểm toán độc lập toàn bộ trong tác vụ này.

## Năm mốc nghe đối chiếu thuận tiện

- 00:41 — dòng chi phí lãi vay và phát hành.
- 01:50 — bình quân tiền lãi thực trả, khác phạm vi với dòng chi phí.
- 04:45 — cầu nối tiền đầu kỳ đến cuối kỳ.
- 05:16 — dòng vay ròng dương, khác với doanh thu.
- 07:55 — cập nhật báo cáo 9T2026, khác nhãn và kỳ.

Mốc nghe này giúp dò số liệu và chuyển ý; không phải yêu cầu xin phép trước khi giao file.

## Mã nguồn

Python syntax, scoped TypeScript của entry mới và `git diff --check` đã qua. TypeScript toàn repository còn báo biến không dùng ở nhánh `apec-2026` có sẵn; không sửa ngoài phạm vi. Giữ snapshot nguồn, nội dung, timeline, audio, nguồn media, credits, benchmark và bản trước sửa. Không commit, push, publish hoặc gọi API trả phí.

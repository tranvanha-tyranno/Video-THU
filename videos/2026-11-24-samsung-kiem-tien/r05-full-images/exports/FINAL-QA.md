# Samsung r05 — sửa tiếp r04: ảnh đầy đủ

Bản xem lại: Samsung-r05-16x9.mp4; 1920×1080, 30 fps, 7103 khung / 236,767 giây. Bản r04 và các bản cũ được giữ nguyên.

## Phần sửa
Thay toàn bộ 5 crop báo cáo hẹp bằng trang đầy đủ đúng tỷ lệ: năm 2025, quý I/2026, DS, MX/NW và quý III/2026. 809 khung báo cáo dùng cùng một ảnh nguyên trang, zoom mượt từ 90% lên 100% rồi trở về 90%; không cắt mất trục/cột/chữ. Ô số được khoanh theo tọa độ trang PDF, nguồn/trang/kỳ/đơn vị ở phía trên. Trang luôn trong x392–1848/y141–960, tách khỏi Cú Đèn và phụ đề. Không thay lời, giọng, tốc độ hoặc mix r04; phụ đề r04 và 47,4 giây footage giữ nguyên.

Nguyên bản PDF và PNG được giữ. Bản hiển thị xử lý riêng wordmark ở góc header; MX/NW xử lý thêm 4 wordmark trên lưng điện thoại. Kiểm pixel ngoài các vùng đã ghi: không thay đổi. Không crop trang để né logo. Bản trước sửa wordmark giữ ở renders/pre-brand-repair. Quy tắc ảnh đầy đủ được lưu trong AGENTS.md, OVA_PROJECT_PROMPT.md, SAMSUNG_BRIEF.md và DUNG-HINH-TAI-LIEU.md.

## Bằng chứng kiểm
- Đối chiếu SHA256 của MP4 hiện tại với final-qa.json: khớp. Receipt hiện tại ghi full decode cả hai stream thành công; 7103 khung; −16,1 LUFS, −4,8 dBTP; kiểm vùng tư thế Cú trên 7103 khung không vượt ngưỡng. Đây là kiểm kỹ thuật, không tự chứng minh chất lượng nghệ thuật.
- AAC stream hash giống hệt r04 (audio-identity.json), không TTS hay chuẩn hóa lại.
- Kiểm 809 bản ghi hình học: mọi biên trang nằm trong vùng an toàn. 5 bộ hash PDF/ảnh gốc/ảnh hiển thị khớp. Footage windows bằng r04, 1422 khung / 20,0197% thời lượng.
- Main xem 2 sheet bản xuất gồm 30 mẫu, trong đó 20 mẫu thuộc cảnh báo cáo, bao gồm đầu/giữa/cuối và biên cảnh; xem riêng khung năm 2025 f233 ở 1920×1080. Independent review/recheck có phạm vi riêng ở review/FULL-IMAGE-REVIEW.md.
- Scope gốc 809 khung bằng chứng; 6294 khung khác giữ decoded pixel trước encode. Sửa wordmark giới hạn GOP f1633–1882; các packet video ngoài đoạn đó được copy. Nén lại có thể thay pixel bản xuất, không tuyên bố toàn bộ pixel MP4 ngoài scope giống r04.

## Giới hạn
Không nghe/xem liên tục toàn phim; khung mẫu và hình học không chứng minh mọi cảm nhận chuyển động hoặc nghe. Nhãn nguồn và số liệu giữ r04, không nghiên cứu lại tài chính ở lượt chỉ sửa hình này. Đã sửa để người dùng xem lại; kiểm kỹ thuật và review độc lập không phải người dùng duyệt. Chưa phát hành/commit/push.

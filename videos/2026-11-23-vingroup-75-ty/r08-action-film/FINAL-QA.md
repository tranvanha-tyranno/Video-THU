# Vingroup r08 — chỉ16:9 ngang

Đã giữ nguyên lời/giọng và finalmix r07; dựng lại hình sau khi người dùng từ chối kiểu slide. Chỉ một bản1920×1080,30fps, dài5phút51,3giây. Không xuất bản vuông/dọc.

Các hành động chính: ghi chi phí trên sổ rồi đến ngày chuyển tiền; tiền người mua vào tài khoản; nhận vật tư và hóa đơn kỳ sau; công trình tiếp tục nhưng nghĩa vụ còn; ngày thu bị lùi trong khi hạn trả giữ nguyên, sử dụng dự trữ và đổi hóa đơn sangđãtrả. Khung báo cáo dùng ô số thật/cột kỳ và nguồn/trang. Cú dùng bộ biểu cảm supplied, không chèn logo. Phần kết có chiếc đèn soi vào trang tiếp theo.

111shot được chia theo lời, không phải111slide và không lấy số lượng shot làm chứng cứ chất lượng. Vẫn có hold ngắn để đọc bằng chứng, kỳ báo cáo hoặc câu chốt. Các cảnh chuyển động đại diện và điểm nối đã được kiểm qua mẫu dày; phản biện đã tìm lỗi thật và xác nhận đóng các lỗi trong phạm vi ghi nhận. Không gán thành người dùng đã duyệt hoặc xem/nghe liên tục toàn bộ.

## Kiểm tra thực tế

- Strict TypeScript, Node syntax và Python compile: passed.
- Master giải mã đủ10.539frame,1920×1080,30fps; đúng16:9.
- Mỗi frame có đối chiếu nhận diện/pose cú ở độ phân giải lấy mẫu;11pose khác nhau. Đây là chẩn đoán, không chấm thẩm mỹ.
- MixWAV giữ nguyên SHA256 so với r07. AAC từ MP4 tương quan0,999714 với nguồn, không cắt câu kết.
- Đo MP4 stereo/mono:−16,06LUFS,−5,25dBTP.
- Điểm nối sau sửa tiền/tầng/ngày hẹn và nhãn hóa đơn có ảnh native trongqa/. Giữ nguyên bản hình trước sửa và patch, không tuyên bố encodedpixelidentical.
-7mediahash và11evidencehash được đối chiếu; phiếu nguồn/font/âm thanh giữ kèm.

## Dùng lại

Quy tắc chỉ16:9 và cơ chế chống slide đã ghi vàoAGENTS.md, OVA_PROJECT_PROMPT.md, VINGROUP_ACTION_FILM.md và profileOVA6. Runner: vingroup_action_film.py; renderer: cinematic/src/vingroup-action-film/; QA: vingroup_action_qa.py. Snapshot/hash giữ source hiện tại và dependencyprimitives. Không xóa r07 hoặc các bản cũ. Không huấn luyện trọng số model và không phát sinh API trả phí.

Nguồn và giấy phép:CREDITS.txt,EVIDENCE.md,assets/*manifest.json. Nhạc Mixkit chỉ dùng trong video online được cho phép, không phân phối rawmusic riêng. Bản này chờ phản hồi thẩm mỹ thực tế của người dùng.

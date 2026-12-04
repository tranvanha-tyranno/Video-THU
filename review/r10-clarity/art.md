# r10 — bớt chữ, rõ chủ thể, cơ chế thoáng

## Baseline mới

Người dùng đã bác r09 vì quá nhiều chữ, cảnh công trường nước ngoài lạc ngữ cảnh Vingroup và mô phỏng chen chúc. Kết quả QA/critic r09 không phải chấp nhận thẩm mỹ. r10 sửa hình, giữ nguyên audio337,533s. Không dùng renderer r09 làm chuẩn hình; không sửa hoặc xóa các bản cũ.

Phạm vi Franklin: chỉ `workflows/reference-video/cinematic/src/vingroup-clarity-film/editorial.tsx` và tài liệu này. Main quản lý7cảnh cơ chế, core/index/fonts, assets, runner, owl, âm thanh và SRT ngoài. Chỉ16:9, không logo, không phụ đề burn-in, không tải/sửa nguồn hoặc tạo giọng.

## Quyết định tạo hình trước khi viết code

- Mỗi thời điểm **một cụm3–6từ hoặc một giá trị/phép tính**. Nhãn ngắn1–3từ được main yêu cầu để nhận diện hai đối tượng (Lãi vay/Phí, Kinh doanh/Đầu tư, Lãi-thuế/Tiền thuần), không thay ý nghĩa bằng hình khối vô danh. Không title+eyebrow+badge+metadata+caption cùng lúc. Các từ in trong scan gốc là bằng chứng, không viết đè hoặc biến thành mockup.
- Footer nguồn duy nhất, chỉ trong nhịp đọc nguồn: `BCTC 6T2025 • tr.X • triệu VND`. Không footer trên ảnh bối cảnh hoặc mô phỏng. Không thêm tiêu đề/dịch lại toàn dòng nguồn đang đọc.
- Scan dùng đúng aspect và pixel gốc, không hộp giấy cao chứa một dòng nhỏ. Ô số được khoanh chính xác trong không gian ảnh; spotlight một dòng chỉ cắt cửa sổ từ chính ảnh gốc, không dựng lại chữ/số. Chú thích tài trợ nguyên bản được đọc toàn chiều ngang.
- Mỗi unit có2–3vai trò hình: đọc báo cáo → phép tính/phát hiện → bối cảnh thực nếu lời thực sự gọi đến. Bố cục đổi khi ý đổi, không chỉ tag xuất hiện trên ảnh giữ nguyên17s. Mô hình không có ảnh thật phía sau mặc định.
- Ảnh chỉ lấy các ảnh Vingroup/Vinhomes/VinFast đã được main kiểm: Times City, Royal City, Central Park, Ocean Park, Landmark và phần thân VF8 an toàn. Không MP4, công nhân stock, ảnh đầu-frame công trường, silhouette cắt xấu hoặc giả lập giao dịch thật bằng ảnh tài sản.
- Baloo2 qua font heading do main đăng ký; BeVietnamPro qua font body. Màu từ core. Hình phẳng nét rõ, không két/sách/xu tiền/card và không gradient/ảnh nền trang trí lặp lại.
- Dành góc trái dưới x<300,y>760 cho owl. Nội dung đọc chính ở x300–1780,y150–820; footernguồn y≈900. Không phát biểu đã đọc được ở điện thoại khi chưa kiểm actualproof.

## Nhịp12unit

| Unit | Trước → hành động → sau |
| --- | --- |
| n01 | Entity+75,8 → scan chi phí khoanh ô → câu hỏi ngày chuyển tiền/căn hộ. Headline cũ rời hẳn. |
| n03 | Scan tổng chi phí → một lịch181ngày cạnh phép chia → kết quả thay hẳn lịch, rồi giới hạn lịch trả. Không dùng181ô nhỏ hoặc đếm số giả trong ô nguồn. |
| n04 | Scan riêng lãi vay → tách hai mảng theo tỷ lệ lãi/phí gốc → giữ cả hai phần, không nhập phí thành lãi. |
| n06 | Scan lãi đã trả → quy mô tiền đã chi → khác ngày và khác phạm vi. Không xóa khoảng cách chi phí/tiền bằng một nguyên nhân duy nhất. |
| n11 | Scan lợi nhuận → dấu dương được xác lập → câu hỏi nguồn tạo lợi nhuận trên bối cảnh tài sản thật. Không big4.540 ngoài scan. |
| n12 | Ô23.011.492 → chú thích gốc đầy đủ → tiền nhận/khoản còn lại vẫn chưa biết. Không chuyển thu nhập ghi nhận thành tiền đến tài khoản. |
| n13 | Ô CFO70.748.727 → lãi/thế đã được trừ trước kết quả → điều chỉnh phải trả không biến tổng thành tiền lời bán hàng. Không big65.255. |
| n14 | Ô phải trả → phần điều chỉnh đi vào tổng CFO → tiền giữ lại vẫn kèm nghĩa vụ; không cộng thêm/không khẳng định quá hạn. |
| n15 | Ô CFI âm → so hai độ dài đúng70.748,727/93.033,873 → khoảng cần xem nguồn vốn. Không gọi CFI là chi phí một dự án. |
| n16 | Gross vay/trả gốc trên scan → đúng tổng CFF53.903.711 → chặn trừ gốc lần hai. Không dùng net52.309 cũ. |
| n18 | Hai dòng bổ sung/đầu tư lấy ra → callback75,8 trên entity → nguồn và ngày trả. Không truy từng đồng tới hóa đơn. |
| n19 | Lần lượt một câu hỏi đọc tin → lời mời bình luận → ảnh đêm/lời chào. Không ba dòng câu hỏi đồng thời. |

## Verification / handoff

Cue/wordTimes là giây cục bộ; không thay audio hoặc thời lượng. Số báo cáo, đơn vị và scope dùng đúng evidence metadata. TS và actualproof sẽ được báo riêng; source sạch không chứng minh phim đã đạt. Sau khi main render, cần xem đủ các giai đoạn và thời điểm đổi ý, đặc biệt source→derivation, source notes và CFF; kiểm hình actualtrước khi kết luận.

## Snapshot editorial v2 / bàn giao

Đã triển khai đủ12ID, import duy nhất hai props Account/Invoice từ objects chung cho hệ quả n14. Nhãn tài khoản n14 là **Chủ đầu tư** theo repair ownership của main; invoice giữ NHÀ THẦU/HẸN KỲ SAU. Không thêm heading cho nhịp hai đối tượng này. Các nét/khối giải thích được gắn nhãn ngắn theo bounded main review; n16 giữ đúng tổng CFF53.904 và nhãn Trả gốc/Tài chính thuần, n15 so độ dài theo70.748,727/93.033,873 chứ không đoán.

Đã bỏ DayField181ô và hai khung vàng vô cớ trên ảnh n01/n11. Bộ ảnh allowlist đúng6file: times-city, royal-city, royal-entrance, central-river, landmark-night vàvf8-side-safe. Context chỉ đọc scene.asset từ nhóm này; không tham chiếu clip hay ảnh đã loại. Chỉ dùng nguồn evidence do main cấp, không thay byte/crop.

Strict TypeScript check index.tsx và dependency graph đã pass sau các thay đổi; cập nhật cuối cùng nhãn tài khoản sẽ kiểm lại trước freeze. Main sở hữu render snapshot/proof v2 và full; worker không render hoặc dùng source-code pass làm aestheticapproval. Cần ghi actualproof review khi file mới sẵn.

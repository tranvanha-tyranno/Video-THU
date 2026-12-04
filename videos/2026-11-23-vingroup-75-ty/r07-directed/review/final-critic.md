# r07 — final critic, bounded review

24/11/2026. **Không còn P0/P1 xác định được trong lời, số liệu, crop và các proof đã kiểm ở lượt này. Không có căn cứ từ review này để dừng full render.** Đây là kết luận của agent trong phạm vi dưới đây, không phải người dùng duyệt hoặc xác nhận full export đã đạt. Không sửa bất kỳ file sản xuất nào.

## Bằng chứng đã xem

Đọc code hiện tại `concepts.tsx`, `evidence.tsx`, metadata timeline; đối chiếu lại script với timeline: **24 scene khớp nguyên lời**, thời lượng kế hoạch **351,3s / 10.539 frame / 30fps**. Căn cứ số lịch sử vẫn là CLAIMS-R02 đã đọc ở các lượt trước; không mở lại toàn báo cáo để tuyên bố một cuộc xác minh nguồn mới.

Mở trực tiếp `support-note.png`, `renders/main-s10-0.48.jpg`, **ảnh thay thế** `main-s04-0.48.jpg`, `main-s19-0.82.jpg`, cùng `main-s06-0.48.jpg`, `main-s17-0.82.jpg`. Không lấy ảnh s04/s19 cũ trong contact sheet làm hiện trạng.

Trích và xem **122 frame mẫu** từ 7 MP4 proof: frame local0, local0,3s, từng giây nguyên tiếp theo và frame ở khoảng0,1s trước cuối. Cụ thể:

| Proof | Thời lượng / frame | Số ảnh đã xem |
|---|---:|---:|
| main-proof-s01.mp4, bản giữ lại | 16,000s / 480 | 18 |
| main-proof-s07.mp4, bản giữ lại | 14,033s / 421 | 16 |
| main-proof-s12.mp4, bản mới | 13,567s / 407 | 15 |
| main-proof-s15.mp4, bản mới | 18,100s / 543 | 20 |
| main-proof-s20.mp4, bản giữ lại | 15,967s / 479 | 17 |
| main-proof-s23.mp4, bản mới | 22,167s / 665 | 24 |
| main-proof-s24.mp4, bản giữ lại | 10,033s / 301 | 12 |

Các sheet trích nằm trong thư mục tạm `C:/Users/tyranno/AppData/Local/Temp/r07-final-critic-z8chee3v/`, không ghi thêm ảnh vào batch. Đây là **xem frame mẫu theo thời gian**, không xem chuyển động liên tục, không nghe lời/nhạc/SFX. Không kiểm toàn bộ khung của proof hoặc master.

## Quan sát cụ thể

- **s10 — đóng blocker crop:** ảnh nguyên bản mới chứa đủ “Chủ yếu … tài trợ không hoàn lại từ Chủ tịch Hội đồng Quản trị … Công ty … VinFast … theo thỏa thuận tài trợ vốn”, không cụt mép phải như trước. Frame s10-0.48 cho thấy đúng đoạn này trong khung khoanh, ngoài khung là diễn giải `>23.000 tỷ`. Code giữ crop số trước cue “Báo cáo giải thích”, đổi sang notes tại cue local5,52s. Metadata notes trỏ `support-note.png`, crop PDF `[115,345,536,394]`. Việc này giữ tách biệt số thu nhập tài trợ và chú thích về bản chất; không biến tài trợ thành tiền còn trong tài khoản. Chữ nguồn nguyên đoạn vẫn nhỏ khi thu xuống điện thoại; đây là chứng cứ bổ trợ, không xác nhận mọi từ scan đọc được ở360px.
- **s04 — đóng lỗi phép tính và nesting:** ảnh mới hiện trọn `13.716,558 ÷ 181 ≈ 75,8`, có đơn vị tỷ/cả kỳ/ngày; không còn dấu bằng chính xác hoặc chữ bị đẩy khỏi thẻ vì tọa độ lồng nhau.
- **s19 — crop và bridge:** ảnh mới hiện các số gốc **42.582.366**, **558.894**, **74.759.825**, hai ô đầu/cuối kỳ đúng số. Các nhãn làm tròn **42.582 / +70.749 / −93.034 / +53.904 / +559 / 74.760** phù hợp quy mô và hướng của CLAIMS; tổng tài chính thuần không bị thay bằng chênh hai dòng vay. Chú thích nói rõ trả gốc đã nằm trong tài chính. Code box cuối kỳ dùng cue “Cuối kỳ”, không còn mặc định xuất hiện sau box đầu ba giây. Chưa xem chuỗi frame riêng quanh cue của s19 nên không gọi timing render đã được xác minh từng frame.
- **s06/s17 — nguồn và hướng tiền:** ảnh mới s06 khoanh **(12.085.142)** với nhãn tiền lãi đã trả, mũi tên đỏ đi ra; s17 khoanh đúng **130.466.811** và **(78.157.850)**. Diễn giải vay vào màu xanh, trả gốc màu đỏ, dấu cộng/trừ đúng. Các mép hàng lân cận trong crop không tạo thêm số mục tiêu hoặc thay đổi nghĩa dòng đang đọc.
- **s12 — frame local3–5s:** ví ghi `NGƯỜI MUA`, quan hệ `Hẹn trả sau` hướng từ người mua về tài khoản; sau đó hóa đơn nhà thầu `HÔM NAY` xuất hiện trong khi thanh tiền vẫn thấp. Không có đồng tiền chạy về để giả rằng phần phải thu đã thu. Căn hộ đã giao, tiền chưa đủ và hóa đơn đến hạn là ba vật/trạng thái phân biệt được. Clip bàn giao mang nhãn minh họa, không nhận là giao dịch Vingroup.
- **s15 — frame local2–5s và9–12s:** có token tiền trên đường ví người mua → tài khoản, thanh số dư tăng; vật tư xuất hiện tại công trình, hóa đơn `KỲ SAU` tồn tại, sau đó giữ cả nghĩa vụ hoàn thành công trình và hóa đơn. Không thấy mô hình trả tiền nhà thầu trước hạn hoặc xóa nghĩa vụ khi nhận ứng trước. Vật tư ở chân công trình; clip công trường che một phần chủ thể ở nhịp đầu nhưng mô hình và vật tư lộ rõ từ mẫu5s. Đây là quan sát về khả năng nhìn thấy, không phải đo chất lượng easing.
- **s23 — đóng blocker hướng mũi tên:** frame local2–4s cho thấy kinh doanh và tài chính thuần lần lượt nối **vào** tài khoản; local5–6s mới có mũi tên đỏ **ra** đầu tư. Chữ “Trả gốc vay đã nằm trong hoạt động tài chính” hiện cùng nhịp ra, nên hình không trừ gốc lần thứ hai. Thanh tiền là ký hiệu mức tiền, không phải phép đối chiếu số dư định lượng; không suy số tiền giữ lại từ chiều cao thanh. Ba câu kiểm lần lượt được nhấn ở các mẫu18/20/21s.
- **Các proof giữ lại:** s01 nêu Vingroup/6T2025, số75,8 và câu hỏi ngày nào cũng chuyển, sau đó đổi sang bình quân chi phí; không thấy khẳng định đây là lịch trả tiền thực tế. s07 có trạng thái ghi sổ trước, thanh tiền giảm và tiền sang vùng `BÊN CHO VAY NHẬN TIỀN` sau. s20 ngày thu lùi, hạn trả giữ nguyên; tài sản vẫn là tài sản, không biến thành tiền. s24 giữ CTA nội dung và câu kết; không thấy logo chèn thêm trong các frame đã xem. Cú có mặt ở toàn bộ **122 frame mẫu**; điều này không chứng minh hiện diện mỗi frame trong master.

## Giới hạn còn thực tế

Không chấm giả các trục sound sync, nghe tự nhiên hoặc chuyển động liên tục. SFX, đoạn nối giữa scene, caption/nhịp ở mọi frame, no-logo toàn phim, bản vuông và master đang render **chưa được review đầy đủ ở lượt này**. Không coi việc thiếu bằng chứng đó là một lỗi nội dung đã xảy ra, cũng không dùng proof để chứng nhận master. Nếu QA master phát hiện lỗi có bằng chứng thì vẫn phải sửa; các blocker đã đóng ở đây không nên mở lại bằng ảnh cũ.

**Đính chính provenance:** câu trong follow-up cũ “Người dùng xác nhận footer đã dời…” đã gán sai nguồn. Cách ghi đúng là **“Main agent báo đã sửa footer”**. Lượt này tôi trực tiếp thấy footer tách khỏi caption trong các ảnh mới s04/s06/s10/s17/s19 đã mở; đó là quan sát agent, không phải người dùng phê duyệt. Chỉ chỉ dẫn trực tiếp của người dùng xác lập phê duyệt; các thông báo giữa agent không thay thế điều đó. Không sửa hồi tố file follow-up vì tác vụ này chỉ cho phép ghi file hiện tại.

## Phiên bản để đối chiếu

SHA-256:

- Script: `4168d9837228479343676da54bb038158bb381f3a5bbae4d6c70ea709c84fd27`.
- Timeline: `820cf08dde1cff0bd6da731adaf51d202135aabb42eb9fc6e7738fbf7b26fd0b`.
- concepts.tsx: `d9596c14cb9710ef5c06626b0ed8cde7cd4e93f9d8632d7609997e4dea8d9367`.
- evidence.tsx: `74b5d158e2af18c923b4592dd6d15665a3354333a265649b5558bea5c3e46eaf`.
- Proof s12: `b038bf17679a7aaa0bbb0314b15cf9b2b57a9b4267dc560b5c81bc55c4146a85`.
- Proof s15: `954d8cd58008f71abb0f9d3ffe67c09592712cf752b0738136e1165b35b76190`.
- Proof s23: `4ae3c4c9e93985f3df16dacfdba808b4a895306d77fb95673e559ef57722b753`.

Các kết luận chỉ áp dụng cho đầu vào đã nêu, không tự chuyển sang một lần sửa/render khác.

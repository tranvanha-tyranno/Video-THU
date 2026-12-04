# r07 — independent script critic

Ngày: 24/11/2026. **Kết luận: one more pass.** Đây là phản biện của agent đối với kịch bản, không phải người dùng duyệt, không phải đánh giá bản dựng. Không sửa kịch bản, tạo giọng hay tạo media trong lượt review này. Việc chuẩn bị tài sản độc lập vẫn có thể tiếp tục; các sửa lời dưới đây chỉ ảnh hưởng những take liên quan.

Phạm vi đã đọc: toàn bộ 24 scene của `workflows/reference-video/vingroup_rebuild_content.py`, dòng 1–80; SHA-256 tại lúc đọc: `3a6ecd53e1d25b06ea0e57c6e231239641ef818730008733d8d6f5b61f434f1e`. Chỉ review phiên bản này; main có thể đang sửa song song. Đối chiếu `r02/research/CLAIMS-R02.md`, AGENTS.md, CONTENT_FIRST.md, OVA_PROJECT_PROMPT.md, VIDEO-TOOLKIT-REPOS.md, OVA6 STYLE-BIBLE/HYBRID-PRODUCTION và video-director `references/quality.md`. Không mở lại PDF, không kiểm tài sản hoặc renderer của main. Dẫn trang/số dưới đây dựa trên hồ sơ CLAIMS đã cung cấp, không phải một lần kiểm toán nguồn mới.

Thông điệp đọc được: chi phí ghi nhận, lợi nhuận và tiền có thể dùng đúng hạn là các câu hỏi khác nhau; muốn hiểu khả năng trả nợ phải xem đường đi của tiền và lịch nghĩa vụ. Trục này rõ, các số tiền được nói hiện khớp CLAIMS-R02. **Không phát hiện P0 hoặc sai số tiền chắc chắn trong lời.** Các P1 sau là điểm cần sửa trước khi khóa các phần liên quan, không phải cáo buộc phim đã dựng mắc lỗi.

## P1-1 — Hook chưa định danh ngay, kỳ lịch sử và nội dung chỉ tiêu đến muộn

**Vị trí:** TITLE/QUESTION, s01 dòng 8–10, s02 dòng 12, callback s23 dòng 75.

Mở bằng “Hơn bảy mươi lăm tỷ đồng một ngày!” chưa cho người xem biết chủ thể; sau đó dựng hình dung “sáng nào … chuyển đi một núi tiền” rồi mới giải thích. Kỳ 2025 ở s02, lãi vay cộng phí ở s03/s05. Khi tách hook/thumbnail, đây dễ thành một khẳng định chi tiền hiện tại. “Hơn 75” đúng bất đẳng thức, không phải lỗi số học; vấn đề là thiếu phạm vi ngay nơi số gây chú ý.

**Đề nghị thay toàn lời s01:**

> Vingroup: gần bảy mươi sáu tỷ đồng mỗi ngày. Có phải ngày nào cũng chuyển đi từng ấy tiền? Đây là bình quân chi phí lãi vay và phí phát hành trong nửa đầu năm hai nghìn không trăm hai mươi lăm. Chi phí đã ghi vào báo cáo, còn tiền thực trả là chuyện khác. Vậy tiền trả nợ đến từ đâu?

**Title đề nghị:** `Vingroup: gần 76 tỷ/ngày trong 6T2025 — tiền trả nợ từ đâu?`

Chữ hook ngay từ khung hoàn chỉnh đầu tiên: `VINGROUP: GẦN 76 TỶ/NGÀY?`, kèm `6T2025 • Chi phí lãi vay + phí phát hành`. Câu hỏi không được bỏ dấu hỏi rồi hiểu là lịch trả tiền. s23 thay câu đầu bằng “Vậy gần bảy mươi sáu tỷ mỗi ngày nói lên điều gì?” Không kéo intro dài thêm. Khả năng đọc trước 3 giây phải kiểm sau khi có hình và giọng, hiện chưa xác minh.

## P1-2 — s09 cần gọi đúng dòng báo cáo và không biến tài trợ thành phép tính lợi nhuận sau thuế

**Vị trí:** s09 dòng 33; s10–s11 dòng 36–39.

“Kết quả hoạt động kinh doanh thuần” là diễn giải, không đúng tên dòng cần khoanh: **Lợi nhuận thuần từ hoạt động kinh doanh**. Vì lời hứa là chỉ đúng từng dòng, người xem phải tìm được chính tên đó. Hai dấu âm/dương hiện không có quy mô; sự chuyển từ lỗ sang có lãi có thể thành một nhảy cóc khó hiểu. Không được dựng `tài trợ − lỗ = lợi nhuận sau thuế`: còn chi phí khác và thuế.

**Thay lời s09 bằng:**

> Nhưng vì sao vẫn có lãi? Trên trang mười, dòng “Lợi nhuận thuần từ hoạt động kinh doanh” âm khoảng chín nghìn tỷ. Dòng “Lợi nhuận khác” dương hơn hai mươi nghìn tỷ, bù lại phần âm đó. Sau thuế, tổng kết quả vẫn dương. Đây là số hợp nhất của cả nhóm công ty, đã tính cả thu nhập và chi phí tài chính; không phải riêng lỗ bán ô tô.

Giữ nguyên “chủ yếu” và “không hoàn lại” trong s10, cùng giới hạn không suy ra tiền còn ở s11. Không thêm tài khoản cá nhân 23.011 tỷ hoặc mũi tên tài trợ → trả lãi. Số nguyên bản để khoanh nằm trong bảng dưới; không cần đọc hết phần thập phân.

## P1-3 — Thiếu hợp đồng hiển thị số nguyên bản; source key chưa đủ bảo đảm khoanh đúng

**Vị trí:** `scene()` dòng 5–6; các scene evidence và s19.

Script có `source='expense'`, `source='paid'`… nhưng không chứa trang, cột kỳ, dòng, số gốc hoặc cue giữ hộp. Đây là **khoảng trống trong tài liệu được review**, chưa phải bằng chứng main không có dữ liệu đó ở nơi khác. Theo yêu cầu hiện tại, cần pin mapping dưới đây trong shot/timeline đang triển khai. Không khoanh cột 2024, không thay số trong scan bằng số đã làm tròn.

| Scene / source | Dòng cần khoanh; số gốc **triệu VND** | Trang PDF / in |
|---|---|---|
| s03 / expense | Chi phí lãi vay và chi phí phát hành: **13.716.558** | 13 / 10 |
| s05 / interest | Lãi vay **12.650.399**; chi phí phát hành **1.066.159**, TM32 | 83 / 80 |
| s06 / paid | Tiền lãi vay đã trả **(12.085.142)**, mã 14; giữ hướng tiền ra | 15 / 12 |
| s08 / profit | Lợi nhuận sau thuế TNDN **4.539.802**, mã 60 | 13 / 10 |
| s09 / results | Lợi nhuận thuần từ HĐKD **(9.005.567)**, mã 30; lợi nhuận khác **20.164.490**, mã 40 | 13 / 10 |
| s10 / support | Thu nhập từ tài trợ (i) **23.011.492**, TM34; tiếp đó chỉ chú thích (i) | 84 / 81 |
| s13 / cfo | Lưu chuyển tiền thuần từ HĐKD **70.748.727**, mã 20 | 15 / 12 |
| s14 / payables | Tăng, giảm các khoản phải trả **65.255.311**, mã 11; giữ phần loại trừ lãi vay/thuế TNDN phải trả | 15 / 12 |
| s16 / investment | Lưu chuyển tiền thuần từ HĐ đầu tư **(93.033.873)**, mã 30 | 15 / 12 |
| s17 / loans | Thu từ đi vay **130.466.811**, mã 33; trả nợ gốc vay **(78.157.850)**, mã 34 | 16 / 13 |
| s19 / balances | Tiền và tương đương tiền đầu kỳ **42.582.366**, mã 60; cuối kỳ **74.759.825**, mã 70 | 16 / 13 |

Hộp giữ cả tên dòng, số và đúng cột sáu tháng kết thúc 30/06/2025; header đơn vị nhìn thấy. Khi zoom xa không đọc được, dùng crop thật phóng lớn, không chỉ vẽ một vòng quanh trang nhỏ. Chú giải chuyển đổi: `1.000 triệu = 1 tỷ`; số diễn giải đặt cạnh dùng `≈`. s04: `13.716,558 tỷ ÷ 181 ngày ≈ 75,8 tỷ/ngày`. Các số âm không biến thành dòng tiền vào.

Nguồn nói rõ ở s02 là phù hợp; s03 có thể thay câu mở bằng: “Trong báo cáo này, trang in mười — trang mười ba của file PDF — có dòng được khoanh.” Sau đó chỉ dùng **trang in** trong lời để tránh nặng câu. Footersource ghi đúng báo cáo hợp nhất soát xét 6T2025; không gọi là kiểm toán năm.

**Xung đột chỉ dẫn được ghi rõ:** CLAIMS-R02 §4.11 từng giới hạn overlay ở số tròn đã nói và giữ số chính xác ngoài phim. Yêu cầu hiện tại của người dùng muốn hộp số báo cáo chính xác, nên review này ưu tiên yêu cầu hiện tại: cho thấy nguyên bản chính xác làm bằng chứng, lời vẫn đọc tròn. Không vì thế thêm hàng loạt số nghiên cứu không phục vụ luận điểm.

## P1-4 — Media và mô phỏng chưa mô tả đủ diễn biến để loại nguy cơ lặp slide

**Vị trí:** chỉ s12 và s15 có `media`; s07/s12/s15/s18/s20/s21 mới có kind và cue chữ.

Chưa thể xác nhận hình thật ở đầu/giữa/cuối hoặc hành động có nghĩa từ file này. Không yêu cầu quota hay nền ảnh ở mọi cảnh. Bổ sung đúng các beat sau vào shot plan; nếu main đã có, chỉ cần đối chiếu, không xây lại:

- **s01–s03:** ảnh/clip đúng doanh nghiệp cho bối cảnh → report thật cho số. Không dùng cảnh ngân hàng chuyển tiền như bằng chứng một giao dịch trả lãi.
- **s07:** lãi phát sinh → ghi nghĩa vụ vào tháng Sáu, tiền còn nguyên → đến hẹn tháng Bảy mới chuyển tiền và giảm khoản phải trả. Nhãn “Ví dụ minh họa” từ đầu, không chờ câu cuối.
- **s12:** căn hộ được giao → một phần tiền đã nhận, phần còn lại thành phải thu → hóa đơn nhà thầu đến hạn khi số dư chưa đủ. Dùng cùng căn hộ/khách/hóa đơn, không chỉ hai tấm lịch bay vào. Clip bàn giao là minh họa nếu không chứng minh giao dịch cụ thể.
- **s15:** tiền ứng trước làm số dư tăng và nghĩa vụ giao nhà tồn tại; nhận vật tư tạo phải trả, tiền chưa chuyển; đến hạn mới trả nhà thầu. Hai nghĩa vụ tách biệt, không vẽ khoản phải trả tự sinh tiền.
- **s18/s21:** bên cho vay có nhãn riêng, không tái dùng khách mua nhà; vay mới tăng tiền và tăng nghĩa vụ. Nếu minh họa vay mới trả cũ, trả xong nợ cũ nhưng nợ mới vẫn hiện.
- **s20:** kéo ngày thu tiền sang phải, giữ nguyên hạn trả, cho thấy thiếu tiền tại hạn; giá trị tòa nhà không tự đổi thành tiền. Quay lại tư liệu công trình có liên hệ với ví dụ, không gán là dự án Vingroup thiếu tiền.

Không logo, wordmark, watermark trong crop dùng đầu ra, kể cả bìa báo cáo; vẫn giữ header/kỳ/dòng chứng cứ đủ xác định. Không xóa watermark tác giả để dùng một nguồn không phù hợp. Đây là tiêu chí kiểm sau, chưa có crop được duyệt trong review này.

## P1-5 — Payoff chưa trả lời trực tiếp câu “tiền trả nợ từ đâu?”

**Vị trí:** s23 dòng 75, sau s19 và s20–s22.

Kết hiện lặp lại ba câu hỏi thay vì trả lời câu nguồn tiền đã hứa ở s01. Có thể chốt từ các dữ kiện vừa chứng minh mà không truy vết từng đồng hoặc kết luận đủ tiền trả nợ.

**Thay toàn lời s23 bằng:**

> Vậy tiền ở đâu? Trong kỳ này, tiền kinh doanh dương và hoạt động tài chính bổ sung tiền; đồng thời, đầu tư và trả gốc lấy tiền ra. Báo cáo cho thấy các dòng đó, chưa cho biết từng đồng dùng trả khoản nợ nào. Còn gần bảy mươi sáu tỷ mỗi ngày là bình quân chi phí lãi vay và phí phát hành. Khi gặp một tiêu đề như vậy, bạn hỏi ba điều: đang nói chi phí hay tiền đã trả? Tiền đến từ đâu? Và có về kịp ngày phải trả không?

Không cho “trả gốc” thành một bước trừ thêm trong cầu s19 nếu bước tài chính đã là số thuần. Cầu phải dùng tổng CFF **53.903,711 tỷ**, nếu cần số, không thay bằng chênh hai dòng vay **52.308,961 tỷ**. Cầu hiện chỉ gọi tên nhóm, chưa sai; đừng thêm số chỉ để lấp màn hình.

## P2 — sửa nhỏ và chỉ dẫn cue, không chặn các take khác

- **s17:** thay “tiền trả nợ gốc” bằng “tiền trả nợ gốc vay”. Dòng 78.157,850 tỷ không bao gồm dòng trả gốc thuê tài chính riêng. Không cần thêm một câu caveat dài nếu đã gọi đúng dòng.
- **s20:** thay “dùng dự phòng” bằng “dùng tiền dự trữ”; “dự phòng” dễ bị hiểu là bút toán kế toán có thể chi ra. s21 thay “khoảng đệm sẽ mỏng đi” bằng “tiền dự trữ dễ cạn hơn” nếu vẫn cần câu kết.
- **s14:** thay “đóng góp … vào phần điều chỉnh dòng tiền” bằng “làm tăng dòng tiền kinh doanh khi tính theo cách của báo cáo”. Tiếp đó nói “Khoản này đã nằm trong tổng tiền kinh doanh, không cộng thêm lần nữa.” Không nói toàn bộ là nợ quá hạn hoặc ứng trước khách hàng.
- **Tiêu đề:** sửa khoảng trắng `HƠN75TỶ`, `THUỘC6T2025`; các label viết hoa dài ở s11 có thể rút thành `GHI NHẬN ≠ TIỀN CÒN LẠI` để giảm tải. Không coi đây là bằng chứng cỡ chữ render đã đạt.
- **Cú:** file đã có 11 pose ID khác nhau; không ghi “thiếu đa dạng pose”. Chưa kiểm chúng có đúng ảnh supplied hoặc được renderer gọi. Giữ lớp cú liên tục; đổi pose ở câu hỏi/phát hiện/kết luận, không mỗi cue và không bob thay cho hành động.
- **SFX:** `cues` hiện là cụm lời, chưa phải danh sách âm thanh. Gợi ý pin: s03 “Dòng được khoanh” → nét bút; s07 “Đến tháng Bảy” → lật lịch rồi tiếng chuyển tiền khi tiền thật rời tài khoản; s12 hóa đơn tới hạn → tiếng đặt giấy; s15 tiền vào và vật tư tới dùng âm khác nhau; s20 ngày thu trượt → tiếng kéo lịch, dừng trước hạn trả. Không dùng tiếng tiền vào cho s10 ghi nhận tài trợ, không whoosh mọi cut. Cue peak theo word timing thật, không tự gán giây từ văn bản. Các câu sửa ở trên cần cập nhật lại pose/cue substring tương ứng.

## Chấm trong phạm vi kịch bản và giới hạn

Hook **6/10**: câu đầu có sức nặng nhưng chưa định danh/kỳ. Clarity **7/10**: cơ chế nối được, payoff còn thiếu đáp án trực tiếp. Truth **8/10 trong phạm vi đối chiếu CLAIMS**: số nói khớp, giữ “chủ yếu”, tách thu nhập/tiền, không trừ lãi hai lần; tên dòng và mapping chứng cứ cần chốt.

Readability trên điện thoại, motion, rhythm ở tốc độ thật, composition, continuity, sound sync: **unverifiable** vì không nhận timeline, take, hook sheet, frame hoặc mix; không bịa điểm số để đủ rubric. Không dùng nhận xét này làm technical QA hoặc user approval.

**Ưu tiên sửa:** hook → s09 → payoff; đồng thời pin số/crop và diễn biến trong shot plan trước khi dựng các cảnh đó. Cảnh yếu nhất ở cấp viết hiện tại là **s23**, vì chưa trả trực tiếp lời hứa nguồn tiền dù thân bài đã có dữ kiện. Sau một lượt sửa, kiểm lại đúng phần đổi và hash kịch bản mới; không coi file review này là chứng nhận cho phiên bản main sửa tiếp.

# Independent full-script review — Vingroup r02

Ngày đọc: 23/11/2026. **Decision: revision_needed.** Bản viết lại có một phát hiện đáng kể ở thuyết minh 34 và giữ được phần lớn ranh giới số liệu. Tuy nhiên, trục «hai lịch tài chính» xuất hiện quá muộn; nhiều đoạn vẫn dẫn người nghe đi qua các trang báo cáo thay vì theo một câu hỏi đang phát triển. Cần sửa các điểm cụ thể dưới đây. Đây là nhận xét độc lập của agent, không phải người dùng duyệt lời/phim và không tạo thêm bước xin phép.

## Phạm vi và bản đã đọc

Đã đọc toàn bộ `workflows/reference-video/vingroup_upgrade_content.py`: TITLE, QUESTION, THESIS, 31/31 UNITS u01–u31, 8 CHAPTERS và hàm `tts_text`. Lời trong `UNITS[].text` có **1.938 đơn vị tách bằng khoảng trắng**, không phải 1.938 từ tiếng Việt đã phân đoạn ngôn ngữ. Đã đọc toàn bộ `research/FACTS.md` của batch và trực tiếp mở/đọc `r02/references/note34-source.png`, trang in 81, cột sáu tháng kết thúc 30/06/2025. Không dùng cột so sánh 2024 làm số của kỳ này.

Định danh bản review:

- Script SHA-256: `d917bb1c464705a8398bf7e7d2c4199fbe7cadefad0dd06f0e92d19aa01fc751`.
- FACTS.md SHA-256: `f7249c4ab3b6fcc73198c117ec451968681a4ac10ee001da926a79ce5635a518`.
- note34-source.png SHA-256: `7c9fe77f1796d341edc339d9633926c90cc570109fb755137e4a88e6ddee6358`.

Đã đối chiếu thêm [trang công bố chính thức năm 2025 của Vingroup](https://www.vingroup.net/quan-he-co-dong/bao-cao-tai-chinh/2025): mục hợp nhất soát xét ghi 29/08/2025 và liên kết bản báo cáo tương ứng. Trình xem web chỉ trả giao diện; số chi tiết trong review lấy từ hồ sơ primary-source đã lưu và ảnh thuyết minh được mở trực tiếp, không nhận là vừa kiểm lại từng trang PDF trực tuyến. Không mở rộng thành nghiên cứu dự báo hay khuyến nghị đầu tư.

Chỉ tạo báo cáo này. Không sửa content, AGENTS, workflow, hình, editorial-map, không chạy TTS hoặc render. Không đánh giá giọng/nghe liên tục hay hình dựng chưa có.

## Những điểm nhận giữ

- **u05–u09:** tách được ba đại lượng 75,8 / 69,9 / 66,8 tỷ/ngày; chỉ rõ bình quân khác lịch thanh toán, và ví dụ tháng sáu/tháng bảy không được dùng làm đối chiếu toàn bộ chênh lệch. Đây là cơ sở đúng cho lời hứa ở mở đầu.
- **u12–u13:** phát hiện lợi nhuận khác và thu nhập tài trợ tạo được một bước ngoặt có chứng cứ, tốt hơn việc chỉ đọc số lợi nhuận sau thuế. Từ **«chủ yếu»** trong u13 cần giữ nguyên nghĩa.
- **u15:** nội dung phân biệt chỉ tiêu hoạt động kinh doanh thuần với EBIT và kết quả một mảng là đúng. Nên chuyển thông tin này sát lần đầu đọc số âm ở u12.
- **u17–u19:** giữ cảnh báo không trừ lãi vay hai lần khỏi CFO; phân biệt đóng góp vốn lưu động với lợi nhuận, không cáo buộc trả chậm; mô hình nhận tiền trước có đánh dấu minh họa.
- **u21, u24, u26:** không coi vay mới là toàn bộ nợ tăng, tổng nợ phải trả là toàn bộ nợ tính lãi, hay tái cấp vốn tự thân chứng minh nguy hiểm.
- **u25:** «một bên lùi mà bên kia không lùi» là câu cơ chế dễ hiểu nhất bài. Nên đưa hình dung này lên sớm rồi phát triển nó bằng các phát hiện thật.
- **u28, u31:** giữ mốc lịch sử và kết editorial/đăng ký vừa phải, không có CTA mua hàng.

## Các sửa đổi ưu tiên

### 1. Đưa kỳ lịch sử và hai lịch lên ngay mở đầu; thu hẹp lời hứa của tiêu đề

TITLE hiện là «75 tỷ tiền lãi mỗi ngày — tiền trả lãi đến từ đâu?», còn u01 nói «Nếu mỗi ngày phải gánh…». Dù u04/u07 sửa nghĩa về sau, người nghe vẫn có thể giữ ấn tượng hóa đơn tiền mặt hôm nay. u04 và tên phần 1 còn gọi «chiếc hóa đơn», trái với điều u07 muốn giải thích.

Đề xuất TITLE: **«Vingroup: 75 tỷ/ngày được tính thế nào, tiền đến hạn lấy từ đâu?»**; ảnh/title nên kèm **«6T2025 • lãi vay + phí phát hành»**, không để chú thích lịch sử chỉ xuất hiện sau phần giới thiệu.

Lời mở có thể gọn như: «Lấy chi phí lãi vay và phí phát hành của Vingroup trong nửa đầu năm 2025 chia đều, mỗi ngày là gần 76 tỷ đồng. Nhưng tiền không rời tài khoản theo phép chia ấy. Một bên là lịch tiền về, một bên là lịch phải trả. Hai lịch ấy gặp nhau bằng cách nào?» Đây là đề xuất thay lời, chưa áp dụng vào file.

u02 nên giữ khu đô thị/nhà máy nhưng bỏ khẳng định tuyệt đối «ngân hàng không nhận một tòa nhà». Nói «Tòa nhà có giá trị vẫn không tự biến thành tiền đúng ngày đến hạn» đủ cho cơ chế, không lấn sang khả năng xử lý tài sản/thỏa thuận với ngân hàng. u04 đổi «chiếc hóa đơn» thành «con số bình quân»; tên phần 1 cũng đổi tương ứng.

Hiện **1.492/1.938 đơn vị khoảng trắng, khoảng 77% lời**, đã trôi qua trước u25 mới nêu trọn «hai lịch». Đây phải là sợi dẫn xuyên bài, không chỉ phép ví von ở chương áp chót. Sau u07 đặt lịch ghi nhận cạnh lịch thanh toán; u19 thêm nghĩa vụ giao hàng/hóa đơn; u22/u26 cho thấy vốn mới đổi lịch nghĩa vụ, không xóa lịch ấy.

### 2. Giữ bước ngoặt Note 34 nhưng chặn suy diễn từ thu nhập sang tiền mặt

Đối chiếu ảnh thuyết minh và FACTS; bảng sau dùng **tỷ đồng**, đã chia các số gốc triệu đồng cho 1.000:

| Chỉ tiêu 6T2025 | Tỷ đồng | Kết luận được phép dùng |
|---|---:|---|
| Lỗ thuần từ hoạt động kinh doanh | −9.005,567 | Chỉ tiêu hợp nhất theo mẫu này đã gồm thu nhập/chi phí tài chính; không phải EBIT hay lỗ riêng bán xe. |
| Thu nhập từ tài trợ, Note 34 | 23.011,492 | Thuyết minh nói **chủ yếu** là tài trợ không hoàn lại từ Chủ tịch HĐQT cho Công ty VinFast theo thỏa thuận tài trợ vốn. |
| Tổng thu nhập khác | 24.042,668 | Rộng hơn khoản tài trợ. |
| Chi phí khác | 3.878,178 | Phải tính khi đi từ thu nhập khác sang lợi nhuận khác. |
| Lợi nhuận khác | 20.164,490 | 24.042,668 − 3.878,178. Không phải tên khác của 23.011,492. |
| Lợi nhuận trước thuế, phép cộng hai dòng | 11.158,923 | −9.005,567 + 20.164,490; chưa phải lợi nhuận sau thuế. |
| Lợi nhuận sau thuế hợp nhất | 4.539,802 | Số cuối bảng, khác lợi nhuận thuộc cổ đông công ty mẹ. |

u13 hiện mô tả nguồn tài trợ đúng. u14 «nguồn lực thật» cũng không tự nó là sai, nhưng đi tiếp sang «tiền trong két» ở u16 có thể khiến người xem hiểu rằng toàn bộ 23.011 tỷ là tiền mặt đã nhận và đang nằm sẵn để trả lãi.

**Bổ sung ngay u14 hoặc cầu u14→u16:** «Khoản này giúp giải thích kết quả được ghi nhận. Còn đã nhận tiền khi nào, cuối kỳ còn bao nhiêu và đã dùng vào đâu thì phải đối chiếu thêm; riêng dòng thu nhập này chưa cho biết.»

Không gọi toàn bộ khoản tài trợ là tiền riêng sẵn trong tài khoản Chủ tịch hoặc tiền mặt còn sẵn của VinFast/Vingroup. Không nối mũi tên 23.011 tỷ → một kỳ lãi, một nhà máy hay khoản vay cụ thể. Không đồng nhất cụm «thỏa thuận tài trợ vốn» trong thuyết minh với việc cả khoản được phân loại thành lưu chuyển tài chính trên báo cáo dòng tiền. Không suy từ «chủ yếu» thành «toàn bộ».

Không lấy PAT trừ thẳng 23.011,492 rồi tuyên bố lợi nhuận sau thuế «nếu không có tài trợ»; đó còn là bài toán thuế và các điều kiện khác chưa được lập. Chỉ cần cho thấy nguồn hình thành lợi nhuận khác và giới hạn của kết luận.

### 3. Đừng để số âm của hợp nhất bị hiểu thành lỗ bán hàng/EBIT

u12 đọc số âm; đến u15 mới giải thích phạm vi, sau khi u13–u14 đã kéo người nghe sang xe và «bán hàng đang tự nuôi». Khoảng cách ấy dễ tạo phép đối lập sai: bán xe lỗ 9.006 tỷ, Chủ tịch bù 23.011 tỷ, còn lãi 4.540 tỷ.

Đặt một câu ngay u12: **«Đây là kết quả hợp nhất đã tính cả thu nhập và chi phí tài chính, chưa nói riêng mảng ô tô.»** Giữ nhãn đúng của báo cáo trên hình. Rút u15 thành cầu sang tiền thay vì đọc lại toàn bộ lời cảnh báo.

u11 cần báo trước đang kiểm nguồn lợi nhuận, chưa trả lời được tiền trả lãi: «Trước khi lần theo tiền, thử xem khoản lãi cuối bảng được tạo ra thế nào.» Không để câu hỏi «kiếm tiền ở đâu» được trả lời bằng PAT rồi chỉ rất lâu sau mới phân biệt hai việc.

### 4. Cầu lợi nhuận → dòng tiền → huy động phải có kết quả mới

u16 có thể bắt đầu bằng hệ quả của phát hiện vừa rồi: **«Vậy lợi nhuận dương có thể chứa một khoản hỗ trợ lớn. Còn tiền thực có về kịp ngày phải trả không? Muốn trả lời, phải sang dòng tiền.»** Câu này vừa chốt chương tài trợ vừa mở chương hai lịch; đỡ cảm giác «bây giờ sang trang tiếp».

u20 có cầu tốt: CFO dương nhưng nhỏ hơn dòng đầu tư thuần âm. Giữ so sánh tổng hợp, không nói mọi khoản đầu tư đều là xây nhà máy. u22 đổi câu mang tính gán công dụng «Vốn vay giúp doanh nghiệp tiếp tục đầu tư» thành **«Vay mới bổ sung tiền, đồng thời tạo thêm hạn trả. Bảng tổng hợp chưa chỉ ra khoản vay nào đã đi vào dự án nào.»** Có thể nói vai trò vốn vay ở mức cơ chế, nhưng không minh họa thành truy vết nguồn–đích đã được chứng minh.

u23 hứa «cây cầu phải khép kín» nhưng lời chỉ cho tiền đầu/cuối. Hình khi dựng phải dùng đủ **42.582,366 + 70.748,727 − 93.033,873 + 53.903,711 + 558,894 = 74.759,825 tỷ**. Không dùng chênh vay–trả gốc **52.308,961 tỷ** ở u21 thay cho toàn bộ lưu chuyển tài chính **53.903,711 tỷ**; số sau còn có các dòng khác. Không cần đọc tất cả số lẻ thành lời: lời nêu cơ chế, hình cho người xem kiểm.

u30 cần sửa vì «lợi nhuận và tiền đang đến từ bán hàng, hỗ trợ hay huy động vốn» dễ đưa vay mới thành nguồn lợi nhuận. Đề xuất tách câu hỏi thứ hai: **«Lợi nhuận được tạo ra bởi khoản nào? Còn tiền thực thu đến từ hoạt động nào?»** Huy động vốn là nguồn tiền, không tự là doanh thu/lợi nhuận. Khoản tài trợ trong Note 34 có ghi nhận thu nhập, nhưng không được từ đó áp một phân loại dòng tiền khi chưa đối chiếu.

### 5. Bớt giọng đọc bài giảng và bớt phép ví von đổi cảnh

Hiện có học phí (u07), tháng sáu/tháng bảy (u09), vốn hóa công trình (u10), bán chịu/Chị Tằn (u16), công trình nhận trước (u19), hai cửa (u21), cây cầu (u23), hai lịch (u25), Cô Năm (u26), nhà và học phí (u27). Nhiều ví dụ đều giải thích cùng một độ lệch thời gian. Người xem phải làm quen lại bối cảnh thay vì thấy cùng một tình huống phát triển.

Giữ **công trường + hai lịch** làm khung. Giữ ví dụ tháng sáu/tháng bảy vì nó giải thích đúng thời điểm. Rút ví dụ học phí u07, bỏ hoặc nhập u27 vào chốt u25 vì nó lặp u02 và u16. Nếu cần đối thoại, chỉ giữ một nhân vật có mặt từ trước; Cô Năm xuất hiện ở u26 chỉ để hỏi một câu hiện chưa có đời sống hay hệ quả riêng. Có thể để người dẫn hỏi thẳng, không bắt buộc thêm vai diễn.

u03 đổi giọng «mình/chúng tôi» thiếu nhất quán và «tổng hợp từ nhiều nguồn» quá chung khi bằng chứng chính là báo cáo hợp nhất soát xét. Có thể rút thành: «Mình là Cú Đèn của Sự Thật Ẩn Giấu. Mình đọc từ báo cáo hợp nhất soát xét sáu tháng đầu năm 2025; đây là góc nhìn giải thích, không phải lời khuyên đầu tư.» Giữ tên/giới thiệu theo brief; không mở thêm yêu cầu xác minh thương hiệu.

u06 «chữ phí… không phải đồ trang trí», u11 «câu hỏi đáng tiền», u12 «đúng câu chuyện quan trọng nhất» là lời dẫn đánh giá thay cho phát hiện. Có thể thay bằng thông tin trực tiếp: «Trong số đó có cả phí phát hành. Tách riêng ra, lãi vay bình quân còn khoảng 69,9 tỷ/ngày.» Phần nhấn nên dành cho bất ngờ ở Note 34.

u10 hữu ích nhưng đang làm nhánh phụ trước pivot chính. Rút ngắn, đánh dấu đây là một cơ chế khác; tránh để «còn một phần» nối sau u09 bị hiểu thành giải thích phần chênh chi phí–tiền đã trả còn lại. Đề xuất: «Ngoài các khoản đã vào chi phí kỳ này, báo cáo còn nêu khoảng 1.153 tỷ chi phí đi vay được vốn hóa vào tài sản. Điều đó không tự cho biết tiền đã trả lúc nào.»

### 6. Hình thật phải làm rõ vật và hành động, không thay bằng ảnh tài chính chung

Review này chỉ thấy `media`/`visual`/`cues`, chưa có bản dựng hoặc ánh xạ file nguồn theo từng mệnh đề. Vì vậy **chưa thể kết luận đã giải quyết phàn nàn thiếu ảnh thật**. Có nhiều tag ảnh không đồng nghĩa hình khớp lời; các unit chỉ có `visual` cũng không tự chứng minh rằng sẽ thiếu ảnh.

| Cụm | Hình cần làm việc gì | Cách dễ sai cần tránh |
|---|---|---|
| u01–u02 | Khu đô thị/nhà máy thật, nhận diện được nguồn; chuyển từ tài sản sang ngày thu/ngày trả. | Tiền giấy, tòa nhà chung chung và đồng hồ trang trí không có nghĩa vụ cụ thể. |
| u04–u10 | Trang báo cáo đúng kỳ, khoanh đúng dòng; lịch chi phí và lịch trả thay trạng thái đúng lời; công trình thật chỉ hỗ trợ cơ chế vốn hóa. | Giả giao diện báo cáo, dựng 75,8 tỷ như lệnh trừ tài khoản hàng ngày. |
| u12–u15 | Dùng **note34-source.png** làm chứng cứ chính: đúng cột 2025, dòng 23.011.492 triệu đồng, rồi chú thích «chủ yếu…». Có thể dùng ảnh/footage VinFast để xác định chủ thể. | `media=['car']` một mình không chứng minh tài trợ; xe chạy không thay được chứng cứ nguồn lợi nhuận. Không vẽ túi tiền cá nhân → trả lãi. |
| u17–u19 | Dòng CFO và khoản phải trả trên báo cáo; mô hình một công trình có thu trước, giao sau và hóa đơn đến hạn, ghi rõ minh họa. | Cảnh công nhân đứng chờ/nhà cung cấp đòi nợ hàm ý chậm trả chưa được chứng minh. |
| u20–u23 | Hình thật xác định tài sản/hoạt động, phép nối dòng tiền cho thấy tổng hợp; giữ riêng hai dòng vay/trả gốc và CFF thuần. | Mũi tên khoản vay cụ thể chảy vào nhà máy cụ thể; dùng tổng vay mới làm tiền còn lại. |
| u25–u30 | Trở lại **cùng** công trường/hai lịch: ngày thu dịch chuyển trong khi hạn trả đứng yên; người xem thấy khoảng lệch lớn lên. | Thêm một ảnh gia đình hoặc một nhân vật mới rồi chỉ kể lại cùng ý. |

Đây là chỉ dẫn review, không phải yêu cầu tải nguồn hay sửa hình trong tác vụ này. Khi chưa có ảnh/crop thực, không chấm visual relevance là accepted.

## Kết luận cho từng unit

«Accepted» dưới đây là nhận giữ phần lập luận được chỉ rõ, không đồng nghĩa toàn video được duyệt. «Revision» gồm sửa lời, chỗ đặt hoặc cam kết hình chưa đủ cụ thể.

| Unit / dòng nguồn | Quyết định | Nhận xét và hành động cụ thể |
|---|---|---|
| u01 / 9 | Revision | Gắn 6T2025 ngay câu đầu; giới thiệu hai lịch; đừng đặt giả định như khoản tiền mặt mỗi ngày. |
| u02 / 10 | Revision | Giữ tài sản khác tiền đúng hạn; bỏ khẳng định tuyệt đối ngân hàng không nhận tòa nhà. |
| u03 / 11 | Revision | Rút lời xin góp ý/khởi động; thống nhất đại từ; nêu nguồn chính cụ thể. |
| u04 / 12 | Revision | Giữ hợp nhất/soát xét; thay «hóa đơn» bằng bình quân lịch sử. |
| u05 / 13 | Accepted | Phép tính 13.716,558 ÷ 181 ≈ 75,8 đúng; lời đọc số đã làm tròn, focus giữ số chính xác. |
| u06 / 14 | Revision | Số và phân loại đúng; thay câu «đồ trang trí» bằng tách lãi/phí trực tiếp, tránh thêm tầng dẫn. |
| u07 / 15 | Accepted, rút | Giữ không thu đều mỗi ngày; bỏ ví dụ học phí nếu u09 và khung hai lịch đã đủ. |
| u08 / 16 | Accepted | 12.085,142/181 ≈ 66,8 đúng; có nêu khác phạm vi/thời điểm, không gán chênh lệch cho một lý do. |
| u09 / 17 | Accepted | Ví dụ thời điểm rõ và giới hạn được kết luận; dùng như một bước trên hai lịch. |
| u10 / 18 | Revision | Vốn hóa 1.153 tỷ đúng; rút nhánh phụ, tách khỏi lời giải chênh chi phí–cash. |
| u11 / 19 | Revision | PAT 4.539,802 làm tròn đúng, không trừ lãi hai lần; báo trước đây là kiểm nguồn lợi nhuận, chưa phải tiền trả lãi. |
| u12 / 20 | Revision | Hai số đúng; gắn phạm vi hợp nhất/đã gồm tài chính ngay lúc nêu số âm. |
| u13 / 21 | Accepted về facts | Giữ «chủ yếu», «không hoàn lại», đúng bên nhận; hình phải có Note 34, không chỉ cảnh xe. |
| u14 / 22 | Revision | Thêm giới hạn thu nhập ghi nhận ≠ chứng cứ tiền còn sẵn/dùng trả lãi; không quy toàn bộ cho một nguồn cá nhân. |
| u15 / 23 | Accepted về nghĩa, chuyển | Chống EBIT/segment conflation đúng; chuyển phần cốt lõi sát u12, phần còn lại thành cầu sang cash. |
| u16 / 24 | Revision | Nối từ phát hiện tài trợ sang lịch tiền thực; bỏ hoặc làm nhất quán vai Chị Tằn, đừng mở bối cảnh mới dài. |
| u17 / 25 | Accepted | CFO 70.748,727 làm tròn đúng, đã trừ cash interest/tax; giữ. |
| u18 / 26 | Accepted | 65.255,311 là điều chỉnh dòng tiền, không kết luận chậm trả. Có thể giải thích nghĩa vụ bằng ví dụ ngay sau. |
| u19 / 27 | Accepted | Ví dụ nhận trước/giao sau có nhãn minh họa và không nhận là toàn bộ cơ cấu khoản phải trả. |
| u20 / 28 | Accepted | CFI −93.033,873 làm tròn đúng, không chỉ capex; cầu sang huy động có lý do. |
| u21 / 29 | Accepted | Gross vay/trả gốc và chênh 52.308,961 đúng; giữ nhãn chỉ hai dòng, không thay CFF. |
| u22 / 30 | Revision | Giữ kết luận hai phía; không ngụ ý đã truy được vốn vay đến dự án đầu tư. |
| u23 / 31 | Revision về trình bày | Số đầu/cuối làm tròn phù hợp; cầu «khép kín» cần đủ CFF/FX trên hình, không đọc thành bảng dài. |
| u24 / 32 | Accepted, đổi cầu | Phân biệt liabilities với debt đúng; nối «lịch nào thuộc loại nghĩa vụ nào» thay mở thêm «một lỗi nữa». |
| u25 / 33 | Accepted, đưa lên sớm | Cơ chế mạnh; dùng lại như payoff sau khi hai lịch đã được giới thiệu từ đầu. |
| u26 / 34 | Accepted về cơ chế | Tái cấp vốn là cơ chế có điều kiện; bỏ vai mới nếu không có diễn tiến nhân vật, không nhận đây là truy vết giao dịch Vingroup. |
| u27 / 35 | Revision | Lặp u02/u07/u16; bỏ hoặc nhập một câu vào u25, không kéo sang chuyện gia đình mới. |
| u28 / 36 | Accepted | Không dùng 6T2025 như số hôm nay; FACTS đã ghi 9T2026 và khác trạng thái soát xét. Giữ caveat gọn. |
| u29 / 37 | Revision | Kết bằng câu trả lời hai lịch và nguồn tiền tổng hợp; «quy mô chi phí vốn» quá rộng, nên «chi phí lãi vay và phát hành ghi nhận trong kỳ». |
| u30 / 38 | Revision | Tách câu hỏi nguồn lợi nhuận và nguồn tiền; huy động vốn không tự tạo lợi nhuận. |
| u31 / 39 | Accepted | CTA hỏi trang muốn đọc tiếp ăn nhập nội dung; giữ callback đèn sau khi hook đã được trả lời. |

## Caption và TTS phonetic: kết quả kiểm

**Accepted ở cấp text của file này.** Lấy trực tiếp `UNITS[].text` theo thứ tự u01→u31; áp dụng đúng thân hàm `tts_text` hiện có, không gọi engine hay provider. So sánh từng câu sau phép thay tên ngược lại:

- **31/31 unit** giữ nguyên thứ tự; **125/125 câu** giữ nguyên nội dung và thứ tự sau chuẩn hóa đúng hai tên riêng. Ranh giới câu trong phép kiểm là khoảng trắng sau `.`, `?`, `!`; không phải căn chỉnh phoneme hoặc timestamp.
- TTS chỉ đổi `Vingroup` → `Vin-grúp` **5 lần**: u01, u09, u11, u17, u19; `VinFast` → `Vin-phát` **2 lần**: u04, u13.
- Có **7 unit đổi cách viết tên**, 24 unit còn lại đồng nhất nguyên văn. Dấu câu và toàn bộ phần còn lại giữ nguyên. Đảo hai phép thay thu được đúng nguyên văn caption; không có chèn câu/bỏ câu/đảo câu.
- Caption cần lấy `text` nguyên bản, không lấy chuỗi phonetic; `focus` là nhãn hình, không phải bản phụ đề đầy đủ và không phải câu phải khớp nguyên TTS.

Trong các Python/TS/TSX/MJS/JSON đã tìm ở `workflows/reference-video`, chưa có consumer khác tham chiếu `vingroup_upgrade_content`/`tts_text`; lần kiểm này chưa có caption/TTS export của r02 để kiểm đường đi thực tế. Vì vậy kết quả chỉ xác nhận **hàm chuyển chữ trong script** giữ sentence order. Không xác nhận phát âm VinFast có tự nhiên hay không, audio sinh ra đủ chữ, phụ đề đã được nối đúng take, hoặc thời gian hiện phụ đề. Không chạy TTS để lấy bằng chứng ngoài phạm vi.

## Chấm sáu chiều và bàn giao

| Chiều | Quyết định | Bằng chứng cụ thể |
|---|---|---|
| Structure | Revision | Câu hỏi dẫn qua các báo cáo còn nặng; hai lịch chỉ được gọi đủ ở u25 sau khoảng 77% lời. |
| Focus | Revision | u10 mở nhánh vốn hóa; u27 lặp minh họa tài sản/tiền; nhiều nhân vật mới không có hệ quả riêng. |
| Evidence | Revision | Số nền và u13 đúng; cần ranh giới cash ở u14, scope sớm ở u12, không gán vốn vay cho dự án ở u22. |
| Progression | Revision | u12→u13 và u20→u21 có phát hiện/cầu thật; u16 phải xuất phát từ phát hiện tài trợ, u24 cần nối với lịch nghĩa vụ. |
| Payoff | Revision | u29 trả được «con số chưa đủ kết luận», nhưng chưa chốt rõ nguồn tiền quan sát được và giới hạn không truy được đồng tiền nào trả khoản lãi nào; u30 còn gộp nguồn lợi nhuận và vay mới. |
| Spoken naturalness | Revision | Có câu đời thường tốt ở u25; u03/u06/u11/u12 và nhiều lớp «đừng/không phải/chưa thể» khiến văn đều như bài giảng. Rút lặp, để bằng chứng tự tạo bước ngoặt. |

Payoff đề xuất, không sửa vào content: «Trong nửa đầu năm 2025, tiền kinh doanh thuần dương, đầu tư thuần âm lớn hơn, còn hoạt động tài chính bổ sung tiền. Nhưng các dòng tổng hợp ấy chưa chỉ ra đồng tiền nào trả từng kỳ lãi. Vì vậy 75 tỷ/ngày cho thấy quy mô chi phí được ghi nhận; muốn biết có xoay xở được không, vẫn phải đặt nguồn tiền cạnh ngày nghĩa vụ đến hạn.» Gọi lại hai lịch ngay trên cùng công trường, rồi mới tới ba câu hỏi/CTA.

Ưu tiên thực hiện: (1) mở bài lịch sử + hai lịch; (2) u12–u16 scope/support/cash; (3) u22/u30 nguồn–đích và profit/cash; (4) rút ví von/nhân vật lặp; (5) gắn chứng cứ hình đúng mệnh đề và khép kín cash bridge. Không cần thêm kiến thức hay kéo dài để đủ thời lượng. **Bản hiện tại vẫn revision_needed; facts được nhận giữ ở trên không tự nâng phần lời/hình thành accepted.**

---

## Revision addendum — đọc lại toàn bộ bản 29 unit, 23/11/2026

**Quyết định mới: accepted cho nội dung lời kể để chuyển sang TTS. Remaining critical narration issues: none.** Quyết định này thay trạng thái `revision_needed` của bản 31 unit ở trên, chỉ áp dụng đúng bản có hash dưới đây. Không chạy TTS, không thay script, không sửa map hay trạng thái production. Đây là quyết định editorial của agent; không nhận là đã nghe audio, xem phim hay được người dùng duyệt thẩm mỹ.

Đã đọc lại toàn bộ TITLE/QUESTION/THESIS, 29 `UNITS[].text`, trường hình/cue, CHAPTERS và `tts_text`; không chỉ đọc các đoạn được báo là sửa. Unit còn giữ ID gốc: u01–u14, u16–u26, u28–u31; u15/u27 đã bỏ, không phải thiếu lời do lỗi xuất.

- Script SHA-256 mới: `6d3c4d7a5777f02b9a0513c0808a8586990203f73f24fa8a06aea7e30d5541c0`.
- **29 unit; 1.848 đơn vị khoảng trắng; 122 câu** theo cùng quy tắc tách câu sau `.?!`.
- Cơ sở facts vẫn là FACTS.md và ảnh Note 34 đã kiểm trong review đầu. Không phát sinh số liệu hoặc kết luận tài chính mới cần mở nghiên cứu bổ sung.
- **u03 giữ nguyên theo lựa chọn identity/sample intro của người dùng.** Không mở lại đề nghị rút intro, đổi đại từ hoặc thêm bước xác nhận thương hiệu; đây là quyết định đã được cung cấp, không phải critical issue.

### Các yêu cầu đã được giải quyết trong lời

| Phạm vi đọc lại | Quyết định và điều quan sát được |
|---|---|
| u01–u04 | Accepted. Câu đầu nêu kỳ 6T2025, chi phí lãi vay/phát hành và phép chia bình quân, lập tức phân biệt với tiền rời tài khoản rồi đặt hai lịch. u02 không còn khẳng định tuyệt đối về ngân hàng; u04 dùng «con số bình quân», giới hạn hợp nhất/soát xét rõ. Intro cố định được giữ theo brief. |
| u05–u09 | Accepted. Ba số bình quân vẫn phân biệt đúng; phần lãi/phí nói trực tiếp hơn. u07 bỏ ví dụ học phí, nối sang lịch ghi chi phí/chuyển tiền. u09 vẫn giới hạn ví dụ tháng sáu/tháng bảy, không nhận đã giải thích toàn bộ chênh lệch. |
| u10–u11 | Accepted. Vốn hóa được mô tả như đưa chi phí vay vào giá trị tài sản, không miễn phí/tha nợ. u11 báo rõ đang xem nguồn kết quả cuối bảng trước khi lần theo tiền; PAT và nguyên tắc không trừ lãi hai lần đúng. |
| u12–u14 | Accepted. Scope hợp nhất, gồm tài chính, không riêng ô tô đã xuất hiện ngay khi đọc số âm. Note 34 giữ «chủ yếu» và đúng tính chất tài trợ không hoàn lại/bên nhận. u14 nói rõ dòng thu nhập chưa cho biết lúc nhận, tiền còn lại hay công dụng. Không còn đường suy diễn tất cả tài trợ là tiền cá nhân sẵn có hoặc khoản tiền được gắn cho một nghĩa vụ cụ thể. |
| u16–u19 | Accepted. Chuyển sang dòng tiền xuất phát trực tiếp từ phát hiện tài trợ, không tự nhận PAT là tiền trả lãi. CFO đã trừ cash interest/tax; khoản phải trả không bị gọi thành lãi bán hàng hay chứng cứ trả chậm. Ví dụ công trình giữ nhãn minh họa. |
| u20–u24 | Accepted. Đầu tư thuần không bị thu hẹp thành một nhà máy; vay mới/trả gốc chỉ là hai dòng được so cạnh nhau. u22 trực tiếp bác truy vết vay–dự án từ bảng tổng hợp. u23 giữ cấu trúc tiền đầu kỳ → hoạt động → tỷ giá → tiền cuối kỳ. u24 xuất phát từ lịch nghĩa vụ, phân biệt total liabilities với khoản vay tính lãi. |
| u25–u26 | Accepted. Hai lịch trở lại như phần tổng hợp, không còn lần xuất hiện đầu tiên ở cuối bài. «Một bên lùi mà bên kia không lùi» giải thích được áp lực thời gian. u26 dùng lại Chị Tằn; tái cấp vốn là cơ chế có điều kiện, không bị gán thành kết luận giao dịch cụ thể của Vingroup. |
| u28–u31 | Accepted. Giữ caveat số cũ; u29 trả câu hỏi bằng CFO dương/CFI âm lớn hơn/tài chính bổ sung và giới hạn truy vết tiền, rồi gọi lại hai lịch. u30 đã tách nguồn lợi nhuận khỏi nguồn tiền thực thu. u31 CTA nối với trang báo cáo muốn đọc tiếp và callback đèn. |

Sáu chiều editorial hiện **accepted ở cấp script**: structure có hai lịch ngay đầu; focus bớt nhánh/nhân vật lặp; evidence giữ scope và giới hạn support/cash; progression có cầu Note 34 → dòng tiền → nguồn vốn → hạn trả; payoff trả được hook trước CTA; spoken naturalness đủ tự nhiên để tạo take mới. Không đồng nghĩa mọi câu đều hết khả năng trau chuốt, và không dùng nhãn này thay việc kiểm giọng hay hình.

### Precision và cash bridge — áp dụng chỉ dẫn mới của parent

**Nhận dùng số làm tròn như lời nói.** Đề nghị cũ đọc/caption thêm số lẻ hoặc đưa phương trình chính xác đầy đủ vào video không còn là yêu cầu của review này. Dữ liệu chính xác, nguồn và phép đối chiếu giữ ngoài video. Không cần sửa lời để đọc thêm số chỉ nhằm khớp nguồn nhiều chữ số.

- Full-sentence captions theo nguyên lời; nhãn số ở hình chỉ dùng mức làm tròn/giá trị thực sự đã đọc. Ví dụ u05 đọc khoảng **13.717 tỷ**, không lấy `focus` cũ **13.716,558 tỷ** làm nhãn mới; u13 đọc **hơn 23.000 tỷ**, không thêm **23.011 tỷ**; u20 đọc **khoảng 93.000 tỷ**, không thêm **93.034 tỷ**. u01 nói **gần 76 tỷ**, còn **75,8 tỷ** được đọc rõ ở u05/u29: dùng theo đúng đoạn, không đưa độ chính xác của đoạn sau lên thay câu đang nói.
- u23 đọc khoảng **42.600 tỷ** và gần **74.800 tỷ**: bridge có thể cho hai nhãn này và các bước có tên «kinh doanh / đầu tư / tài chính / tỷ giá» theo lời. Không bắt thêm số chưa đọc cho từng bước, không trình bày như phương trình exact nếu chỉ có nhãn làm tròn và bước định tính. Hình dạng/số dài của thanh không được giả tạo độ chính xác chưa có nhãn.
- Nếu dùng lại chênh vay–trả gốc **khoảng 52.309 tỷ** đã đọc ở u21, nhãn phải giữ rõ là chênh **hai dòng vay/trả gốc**. Không đặt nó dưới tên toàn bộ «tài chính bổ sung» trong u23; đó là tổng khác. Không cần thêm số CFF chưa được đọc để giải quyết việc này: có thể để bước tài chính định tính.
- TITLE vẫn dùng cách gọi «75 tỷ tiền lãi». Với opening đã sửa, đây không còn critical issue của narration. Khi dùng tiêu đề tách khỏi lời, nên giữ qualifier ngắn **6T2025 • lãi vay + phí phát hành** để tránh hình bìa/title đứng một mình mang nghĩa tiền lãi trả hàng ngày hiện tại. Không cần thêm câu vào take vì u01/u04 đã nói rõ.

Các `focus` cũ là metadata cần parent thay/override khi dựng, không phải nguồn caption ưu tiên hơn lời. Tôi chưa chỉnh các trường đó theo phạm vi review-only.

### Hai cue cũ còn sót — sửa khi dựng, không ảnh hưởng take

Kiểm từng cue như một chuỗi con của `text` hiện tại phát hiện đúng hai cue không còn trong lời:

1. **u07:** `Giống học phí` đã bị bỏ khỏi narration. Đổi cue dựng sang `lịch ghi chi phí` hoặc `lịch chuyển tiền`.
2. **u22:** `một lịch nghĩa vụ` không còn trong narration. Đổi sang `tạo thêm hạn trả` hoặc `hai lịch`.

Không để bộ căn thời gian đi tìm hai phrase cũ rồi đoán timestamp. Đây là lỗi metadata cần sửa trước animation/cue alignment, **không phải yêu cầu thu lại hay chặn tạo TTS từ text đã review**. Các cue còn lại đều tồn tại nguyên văn trong unit tương ứng.

u10 vẫn có thể mượt hơn nếu thay «Còn một phần…» bằng «Ngoài các khoản đã ghi vào chi phí…» để bớt cảm giác nối phần chênh lệch. Đây là polishing tùy chọn, không remaining critical: u09 đã nói không có đối chiếu toàn bộ, u10 không khẳng định vốn hóa bằng chênh expense/cash và không cộng khoản vốn hóa vào cash paid. Không yêu cầu viết thêm caveat dài.

### Caption–TTS kiểm lại cho bản mới

**Accepted: 29/29 unit, 122/122 câu giữ cùng thứ tự và nội dung**, sau khi đảo hai phép viết tên riêng. Đã áp dụng thân hàm `tts_text` hiện tại trong một namespace cục bộ, không gọi provider/engine:

- `Vingroup` → `Vin-grúp`: 5 lần tại u01/u09/u11/u17/u19.
- `VinFast` → `Vin-phát`: 2 lần tại u04/u13.
- Tổng 7 unit có thay chữ phát âm, 22 unit còn lại đồng nhất nguyên văn. Số tiền, dấu câu, câu cố định của intro và thứ tự unit không bị thay đổi. Khoảng ID u15/u27 là do xóa unit có chủ đích, không được tự chèn nội dung cũ để lấp số.

Kết quả là kiểm văn bản đầu vào, không chứng nhận audio đã phát âm đúng, đủ câu hoặc phụ đề đã căn thời gian đúng. **Có thể dùng bản text theo hash này cho TTS; không còn critical editorial/factual correction cần chờ.** Hình thật/ảnh chứng cứ và các nhãn/cue nói trên vẫn cần được kiểm ở công đoạn dựng; không nhận là phàn nàn về hình đã được giải quyết chỉ từ script.

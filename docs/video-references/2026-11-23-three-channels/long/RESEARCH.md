# Lóng — nghiên cứu mới cho bản sửa Vingroup

Ngày 23/11/2026. Phạm vi chỉ kênh **Lóng**. **Bài học chính: dùng một nghịch lý kinh doanh để dẫn người xem qua các phát hiện; tư liệu thật cho thấy hoạt động, còn 2D giải thích quan hệ mà tư liệu không tự thể hiện.** Việc tăng số ảnh hoặc đổi hiệu ứng không thay được mạch nguyên nhân–hệ quả.

Đây là nhận định biên tập từ ba transcript hoàn chỉnh và hình chọn mẫu, không phải kết quả đo retention. Không kế thừa tuyên bố “đã nghiên cứu 12 video” nếu chưa kiểm bằng chứng tương ứng. Không sửa phim, workflow, giọng hoặc AGENTS trong tác vụ này.

## 1. Danh tính kênh và nguồn chính

Kênh gốc: [Lóng / @Longngghienn](https://www.youtube.com/@Longngghienn), channel ID **`UCF-8rX3Rg44mnz5sPz3Mnlg`**. Ngày nghiên cứu, `yt-dlp` lấy mới danh sách `/videos` và metadata từng video trực tiếp từ YouTube: tên Lóng, handle, ID và cờ `channel_is_verified=true` khớp ở cả ba video. Metadata TCG lưu từ 13/11 cũng khớp ID. Đây là các URL đăng trên chính kênh đã xác minh, không phải chọn bản repost qua tên giống nhau.

| Video gốc | Ngày đăng trong metadata | Thời lượng metadata watch-page | Lý do chọn |
|---|---|---|---|
| [Người Việt thống trị ngành Nail ở Mỹ như thế nào?](https://www.youtube.com/watch?v=hHKah11CH_c) | 17/11/2026 | 1.066 giây / 17:46 | Nguồn gốc → mạng lưới → quy trình/giá → cạnh tranh → thích nghi; gần OVA6 về đề tài nhưng là video khác. |
| [Tại sao bạn không bao giờ lời khi ăn buffet?](https://www.youtube.com/watch?v=kOAFJKXNt2g) | 26/08/2026 | 834 giây / 13:54 | Cách biến chi phí, bình quân, biên lợi nhuận và rủi ro thành câu chuyện nhìn thấy được. |
| [Vì sao 1 thẻ bài TCG lại đắt giá đến thế?](https://www.youtube.com/watch?v=gNznfzAUiLw) | 15/10/2026 | 1.052 giây / 17:32 | Tái sử dụng toàn caption cũ, kiểm hình bằng media tải mới; học cách chuyển từ số lớn sang cơ chế và điều kiện. |

Danh sách kênh mới trả 1.067 giây cho Nail và 1.053 cho TCG, lệch một giây so với metadata watch-page; giữ cả hai ở `sources.json`, không tự gọi đây là thời lượng chính xác tới frame. Tiêu đề tiếng Việt trong bảng lấy từ metadata từng video, vì danh sách `/videos` có trả tiêu đề dịch tiếng Anh. Không lấy lượt xem/subscriber từ trang thống kê ngoài để suy ra chất lượng hay khán giả.

**Phân biệt bắt buộc:** Nail của Lóng `hHKah11CH_c` dài khoảng 17m47 là nguồn nghiên cứu lần này. Nó không phải video OVA-6 khoảng 9m10 người dùng cung cấp. Nghiên cứu Lóng không tự hủy yêu cầu nhận diện OVA6/cú của phim hiện tại.

## 2. Đã kiểm gì, chưa kiểm gì

- Đã đọc `docs/video-references/2026-11-13-user-samples/PLAYBOOK.md` và `gNznfzAUiLw/script-pattern.md`. Đã đọc lại **toàn bộ 595 dòng transcript TCG**, không chỉ bản playbook; dùng `transcript.txt`, `transcript.json`, metadata và receipt cũ để truy nguồn.
- Kho 13/11 còn caption/metadata/analysis nhưng **không còn `reference.mp4` và contact sheet tại đường dẫn hồ sơ ghi**. Do đó không nhận lại tuyên bố “đã xem toàn bộ ảnh” hoặc “full decode passed” như kết quả của tác vụ hiện tại. Mã hash cũ mô tả bytes cũ, không phải hash bản tải mới.
- Nghiên cứu online mới: tìm kênh/video bằng web; mở YouTube bằng web tool bị throttled ở watch-page, còn trang kênh chỉ trả footer. `python -m yt_dlp` **2026.10.26** lấy được metadata trực tiếp và caption tự động tiếng Việt cho Nail/buffet. Đã đọc đầy đủ **628 dòng Nail, 482 dòng buffet**.
- Do thiếu media cũ, tải bản video-only 360p format 230 của ba URL gốc để kiểm hình. Dùng OpenCV/Pillow tạo **12 contact sheet, 144 ảnh mẫu**; đã mở cả 12 bằng `view_image`. Mỗi video có 4 cửa sổ, mỗi cửa sổ 12 frame cách nhau 5 giây. Danh mục mốc ở `evidence/visual-samples.json`.
- `yt-dlp` báo định dạng HLS có thể là MPEG-TS trong tên `.mp4`; OpenCV seek có cảnh báo reference-picture. Ảnh mẫu đã mở cho thấy nội dung nhận ra được; **không chạy kiểm giải mã đầy đủ, không bảo đảm mốc cắt chính xác tới frame**. Mốc dưới là gần đúng theo caption và vị trí seek, không phải đo timing âm vị/cut chính xác.
- Chưa xem/nghe AV liên tục, chưa nghe giọng/SFX, chưa kiểm độc lập mọi con số/y học/lịch sử/pháp lý trong lời nguồn. Không kết luận accent, tốc độ đọc thực tế, mix hay cảm xúc từ caption. Không biết retention, doanh thu, chân dung khán giả, conversion hoặc ý đồ riêng của tác giả.

`sources.json` lưu URL, ngày, thời lượng, ID kênh, hash metadata/caption/media/sheet, nguồn cũ được dùng và giới hạn. `evidence/` chỉ là tài liệu nghiên cứu; **không có quyền mặc định đưa footage, nhân vật, nhạc hay watermark của Lóng vào phim mới**.

## 3. Nail — ưu thế ban đầu trở thành sức ép

**Toàn mạch từ transcript:** 00:00–01:04 nhận diện đời thường, quy mô, câu hỏi nguồn gốc và độ dễ kiếm tiền; 01:04–03:12 đào tạo nhỏ và truyền nghề; 03:12–05:32 chuyển giá/quy trình thành tần suất mua; 05:32–07:15 hệ sinh thái hỗ trợ; 07:15–08:39 quy mô và phạm vi thống kê; 08:39–12:06 cạnh tranh, lao động, hóa chất/điều kiện; 12:06–13:34 tiền trong cộng đồng; 13:34–14:50 cú sốc COVID; 14:50–17:07 thay thế và khác biệt dịch vụ; 17:07–cuối tóm lại và CTA. Đây là bản đồ biên tập từ lời, không phải chapter chính thức.

| Mốc cụ thể | Quan sát mới và vai trò |
|---|---|
| **00:00–00:19** | Lời dựng tình huống lái xe qua khu mua sắm rồi vào tiệm nghe tiếng Việt. Ảnh 00:00/05/10 cho thấy phố, xe và biển nail; 00:15 là hai nhân vật trong salon. Mở bằng nơi và hành vi thay vì định nghĩa kinh tế. |
| **00:20–00:55** | Từ tỷ lệ sở hữu chuyển thành ba câu hỏi: làm thế nào, vì sao nhiều người tham gia, còn dễ kiếm tiền không. 00:25–30 là pie chart và tiền; 00:35–45 là cận tay làm móng thật, 00:50 salon, 00:55 salon kèm nét giá giảm. Tư liệu đóng vai trò nhận diện nghề; pie chart mới mang claim số. |
| **01:15–02:10** | 01:15 thấy ảnh đen trắng salon; 01:20–01:55 là tái hiện bằng nhân vật 2D; 02:00–02:10 mở thêm người học. Không gọi các nhân vật vẽ là chân dung hay footage gốc của chương trình đào tạo. |
| **03:12–03:22** | Cầu nối lập luận: giới thiệu người quen chưa đủ nếu không có khách. Điều vừa giải thích sinh ra câu hỏi mới về nhu cầu; không chỉ đọc “phần tiếp theo”. |
| **04:18–04:40** | Lời dùng hai mô hình giá × số khách, rồi giới hạn đó là doanh thu, chưa phải lợi nhuận. Đáng học cách dùng một phép tính để trả câu hỏi giá rẻ; chưa kiểm hình ở cửa sổ này nên không mô tả hình. |
| **07:00–07:15** | Lời báo trước mặt trái của việc vào nghề thuận tiện, rồi tạm đo quy mô. Đây là lời hẹn có trả lại ở 08:39. Nếu áp vào phim ngắn hơn cần giảm nhánh thống kê chen giữa. |
| **08:45–09:25** | Ảnh 08:45 có nhóm thợ; 08:50–55 hiện tiệm và các biểu tượng giá/thời gian/mạng lưới. 09:00 có một tiệm; 09:10–15 có ba; 09:20 xuất hiện các giá 30; 09:25 thấy 30/25/20. Cùng một phố biến đổi để giải thích đối thủ tăng rồi hạ giá. |
| **09:30–09:40** | Chuyển khỏi phố sang từng khoản tiền mặt bằng/điện nước/nhân công, rồi các biểu tượng tổ chức. Hệ quả của giảm giá được nối với chi phí còn phải trả. Lời có câu ngắn “lợi thế này bắt đầu giảm đi” ở khoảng 08:56; phần sau làm rõ vì sao. |
| **10:29–11:12** | Transcript nêu phóng sự điều tra, phản hồi và giới hạn khái quát hóa. Học cách đặt giới hạn sát claim gây tranh cãi, không dồn toàn bộ vào disclaimer đầu; không coi cả hai bên là đã được nghiên cứu này xác minh. |
| **16:40–17:35** | Ảnh đầu cửa sổ là quán cà phê và hai khách, rồi trở lại nhiều tiệm nail; 17:00–05 nhấn người thợ/khách, 17:25–30 là thợ → tiệm → nhà/cửa hàng. Lời kết nối trải nghiệm, lý do quay lại và sự mở rộng từ học nghề tới hệ sinh thái. |

**Bài học chuyển sang Vingroup:** một điều thuận lợi có thể mang nghĩa khác khi điều kiện đổi. Nguồn vốn giúp đầu tư trước, nhưng kỳ hạn và tiền về quyết định sức ép. Cần thể hiện cùng một dự án/hoạt động qua các trạng thái, thay vì nhảy qua nhiều ví dụ giả định. Không suy ra một dự án thật đang trễ tiền nếu chưa có chứng cứ.

**Điểm không nên sao chép:** mở bài có tỷ lệ/market-size nói khá rộng, các thống kê về sở hữu và lao động khác mẫu số; nhiều con số không được nghiên cứu này kiểm lại. Mạch có đoạn dài sang nhiều địa bàn/pháp lý. Phim Vingroup dưới 10 phút cần giữ một câu hỏi và ít số hơn.

## 4. Buffet — câu hỏi của người ăn trở thành bài toán của chủ quán

**Toàn mạch từ transcript:** 00:00–00:41 ký ức ăn uống và nghịch lý khách ăn nhiều/quán vẫn mở; 00:41–02:25 lịch sử và mục tiêu mô hình ban đầu; 02:25–03:27 giá vé/chi phí/lợi nhuận; 03:27–05:03 một người ăn nhiều so với cả tập khách; 05:03–08:41 giới hạn cơ thể, bố trí, nước uống, đĩa, gọi món và đồ thừa; 08:41–10:05 mua hàng và vận hành; 10:05–10:53 tổng hợp công thức; 10:53–13:17 thiếu khách, chi phí cố định và vòng giảm chất lượng; 13:17–cuối giải hook và CTA.

| Mốc cụ thể | Quan sát mới và vai trò |
|---|---|
| **00:00–00:30** | 00:00/05 là nhân vật cân nhắc KFC/buffet; 00:10 chỉ xúc xích; 00:15/20 cho thấy đồ ăn thật, tôm/cua; 00:25 bàn gần trống; 00:30 bàn đầy đồ. Hình theo vật được nhắc, rồi làm rõ nghịch lý một khách ăn nhiều. |
| **00:32–00:41** | Disclaimer ngắn sau khi đã có câu hỏi; ảnh 00:35/40 có mascot/laptop trên nền tối. Không cần thêm một intro thương hiệu dài trước nội dung. |
| **02:25–03:15** | 02:25 còn là quầy thức ăn thật. 02:35 là nhãn tỷ lệ chi phí; 02:40 vé 600K; 02:45 thêm nguyên liệu 200–250K; 02:50 có ghi nguồn The Hustle; 02:55–03:05 lần lượt vé 20 USD, thức ăn 7,4 USD và các chi phí khác; 03:10–15 tổng hợp 20/19/1 và 5%. Không thay ảnh mỗi 2 giây: giữ phép tính và thêm thành phần có lý do. |
| **03:27–03:43** | Lời chủ động gọi lại câu hỏi chưa trả: khách ăn quá mức thì sao? Tỷ lệ trung bình chưa giải được trường hợp cá nhân, vì vậy mới cần phân bố khách. Bài chuyển bằng thiếu hụt của lời giải hiện tại. |
| **04:46–05:02** | Ví dụ 300 khách chia nhóm ăn ít/vừa/nhiều làm cơ chế bù trừ cụ thể. Đây là mô hình trong lời, không phải dữ liệu hoạt động của một nhà hàng được nghiên cứu này xác nhận. |
| **05:50–06:20** | 05:50/55 mascot trước hình giải thích; 06:00/05 salad thật; 06:10 quầy buffet; 06:15/20 cua. Lời đang nói thứ tự món rẻ và món đắt. Hình cho thấy thức ăn; chưa đủ chứng minh nhà hàng trong hình cố tình dùng chính cách bố trí tác giả nói. |
| **06:25–06:45** | 06:25–35 đưa claim ba phần tư khách lấy món đầu tiên lên nền thưa với người cầm đĩa; 06:40 là lon nước; 06:45 là bàn ghế thật. Đổi loại hình khi đổi chức năng: quan sát số → cơ chế tiêu thụ → không gian vận hành. |
| **08:41–08:49** | Lời đánh dấu vừa giải phía tiêu thụ, giờ sang mua và xử lý đồ ăn. Có quan hệ rõ giữa hai nửa mô hình, thay vì một danh sách mẹo rời. |
| **10:53–11:10** | Tác giả tự phản biện mô hình tưởng quá tốt bằng điều kiện đủ khách. Câu hỏi mở đầu được nâng cấp: vấn đề chính không chỉ là sức ăn của một người. |
| **12:55–13:45** | 12:55/13:00 nhân vật ăn, 13:05 mascot lo lắng, 13:10 sơ đồ người/tiền/chất lượng, 13:15 người trong nhà hàng mờ; 13:20–45 quay lại quán và các yếu tố dạ dày/thời gian/đồ ăn/vận hành. Lời callback dùng hình dung “15 cái bàn không có ai ngồi”, rồi chốt cả tiêu thụ lẫn chi phí. |

**Bài học chuyển sang Vingroup:** giữ một phép tính đủ lâu để người xem hiểu điều nó bao gồm. Sau 75,8, câu tiếp cần một phát hiện: đó gồm chi phí phát hành; tiền đã trả lại là dòng khác. Sau dòng kinh doanh dương, câu tiếp là nó đã trừ gì, hình thành từ đâu và tiền tiếp tục đi đâu. Mỗi bước phải thay đổi hiểu biết, không chỉ nhắc “cần đọc kỹ”.

**Điểm không nên sao chép:** tiêu đề tuyệt đối “không bao giờ lời” mạnh hơn chính lời cuối thừa nhận khách cá biệt có thể thắng quán. Lịch sử, dinh dưỡng, tỷ lệ và claim về đồ uống cần kiểm nguồn trước dùng. Vingroup không được đặt tiêu đề kết tội rồi dùng caveat để rút lại. Bình luận/hài trong mẫu là dấu vết câu chữ, chưa phải bằng chứng giọng đọc hay.

## 5. TCG — một vật xuyên qua nhiều tầng giá trị

**Toàn mạch từ transcript:** 00:00–00:47 bìa rẻ/giá cao và câu hỏi sức bền; 00:47–01:42 cách mua/mở/chơi và ngành kinh doanh; 01:42–02:41 sponsor Odoo; 02:41–05:59 động cơ mua; 05:59–09:39 thị trường, phạm vi đo, người mua/phát hành; 09:39–11:50 khan hiếm và chấm điểm; 11:50–13:09 các giao dịch; 13:09–15:30 giả mạo, box break và đầu cơ; 15:30–17:24 phản ví dụ bong bóng/độ bền; 17:24–cuối CTA. Phần sponsor là nhánh quảng cáo, không phải luận cứ tài chính độc lập.

| Mốc cụ thể | Quan sát mới và vai trò |
|---|---|
| **00:00–00:39** | 00:00/05 gợi video hype trước; 00:10 người cầm bài tại cửa hàng; 00:15–25 cận thao tác trên thẻ; 00:30/35 bàn giao dịch/sưu tập. Vật và hành vi hiện rõ trước khi lời giải giá trị trở nên trừu tượng. |
| **00:40–00:55** | Disclaimer có mascot trên nền tối; 00:50 trở lại người và quầy thẻ thật, 00:55 nhãn Trading Card Game. Định nghĩa gắn với bối cảnh sử dụng. |
| **02:41–03:46** | Transcript quay lại lý do muốn mua: cảm giác mở gói, sở hữu, cộng đồng, ký ức. Các động từ/tình huống giải nghĩa thuật ngữ trước khi mở rộng thị trường. Không coi mô tả dopamine là kết luận khoa học đã kiểm ở đây. |
| **06:16–07:24** | Lời phân biệt nhà nghiên cứu tính giấy, số hoặc mua bán lại khác nhau trước khi trình các ước tính. Điểm học: định nghĩa phạm vi trước so sánh con số; không học cách xếp hàng loạt dự báo vào phim dưới 10 phút. |
| **09:35–10:10** | 09:35 hình One Piece, 09:40/45 dây chuyền/thẻ in, 09:50 cận Charizard, 09:55/10:00 máy, 10:05 mặt thẻ và 10:10 máy in. Lời ở 09:39 tổng hợp ai mua/ai bán rồi hỏi “in ra hàng tỷ tấm như thế” thì sao vẫn hiếm. Đây là cầu nối từ quy mô sang cấu trúc cung. |
| **10:15–10:30** | Ảnh sàn/website rao/đấu giá, rồi các thẻ. Các màn hình này cho thấy thị trường/giá hiển thị, không tự xác nhận giá giao dịch hoàn tất hoặc hiệu quả đầu tư. |
| **10:50–11:05** | Giữ một thẻ Charizard ở trung tâm; callout lần lượt góc, cạnh, bề mặt và độ căn giữa. Một vật được soi theo từng tiêu chí, thay vì dựng một slide mới cho mỗi thuật ngữ. |
| **11:10–11:40** | Chuyển sang thẻ trong hộp, mũi tên vùng nhãn; 11:35 hiện 18,3%. Cần thận trọng: hình nhãn/chứng nhận và số lợi nhuận không tự là bằng chứng chung về mọi thẻ. Chưa kiểm độc lập tỷ lệ đó. |
| **16:30–17:00** | Hình xếp hàng thời trang, giá giảm, rồi người chơi bài thật/hội trường/bàn bài. Lời dùng thị trường hype làm phản ví dụ, sau đó phân biệt nhu cầu chơi thực tế với nhu cầu bán lại. Hình tham gia sử dụng hỗ trợ mắt xích phân biệt đó. |
| **17:05–17:25** | Có nhân vật IP, không gian hội chợ và kệ thẻ. Kết luận có điều kiện: thị trường có người dùng thật nhưng giá thứ cấp vẫn có thể giảm. Trả câu hỏi sức bền mà không hứa bảo toàn giá. |

**Bài học chuyển sang Vingroup:** dùng cùng một dòng báo cáo như vật trung tâm: nhãn → đơn vị → cấu phần → phép chia → dòng tiền đối chiếu. Khi nói đến hoạt động, rời bảng sang tư liệu thật; quay lại đúng dòng sau khi người xem hiểu hoạt động ấy. Chuyển chương bằng câu hỏi còn bỏ ngỏ, giống cầu nối quy mô in → độ hiếm, thay vì đọc tiếp một lỗi hiểu báo cáo.

**Điểm không nên sao chép:** sponsor gần một phút và loạt market-size làm chậm trục chính; con số hiệu quả đầu tư/giá cần nguồn gốc. Tài liệu TCG cũ còn dặn gallery 3D và Nhật Phong; đó là preference lịch sử **đã bị chỉ dẫn OVA6 hiện tại thay thế**, không phải kết luận được áp lại lần này.

## 6. Nhịp, hình thật và prose — kết luận xuyên ba mẫu

1. **Không có một tỷ lệ ảnh thật chung đã được đo.** TCG dùng tư liệu rất rõ trong các cửa sổ đã xem; Nail dành cả đoạn giữa cho phố/giá 2D; buffet chuyển qua lại. Không lấy 144 mẫu được chọn có chủ đích để ước lượng phần trăm toàn phim. Điểm ổn định là hình đúng vật, hành động và chức năng của câu.
2. **Một bố cục có thể kéo dài nếu trạng thái thay đổi có ý nghĩa.** Phố Nail tăng tiệm rồi giảm giá ở 09:00–25; phép tính buffet tích lũy 02:35–03:15; thẻ TCG thêm tiêu chí 10:50–11:05. Không suy easing, thời gian từng cut, hay hành động liên tục từ mốc 5 giây. Giữ nền rồi chỉ bob mascot không tương đương các tiến triển này.
3. **Cầu nối tốt nêu phần lời giải còn thiếu.** Mạng truyền nghề chưa tạo khách; biên trung bình chưa giải khách ăn nhiều; in nhiều chưa giải thẻ hiếm. Với Vingroup: đã biết chi phí, nhưng đã trả bao nhiêu? Đã có tiền thuần, nhưng sau đầu tư còn gì? Có thể vay thêm, nhưng nghĩa vụ đến lúc nào?
4. **Prose cụ thể trước thuật ngữ.** Nguồn cho người ta mở gói, cầm đĩa, giảm bảng giá, trả tiền thuê rồi mới nâng lên cơ chế. Phim mới không nên chỉ đọc liên tiếp “không đồng nghĩa”, “không phải”, “cần đọc thêm”. Mỗi caveat cần một bằng chứng hoặc ví dụ làm thay đổi kết luận.
5. **Callback phải có lời giải mới.** Buffet quay từ khách ăn nhiều sang bàn trống; TCG từ giá cao sang nhu cầu sử dụng và rủi ro giá; Nail từ lợi thế giá rẻ sang lý do khách quay lại. Kết Vingroup cần cho thấy chính xác người xem đã hiểu thêm điều gì về 75,8, thay vì nhắc lại đủ ba checklist.

## 7. Áp dụng cụ thể cho bản sửa cùng phim Vingroup

Đây là đề nghị biên tập từ nghiên cứu, không phải script/film đã sửa hay nhận xét đã xem toàn bộ bản bị bác. Cơ sở chẩn đoán là phản hồi người dùng “ít hình thật, prose kém” và bản script đã đọc trong review độc lập trước đó.

- **Đổi cửa vào:** đưa bằng chứng có tên/ngày/đơn vị và một hoạt động thật vào hook, rồi đặt nghịch lý chi phí lớn nhưng báo cáo vẫn ghi lợi nhuận/dòng tiền dương. Không mở bằng đe dọa “sắp hết tiền” rồi dành cả phim đính chính. Không gọi 75 là hóa đơn ngân hàng hiện tại. Câu hỏi có thể là: khoản chi phí này nói gì về cách tập đoàn đầu tư và xoay tiền?
- **Giảm cấu trúc giảng từng lỗi:** gom chuỗi 04–12 cũ thành một cuộc truy số ngắn với hai phát hiện bắt buộc: 75,8 gồm phát hành; 66,8 là tiền lãi trả. Lãi vay riêng 69,9 là cấu phần, không cần trở thành hook phụ. Số chính xác ở ảnh nguồn; lời đọc số tròn có giới hạn rõ.
- **Phần giữa dẫn bằng hoạt động nhìn thấy được:** xây dựng/đầu tư → vận hành/bán/bàn giao → thu/chi → huy động. Tìm ảnh/clip mới đúng đơn vị, địa điểm, thời điểm từ nguồn có quyền dùng; ảnh công trường/nhà máy không tự chứng minh nguồn tiền, tình trạng hoàn thành, lỗ hay chậm thanh toán. Nguồn doanh nghiệp cho biết họ công bố gì, chưa thay thế chứng cứ độc lập cho mọi claim.
- **Chỉ giữ 2–3 cơ chế đồ họa có payoff:** cấu phần chi phí; thác tiền đầu–cuối kỳ; hai lịch thu tiền/trả nợ. Giữ cùng vật thể và cho trạng thái thay đổi theo câu. Nói CFO sau lãi/thuế thì đúng phép nối, không trừ lại; khoản phải trả tăng không được tự biến thành hoạt cảnh nhà cung cấp bị nợ quá hạn.
- **Điểm xoay của bài:** số dư tiền tăng cần đọc cùng tiền đầu tư ra và tài trợ vào. Đó là phát hiện mới thay cho các chương lặp “lợi nhuận không phải tiền”. Không dùng hình vay mới → trả lãi cũ để ám chỉ đã truy được mục đích dòng vốn khi báo cáo chỉ cho tổng dòng.
- **Một ví dụ giả định ngắn là đủ:** mô hình lịch tiền 100/10/120 có nhãn giả định và điều kiện hòa vốn; tránh kể thêm nhiều tiệm/công trình hư cấu. Nghĩa vụ thực tế và các kỳ hạn cần thuyết minh riêng; thiếu dữ liệu thì chốt đúng giới hạn, không hứa đã đánh giá khả năng thanh toán toàn diện.
- **Kết:** callback vào cùng dòng mở bài, nói kết luận mà bằng chứng cho phép, thêm giới hạn kỳ 6T2025/cập nhật 9T2026 vừa đủ rồi CTA nội dung. Không đưa một bảng số mới dày ở giây cuối.
- **Chốt hình theo từng mệnh đề trước sản xuất:** mỗi câu có vật/hành động cần thấy, media đã mở, nguồn/quyền dùng, crop, điều hình chứng minh được và điểm vào/ra theo take. Nếu một đoạn hoạt động thực tế chỉ có mascot/bảng, tìm thêm tư liệu hoặc rút lời. Giữ cú canonical xuyên phim theo chỉ dẫn hiện tại; Lóng không cấp phép dùng mascot của họ, cũng không là lý do tự đổi giọng.

## 8. Prompt vận hành đề nghị — chỉ lưu nghiên cứu, chưa cài vào workflow

```text
Làm lại cùng phim Vingroup dưới 10 phút theo chỉ dẫn OVA6 hiện hành và phản hồi
người dùng về hình thật/prose. Không kế thừa trạng thái “đạt” của bản đã bị bác.
Viết trước một câu hỏi trung tâm, câu trả lời giới hạn và ba phát hiện cần chứng minh.
Dẫn bằng trường hợp/bằng chứng cụ thể; mỗi chương giải một khoảng trống do chương trước để lại.
Đừng xếp một danh sách cảnh báo kế toán thành bài kể. Viết hoạt động, đối tượng,
thay đổi và hệ quả trước; giải thuật ngữ sau. Mỗi ví dụ phải làm một việc riêng.
Giữ đúng kỳ, đơn vị, hợp nhất/riêng, expense/cash và tên cấu phần; kiểm nguồn gốc
trước câu khẳng định. Không dùng số bình quân lịch sử làm hóa đơn hiện tại.
Với từng câu: ghi thứ cần thấy, vai trò hình, nguồn và quyền dùng, crop đã mở,
điều hình không chứng minh được, mốc vào/ra theo take. Tư liệu thật dẫn hoạt động;
2D chỉ giữ khi làm rõ quan hệ, phép tính hoặc thời điểm. Không chép tài sản kênh mẫu.
Làm vài đoạn đại diện mở/giữa/kết và kiểm cả cảnh chuyển động đầy đủ trước xuất dài.
Đọc prose liền mạch để bỏ lặp/thuật ngữ và trả hook trước CTA. Nghe exact take và
kiểm lời–hình thực tế; ASR, hash, contact sheet và decode không chứng minh chất lượng.
Giữ cú/giọng theo chỉ dẫn mới nhất của người dùng. Tách technical QA, editorial review
và user approval. Lưu prompt, chứng cứ, nguồn và bản cũ trong batch riêng.
```

Prompt trên là đề xuất cho người phụ trách tích hợp, không phải thay đổi được thực hiện trong tác vụ nghiên cứu Lóng này. Tất cả bài học về hiệu quả đối với người xem vẫn là giả thuyết biên tập cần kiểm bằng bản dựng và phản hồi thực tế.

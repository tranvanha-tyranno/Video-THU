# Học viện Bò và Gấu — nghiên cứu kênh và ba video

Ngày nghiên cứu: 23/11/2026. Phạm vi: nghiên cứu tham chiếu, không viết lời dẫn/kịch bản Vingroup, không sửa phim, workflow hay AGENTS. Không có cơ sở độc lập cho tuyên bố đã nghiên cứu 12 video; hồ sơ này chỉ phân tích ba video ghi dưới đây.

## 1. Xác minh đúng kênh

- Handle chính thức: https://www.youtube.com/@HocvienBovaGau
- URL theo ID: https://www.youtube.com/channel/UCQ0Rm899RpYkdH3Ssyczt4w
- ID lấy trực tiếp qua yt-dlp trên tab `/videos`: **UCQ0Rm899RpYkdH3Ssyczt4w**. Metadata của cả ba watch URL bên dưới đều trả cùng ID và tên **Học viện Bò và Gấu**. Đây là bằng chứng đối chiếu kênh–video, không chỉ tìm một tên trùng trên mạng.
- Mô tả kênh tự định vị ở kiến thức kinh doanh, tài chính, đầu tư, giải thích dễ hiểu. Các description của ba video có email Team@bovagau.vn, liên kết hệ sinh thái Bò và Gấu và công bố bản quyền của kênh. Không suy diễn đơn vị sở hữu pháp lý từ email hay quảng cáo DNSE.
- Web fetch trang About/channel đôi khi chỉ trả footer; watch pages có lần lỗi/throttled. Tuy nhiên yt-dlp lấy được channel tab, metadata, description và phụ đề từ chính YouTube. `channel.log` lưu kết quả truy xuất trực tiếp. Không dùng social analytics làm căn cứ nhận diện hay số liệu hiện tại. Không công bố số subscriber/view trong báo cáo này.

## 2. Mẫu chọn và độ sâu bằng chứng

| Video — tiêu đề nguyên văn từ metadata tiếng Việt | Ngày upload | Thời lượng | URL |
|---|---|---|---|
| ĐẠI CHIẾN MÌ GÓI - THƯƠNG HIỆU NÀO LÀ SỐ 1???? \| CÂU CHUYỆN KINH DOANH | 13/12/2024 | 627s / 10:27 | https://www.youtube.com/watch?v=onE9lph5pzo |
| MIXUE - CƠN LỐC KEM VÀ TRÀ SỮA GIÁ RẺ CUỐN BAY VÍ TIỀN GIỚI TRẺ \| CÂU CHUYỆN KINH DOANH | 17/01/2025 | 574s / 9:34 | https://www.youtube.com/watch?v=jWzvu5iFUVQ |
| 'GIA VỊ' TUỔI THƠ - NHỮNG THƯƠNG HIỆU IN ĐẬM TRONG KÝ ỨC NGƯỜI VIỆT \| CÂU CHUYỆN KINH DOANH | 27/03/2026 | 672s / 11:12 | https://www.youtube.com/watch?v=-lK9luofdtU |

Lý do chọn: một bài so sánh phân khúc sản phẩm, một bài giải thích mô hình mở rộng bán lẻ, một bài về thương hiệu–thói quen sử dụng. Không đánh đồng video ẩm thực hoài niệm với phân tích tài chính doanh nghiệp.

Đã đọc toàn bộ phụ đề tự động tiếng Việt của ba video, xem thumbnail và 39 thời điểm khung hình khác nhau ở bản nghiên cứu 640×360 (13/video). Có thêm bộ 36 ảnh 256×144 ở cùng 12 mốc đầu, chỉ là bản lấy mẫu ban đầu, không tính thành quan sát độc lập mới. Bản 360p là video-only tải qua yt-dlp; không nghe liên tục, không nghe để đánh giá chất giọng, không khẳng định đã xem trọn chuyển động. Không có chapter tác giả trong metadata; các đoạn bên dưới là **phân đoạn phân tích**, mốc dựa trên cue phụ đề, không phải ranh giới cắt dựng đã xác minh từng frame.

`private-study/<id>/`: metadata `.info.json`, description, thumbnail `.webp`, phụ đề `.vi-orig.json3` và `.vi.json3`, `transcript-timed.json/.txt`, bản video nghiên cứu, ảnh `frames360/`, contact sheet. `sources.json` ghi URL, hash và quan sát. Đây là tài liệu nghiên cứu nội bộ; không dùng lại hình, nhạc, lời thoại, logo hay nhân vật trong phim dự án. Trang nguồn ghi bản quyền/không reup; việc truy cập được không cấp phép tái sử dụng.

## 3. Mì gói: hành trình qua kệ hàng thay cho bài giảng khái niệm

### Hứa hẹn và trả lời

Thumbnail đã xem: chữ lớn màu vàng trên nền cam, nhân vật Bò ở giữa, nhiều gói mì nhận diện được bao quanh. Nó cho người xem biết ngay đây là so sánh một nhóm hàng quen thuộc. Tiêu đề thêm cuộc đua tìm vị trí số một. Description mời đi một vòng siêu thị.

**Khoảng cách cần ghi nhận:** đoạn 09:16–09:25 kết bằng lựa chọn thương hiệu yêu thích/comment, không đưa ra một phép chấm điểm để xác lập duy nhất một thương hiệu số một. Có dùng danh xưng dẫn đầu cho Hảo Hảo ở giữa bài, nhưng không có bảng tiêu chí toàn bài để phân xử lời hứa tiêu đề. Với Vingroup, không học cách giữ kết luận mơ hồ: con số mở đầu phải được phân loại và trả lời trực tiếp trước CTA.

### Các nhịp nội dung, cơ chế và bằng chứng

| Mốc phụ đề gần đúng | Chức năng | Cách ví dụ làm việc |
|---|---|---|
| 00:00–00:33 | Kích hoạt ký ức đói bụng, đồ ăn quen, rồi đặt hành trình siêu thị | Món ăn và tình huống sử dụng xuất hiện trước lịch sử công ty. Khung 00:02 có bát mì và hai gói nhỏ; 00:26 là bumper bỏng ngô chung của kênh. |
| 00:33–01:14 | Nêu tiêu chí rẻ/tiện rồi tự hỏi có phải mọi gói mì đều rẻ | Đặt mì cạnh lựa chọn hàng quán và ngân sách sinh viên, sau đó tạo lý do chuyển sang phân khúc giá. 01:00 có người mua cầm tiền bên gói mì. |
| 01:14–02:49 | Hảo Hảo: tên tuổi, đổi vị và nhiều cách dùng | Một sản phẩm được gắn với úp nước, ăn khô, thêm thực phẩm, dùng gói gia vị. Khung 01:55 đặt sản phẩm và tiền trong cảnh mua bán. Đây là cụ thể hóa lợi ích/habit, không chỉ đọc doanh số. |
| 02:49–04:05 | Miliket: nhận diện và ngữ cảnh tiêu dùng bền | Bao bì hai con tôm và món lẩu giải thích chỗ đứng khác Hảo Hảo. 03:00 có biểu tượng hai tôm cạnh gói giấy; 04:00 có kính lúp phóng bao bì. |
| 04:05–04:54 | Indomie: chuyển sang mì trộn, loại hình dùng khác | Tạo bậc kế tiếp bằng kiểu ăn và giá, không mở một bài lịch sử độc lập. |
| 04:54–06:55 | Omachi: định vị cao hơn và mở rộng sản phẩm | Lấy lo lắng của người mua làm động cơ marketing, rồi kể dòng có thịt, mì Ý và tự sôi. 05:10 có nhân vật mang logo Masan cầm Nam Ngư; 06:30 bối cảnh ăn uống khác. **Các lời nói về sức khỏe là định vị được video thuật lại, không phải kết luận y khoa được nghiên cứu này xác minh.** |
| 06:55–07:14 | Quảng cáo DNSE | Có cầu nối chuyến đi/công tác trong lời thoại; khung 07:10 chuyển sang app/túi tiền. Đây là quảng cáo, không phải cơ chế kinh doanh mì. |
| 07:14–08:51 | Samyang: sản phẩm cực cay thành nội dung thử thách | Đưa mâu thuẫn “khó ăn” sang cơ chế lan truyền/mukbang. Khung 08:10 dùng giao diện YouTube minh họa việc phát tán nội dung. |
| 08:51–09:25 | Quay lại lượng ăn mì và sở thích người xem | Khung 09:15 có số 85 và hậu cảnh món ăn. Số liệu trong phụ đề cần kiểm chứng riêng, đặc biệt cue đơn vị/số lượng có thể bị nhận dạng sai. |
| 09:25–10:15; 10:15–10:27 | Q&A cộng đồng, rồi end card | Kết câu chuyện thương hiệu trước; phần cảm ơn/comment là phần phụ. Khung 10:20 có bốn nút tương tác và hai nhân vật ngồi ghế rạp. |

**Giọng viết quan sát từ văn bản:** người dẫn xưng tôi/chúng mình, gọi người xem bằng cách thân mật, tự ngắt lời để nêu phản biện về giá, dùng đối thoại ngắn giữa các vai để biến định vị sản phẩm thành một quyết định. Độ gần gũi đến từ thao tác và món ăn cụ thể, không chỉ tiếng lóng. Không có bằng chứng nghe để kết luận tông giọng, âm sắc, tốc độ cảm nhận hay diễn xuất.

**Chuyển giao:** chọn một tiêu chí xuyên suốt cho mỗi lượt so sánh. Khi phân biệt chi phí lãi, tiền lãi đã trả, khoản vốn hóa, cùng dùng một trục: khoản đó được ghi ở đâu, phát sinh trong kỳ nào, có phải tiền ra trong kỳ hay không. Không biến ba số thành ba mục từ điển không liên quan.

## 4. Mixue: tăng trưởng → bộ máy → xung đột lợi ích

### Hứa hẹn và trả lời

Thumbnail đã xem: logo Mixue, mặt tiền thật/ảnh cửa hàng làm nền, sản phẩm kem/đồ uống, nhân vật hoạt hình và linh vật thương hiệu. Description đặt ba câu hỏi: vì sao mở rộng, vì sao rẻ, và sự mở rộng có bền không. Caption mở bằng biến tấu bài hát nhận diện thương hiệu (00:01–00:14), sau đó gọi tên chủ đề; nghiên cứu chỉ đọc văn bản, không nghe giai điệu.

Bài giải thích lần lượt nguồn gốc, giá, nhượng quyền, cung ứng, Việt Nam rồi sức ép lên cửa hàng. Đó là lời hứa–trả lời gần với cơ chế kinh doanh nhất trong ba mẫu. Không thể suy từ bố cục tốt sang kết luận các con số/cáo buộc trong video đã đúng.

| Mốc phụ đề gần đúng | Câu hỏi/cơ chế | Bằng chứng quan sát |
|---|---|---|
| 00:00–00:25 | Làm sao người xem nhận ra thương hiệu ngay? | Đọc caption đoạn hát; khung 00:02 có ba linh vật cầm kem; 00:18 bumper bỏng ngô. |
| 00:25–01:54 | Xuất phát nhỏ và thất bại do mùa vụ | Câu chuyện dùng quầy đá bào, thiết bị ít và mùa đông để tạo trở ngại cụ thể. 00:55 thấy tủ lạnh trong phòng; 01:22 cảnh tuyết, nhân vật mặc ấm. Không chỉ phát biểu “khởi nghiệp khó”. |
| 01:54–02:52 | Đối thủ bán đắt, sản phẩm tương tự giá thấp | Đặt cùng một cây kem vào hai mức giá được video nêu; 02:35 nhân vật đứng trước cửa hàng, cầm kem và giơ hai ngón. Giá là chi tiết của câu chuyện lịch sử, không phải báo giá hiện tại. |
| 02:52–04:01 | Nhân bản bằng nhượng quyền | Caption nói hỗ trợ công thức, vận hành, nguyên liệu, marketing; khung 03:13 có bảng nhiều cửa hàng dưới tiêu đề mô hình nhượng quyền. Quy mô được chuyển thành thứ nhìn thấy được. |
| 04:01–04:59 | Bộ máy nào giữ giá thấp? | Đi từ R&D → sản xuất nội bộ → kho/hậu cần → mua nguyên liệu. 04:10 có sản phẩm tại bối cảnh trung tâm; 04:40 hình cân so sánh Mixue/đối thủ với tiền. Con số chi phí thấp hơn mà video nêu chưa được kiểm chứng doanh nghiệp. |
| 04:59–06:27 | Dịch mô hình vào thị trường Việt Nam | So lựa chọn giá, cây kem và sản phẩm cụ thể; thêm nhận diện/bài hát/đồ lưu niệm. Khung 05:25 có cốc đồ uống và ký hiệu mức giá đối chiếu. |
| 06:27–06:46 | Quảng cáo DNSE | Tách khỏi luận cứ kinh doanh; không học CTA đầu tư cho phim dự án. |
| 06:46–08:18 | Tăng cửa hàng có thể tạo khó khăn cho người vận hành? | Caption chuyển từ số điểm bán sang các cửa hàng cùng thương hiệu cạnh tranh, rồi giá bán giảm khác nhịp chi phí đầu vào. 07:23 có linh vật, túi tiền và nhiều mặt tiền; 07:56 bụi che cửa hàng. Bản thân khung bụi không chứng minh một cơ sở thật đóng cửa. |
| 08:18–08:28 | Callback về nguồn vốn nhỏ và tác động tới ví tiền | Kết nối điểm khởi đầu với mô hình hiện tại. 08:25 ba nhân vật/cửa hàng trở lại làm hình tổng kết. |
| 08:28–09:22; 09:22–09:34 | Q&A rồi cảm ơn/end card | Tại 09:26 quan sát end card chung. |

**Điểm quan trọng về bằng chứng:** các cue 07:02, 07:17–07:55 có lời bình mạnh về nguồn thu, cách đối xử với bên nhận quyền và chênh lệch tỷ lệ giảm giá. Đây chỉ là **nội dung kênh nói**, không phải kết quả fact-check của hồ sơ này. Không chuyển cách quy kết động cơ đó sang Vingroup; không dùng nó chứng minh mô hình tập đoàn có vấn đề tương tự.

**Giọng viết:** động từ cụ thể và quan hệ nguyên nhân–hệ quả tạo tiến triển; một trở ngại xuất hiện rồi một quyết định giải quyết nó, trước khi quy mô mới sinh ra giới hạn mới. Nhân vật thứ hai đóng vai thắc mắc/phản bác ngắn. Có cường điệu và đánh giá chủ quan; với đề tài tài chính cần giữ cấu trúc hỏi–giải thích, giảm từ kết tội và dự đoán chắc chắn.

**Chuyển giao:** lấy chu kỳ vốn làm đối tượng phát triển, từ tài sản/dự án cần vốn đến thời điểm ghi chi phí và trả tiền; sau đó mới hỏi điều gì chưa thể kết luận. Có thể đối chiếu hai bảng của cùng tập đoàn, thay vì dựng “bên tốt/bên xấu”. Đây là gợi ý phương pháp, không phải kịch bản hay kết luận mới về Vingroup.

## 5. Gia vị tuổi thơ: thương hiệu bám vào công việc trong căn bếp

### Hứa hẹn và trả lời

Thumbnail đã xem: tiêu đề đỏ/vàng, Hảo Hảo, Ông Thọ và chai gia vị cùng nhân vật Bò/Gấu trong căn bếp. Hứa hẹn ký ức sản phẩm quen thuộc, không hứa phân tích báo cáo tài chính. Cuối caption 10:40–10:55 quay lại nhiều sản phẩm tạo cảm giác bữa ăn gia đình, rồi 10:55–11:03 mời bổ sung sản phẩm còn thiếu. Callback đáp ứng đúng chủ đề hoài niệm hơn một danh sách thị phần thuần túy.

| Mốc phụ đề gần đúng | Vai trò | Chi tiết và ý nghĩa |
|---|---|---|
| 00:01–00:31 | Mở cảnh trở về căn bếp sau khi chơi | Tình huống đời sống và câu hỏi trí nhớ tới trước tên thương hiệu. 00:02 có nhân vật tựa lan can; 00:23 là khung bumper đang chuyển, không phải một cảnh bếp hoàn chỉnh. |
| 00:31–02:38 | Ông Thọ: đồ vật, cách dùng, biến thể | Caption mô tả đục lon, pha, chấm bánh mì, tái dùng vỏ hộp. 00:55 là lon đỏ; 01:50 nhân vật cạnh gạo, dụng cụ đong; 02:35 có bao bì dạng tuýp thật được cắt ghép. Công dụng làm thương hiệu dễ nhớ. |
| 02:38–03:47 | Hảo Hảo: trữ trong nhà và bữa ăn nhanh | Chuyển bằng động tác sang gói mì, rồi các cách sử dụng. 03:00 nhân vật cầm tô có nguyên liệu rõ. Phụ đề có giới thiệu chéo video; con số view tự nhắc không được dùng như kiểm định chất lượng. |
| 03:47–04:31 | Quảng cáo DNSE | 04:00 có điện thoại DNSE, tiền và ký hiệu lợi ích; gắn nhãn quảng cáo, không tính là bằng chứng sản phẩm gia vị. |
| 04:31–05:50 | Nam Ngư/Chin-su nước mắm: giảm công pha chế | Câu chuyện xoay quanh công việc nấu bữa cơm và khẩu vị được video mô tả. 05:00 nhân vật logo Masan soi bằng ống nhòm trước chai nước mắm. Không suy từ minh họa sang chứng minh thị phần. |
| 05:50–06:47 | Tương ớt: mở thêm dịp dùng | Caption chuyển từ phở/đồ nướng sang món chiên, pizza, đồ ăn vặt; 06:10 có chai đỏ và nhiều món ăn. Ý chính là mở số tình huống sử dụng, không chỉ thêm tên SKU. |
| 06:47–08:55 | Ajinomoto: bài toán vị ngon và thời gian nấu | Caption kể khám phá vị và ứng dụng vào nồi canh. 07:30 có người thử canh trong không gian bếp. Đối thoại lịch sử là tái hiện của kênh, không được coi là biên bản hội thoại thật; nhận xét sức khỏe cuối đoạn không được hồ sơ này xác minh. |
| 08:55–10:40 | Maggi: đính chính xuất xứ rồi nối nhu cầu người lao động | Trước hết sửa một nhầm lẫn do nhân vật nêu, sau đó giải thích nhu cầu dinh dưỡng/tiết kiệm thời gian và thói quen ăn. 09:25 có hình người đeo kính cạnh minh họa cơ thể; chỉ ghi nhận sự có mặt của hình, không xác thực chân dung hay lịch sử bằng ảnh hoạt hình. |
| 10:40–11:03; 11:05 | Kết vòng căn bếp, mời bổ sung, end card | 10:45 quay lại kệ cùng nhiều sản phẩm; 11:05 end card ghế rạp giống hai video kia. |

**Giọng viết:** ví dụ thường là một chuỗi thao tác có vật thể: cầm lon → mở → đổ → ăn → tái dùng. Dẫn dắt bằng nhu cầu và sự nhận ra của người xem, không bắt đầu mọi đoạn bằng định nghĩa. Câu chuyện nối sản phẩm qua nơi sử dụng chung; hạn chế là nếu mục tiêu là tài chính doanh nghiệp, kiểu liệt kê nhiều sản phẩm có thể kéo bài ra xa câu hỏi trung tâm.

**Chuyển giao:** giữ một không gian/đối tượng xuyên suốt và dùng thao tác nhìn thấy được để giải thích. Với Vingroup, ảnh thật dự án, nhà máy, sản phẩm hoặc trang báo cáo phải gắn đúng danh từ và hành động trong phần giải thích; đồ họa dùng cho phần không thể thấy trực tiếp như ghi nhận và luồng tiền. Việc tăng ảnh thật là đáp ứng phản hồi hiện tại của người dùng, **không phải kết luận kênh này làm phim chủ yếu bằng ảnh thật**.

## 6. Tổng hợp: nguyên tắc có thể chuyển, bề mặt phải bỏ lại

| Nguyên tắc có bằng chứng | Vận dụng riêng cho Vingroup | Không mang theo |
|---|---|---|
| Bắt đầu từ một vật/việc người xem biết: bát mì, cây kem, căn bếp | Bắt đầu từ câu hỏi cụ thể quanh con số, cho thấy đúng dòng báo cáo và kỳ lịch sử; tránh mở bằng một đoạn khái niệm dài | Câu mở nguyên văn, bài hát, logo, linh vật của kênh |
| So sánh theo một trục dễ theo: giá, cách dùng, mô hình nhân bản | Dùng cùng một hệ quy chiếu khi so chi phí ghi nhận, tiền trả và khoản vốn hóa | Nhiều phép ví von đổi liên tục, khiến người xem quên khoản nào đang được nói |
| Thao tác/đồ vật minh họa làm công việc giải thích | Để hình tài liệu/ảnh thật thể hiện đối tượng, dùng sơ đồ cho sự dịch chuyển hoặc phân loại; mỗi hình có nhiệm vụ | Cảnh chung chung đẹp nhưng không cho biết đang giải thích dòng nào |
| Có phản biện rồi giải quyết: mì có phải đều rẻ, mở nhiều cửa hàng có lợi cho ai | Cho người xem thấy vì sao hai số khác nhau trước khi kết luận; phân biệt dữ kiện, suy luận và điều chưa biết | Nhân vật giả đóng vai lãnh đạo thật, gán động cơ hay câu nói không có nguồn |
| Mixue có phần giới hạn sau tăng trưởng; hai bài kia quay về nơi bắt đầu | Giải quyết nhãn số lịch sử, phạm vi tập đoàn, và giới hạn so sánh trước khi callback con số mở đầu | Giật gân về phá sản, dùng tăng nợ hay lãi lớn như bằng chứng tự đủ cho một cáo buộc |
| Kết nội dung trước phần Q&A/CTA | Kết thúc bằng một kết luận tài chính kiểm chứng được; CTA học tiếp/đọc nguồn là tùy chọn sau đó | Quảng cáo chứng khoán, mã giới thiệu, thương hiệu tài trợ, nhạc/giọng kênh |

### Các yêu cầu biên tập rút ra, chưa phải bản dựng

1. Mỗi phần phải giải quyết một câu hỏi mới về cùng vấn đề, không diễn đạt lại một nhận định bằng nhiều ẩn dụ.
2. Mỗi ví dụ phải có vật thể, hành động và hệ quả. Những lời chung như “áp lực”, “đòn bẩy”, “hệ sinh thái” cần được nối với dữ kiện hay thao tác cụ thể.
3. Việc dùng phản biện ngắn có ích cho phân biệt chi phí với tiền trả; phản biện phải được trả lời ngay bằng bằng chứng, không tạo một cuộc tranh cãi giả để gây kịch tính.
4. Không học danh xưng xếp hạng, số liệu hay giai thoại doanh nghiệp như sự thật mặc định. Các video là đối tượng nghiên cứu cách truyền đạt, không thay nguồn sơ cấp tài chính.
5. Không suy diễn tần suất cắt, tốc độ chuyển động, chất giọng, cách mix hay hiệu quả giữ chân từ 39 ảnh và phụ đề. Chưa có continuous AV review, nghe đánh giá, đo cut list, retention analytics hoặc A/B test thumbnail.

## 7. Giới hạn kỹ thuật và cách đọc hồ sơ

- yt-dlp 2026.10.26, Python toàn cục; không dùng tài khoản/cookies. Có cảnh báo thiếu JS runtime/impersonation; metadata vẫn lấy được. Thử tải progressive `worst[ext=mp4]` thất bại vì không có format phù hợp; retry video-only thành công. Bản 360p tải thành công với FFmpeg local; cảnh báo thiếu ffprobe được giữ trong log. Các ảnh thực tế giải mã 640×360 được kiểm tra.
- Caption là **automatic**, manual subtitles rỗng. `vi-orig` giữ nguyên lỗi ASR, gồm lỗi tên thương hiệu, số, câu đùa và nhãn âm nhạc; transcript chuẩn hóa chỉ nối segment, không sửa lời hay đồng bộ lại âm vị. Mốc là thời gian caption do YouTube cung cấp, không phải xác minh chính xác từng âm tiết/cut.
- Video tải chỉ phục vụ study; không phát lại âm thanh để nghe. Phân tích giọng ở đây là **giọng văn từ chữ**, không mô tả âm sắc người kể. Ảnh rời không chứng minh lip-sync, easing, chuyển động hay độ khớp chính xác ở mọi câu.
- Khung được chọn chủ đích ở đầu, giữa, cuối và các cơ chế chính; không suy tỷ lệ ảnh thật/hoạt hình của toàn kênh. Bằng chứng mẫu cho thấy 2D outlined/cartoon + bao bì/logo/cut-out, cùng không gian và đồ vật cụ thể; không chứng minh cần sao chép mascot để làm nội dung dễ hiểu.
- Hash và inventory ở `sources.json` cho phép kiểm tra tài liệu đã dùng. Nội dung và số liệu kinh tế của kênh chưa được fact-check trong nhiệm vụ này. Không tuyên bố học/training model, đã nghiên cứu 12 video, hoặc đã sửa được phim Vingroup.

# OVA6: cách phối hợp cảnh thật và mô phỏng

Ngày nghiên cứu lại: 24/11/2026. Nguồn là đúng MP4 người dùng cung cấp, đã đối chiếu SHA256 với bản lưu. Đây là phân tích và quy tắc dựng, không phải huấn luyện trọng số mô hình.

## Kết luận chi phối bản sửa

Mẫu dùng cảnh thật để người xem nhận ra nghề, thao tác và bối cảnh; dùng thế giới 2D, sơ đồ và số liệu để giải thích quan hệ không nhìn thấy trong cảnh thật. Sau giải thích, phim thường trở về hoạt động hoặc không gian đã được giới thiệu. Không có căn cứ đặt tỷ lệ bắt buộc 50/50 hay ưu tiên 90% nền ảnh. Ảnh phủ toàn khung kèm chữ không tự trở thành một cảnh kết hợp có ý nghĩa.

Bản Vingroup r03 bị phản hồi như slide. Hướng r04 dùng quá nhiều nền ảnh và bố cục chữ lặp lại cũng bị người dùng bác bỏ trước khi xuất bản hoàn chỉnh. Cả hai được giữ làm lịch sử, không phải chuẩn chất lượng.

## Đã kiểm tra gì

- Giải mã và đo thay đổi trên toàn bộ 16.513 khung ở 30fps, dài 550,433 giây. Số này là kiểm tra bằng máy, không có nghĩa đã quan sát bằng mắt từng khung.
- Quan sát lại 19 contact sheet lấy mẫu mỗi giây, phủ toàn bộ 550 giây; chia thành 80 trạng thái tạo hình/bố cục liên tục. Mốc của bảng này gần đúng theo giây, không phải EDL chính xác tới khung.
- Trích thêm 1.064 khung ở bước 8 khung, tương đương 3,75Hz, trong 10 cửa sổ: mở đầu, mạng người quen, chuyển sang cú dẫn, ví dụ giá, hệ sinh thái, cạnh tranh, chi phí/thời gian, kiều hối, Covid và callback. Các sheet dày được dùng để kiểm tra thứ tự và quá trình thay đổi, không coi việc trích file là đã xem toàn bộ file.
- 64 ứng viên chuyển cảnh được phát hiện bằng sai khác ảnh và histogram, kèm strip trước/sau. Chúng là ứng viên tự động, chưa phải 64 điểm cắt đã duyệt bằng mắt.
- Đối chiếu lời từ transcript đã lưu với diễn biến hình. Không tuyên bố đã nghe liên tục âm thanh, biết chính xác phần mềm tác giả dùng, font gốc, lớp project gốc hay đường easing gốc.

Mở `index.html` qua máy chủ cục bộ để nhảy tới từng trạng thái trên video gốc. `SCENE-BY-SCENE.md` liệt kê toàn bộ 80 trạng thái. File JSON giữ đo đạc và giới hạn riêng.

## Các đoạn phải học đúng cơ chế

| Mốc gần đúng | Hình đầu → biến đổi → hình sau | Chức năng biên tập | Chuyển thành cách dựng Vingroup |
| --- | --- | --- | --- |
| 01:07–01:23 | Ba nghề thêm lần lượt → làm nail thật → lớp dạy nghề 2D | Đặt lựa chọn, cho thấy hoạt động, rồi giải thích cách học | Tài sản thật → mô hình tiền/nhận diện nghĩa vụ; không dùng tài sản làm nền cho mọi câu |
| 02:04–02:17 | Một người → ba người và nhánh nối → hàng người bên dưới | Quan hệ phát triển trong cùng sơ đồ; các tác nhân cũ được giữ | Một dự án neo cố định; khách, nhà cung cấp, bên cho vay được thêm khi lời cần |
| 02:33–02:44 | Tay làm nail đang chuyển động → cùng clip bị làm mờ, cú rõ ở trước → chuyển ý | Cú đặt câu hỏi mà không xóa bối cảnh vừa nói | Cú nhỏ xuyên suốt; khi cần hỏi thì phóng lớn trước bối cảnh còn diễn ra |
| 02:57–03:31 | Khu mua sắm thật → cú hỏi → hai clip cơm → tính giá×khách → làm nail → lịch trước/sau | Bằng chứng hoạt động và mô hình tính thay nhau phục vụ từng câu | Xem báo cáo thật → thao tác tính → mô phỏng lịch ghi nhận/trả tiền → trở lại dòng báo cáo |
| 03:56–04:11 | Cửa hàng giữ giữa; trường, nhà phân phối, báo, môi giới được nối thêm | Cho thấy hệ sinh thái quanh cùng một chủ thể | Không nhảy sang nhiều bảng vô danh; giữ một công trình và các quan hệ đang giải thích |
| 05:38–06:06 | Cùng phố thêm tiệm → đối chiếu tiệm/khách → quay lại phố đổi biển giá | Kết quả được thể hiện bằng thay đổi của chính vật đã thấy | Tiền ứng trước đến, công trình vẫn dở, lịch bàn giao và hóa đơn vẫn còn |
| 06:06–06:27 | Tiền thuê/điện/đồ nghề/lương thêm dần → bàn tay+giờ → đồ thị đi xuống | Tách doanh thu, chi phí và giới hạn công suất | Phân biệt chi phí ghi nhận, dòng tiền thật, nghĩa vụ; không cho giấy phải trả biến thành tiền |
| 07:25–07:44 | Biển đóng cửa thật → phố 2D cũ đổi đóng cửa/cho thuê → bộ móng và đồng hồ | Thay điều kiện trên không gian quen, rồi cho thấy phương án thay thế | Giữ cùng lịch dự án: ngày thu tiền lùi, hạn nợ đứng yên; dùng dự phòng/thu xếp vốn để nối khoảng lệch |
| 08:19–09:10 | Ba câu hỏi thêm lần lượt → luận điểm → quay về trại mở đầu → CTA | Câu hỏi có thời gian đọc, kết thúc trả lời mở đầu | Kết quay lại hai lịch từ hook; đủ câu cuối, không chèn thêm luận điểm |

## Tạo hình và lớp hình

Quan sát được: người đầu lớn, thân đơn giản, đường viền tối rõ, mảng màu phẳng; cửa hàng có mái, cửa kính, bảng hiệu và vỉa hè làm neo. Động tác thường là đổi pose/biểu cảm, thêm vật/quan hệ, thay trạng thái biển hiệu; không phải mọi nhân vật đều đi lại hoặc lip-sync. Nền kem có texture nhẹ cho diễn giải, nền xanh lưới cho số, không gian đêm cho người dẫn. Có cả cảnh giữ hình để đọc; không thể kết luận mẫu lúc nào cũng chuyển động dày.

Áp dụng bằng SVG/Remotion là lựa chọn triển khai ở repo này, không phải phát hiện phần mềm gốc. Thiết kế mới dùng nét tối khoảng 7–9px ở 1920px, hình học bo gọn, 3 tầng xa/gần/vật thao tác, chữ Việt đủ lớn. Những thông số đó là thông số thiết kế bản sửa, không giả là đo chính xác của mẫu. Vẽ tài sản gốc cho chủ đề mới; không cắt lấy nhân vật, cửa hàng, logo hoặc cảnh của mẫu để đưa vào phim mới.

Lớp sản xuất: môi trường → tác nhân → vật/hóa đơn/lịch → đường dẫn có hướng → trạng thái sau → chú thích cần thiết → Cú Đèn → phụ đề. Mỗi lớp chỉ thêm khi lời dẫn cần nó. Không phủ đồng thời hai bản cùng dòng báo cáo hoặc cả tiêu đề, đoạn văn, số lớn và nguồn ở cùng trọng tâm.

## Chuyển động: đo được và tự chọn

Trong cửa sổ mạng người quen, phép fit màu theo ROI cố định ước lượng bước từ alpha >0,05 tới >0,95:

- Người gốc: khung 3725→3736, khoảng 0,37s.
- Nhánh tiếp: khung 3835→3843, khoảng 0,27s.

Đây là ước lượng chuyển mức ảnh, chịu ảnh hưởng nén và nền; không xác nhận keyframe hay easing gốc. Các đối tượng gần như đứng vị trí trong lúc hiện, không có căn cứ thêm spring/bounce lớn. Nhánh người và đường nối có đoạn xuất hiện theo nhóm; không ép mọi sơ đồ thành công thức node→line→node giống nhau.

Thông số triển khai được chọn: hiện 8–12 khung; chuyển vật có mục đích 18–30 khung; giữ kết quả đủ hết mệnh đề; hard cut hoặc dissolve ngắn khi chuyển vai trò. Chỉ đổi camera khi cần nhìn phần khác của thế giới. Không rung, bob, hạt, overshoot hoặc zoom liên tục để che cảnh thiếu diễn biến.

Một scene phải ghi rõ `trước / hành động / sau / câu thoại kích hoạt`. Ví dụ tiền ứng trước: khách chuyển khoản → số dư mô hình tăng; công trình chưa xong → nghĩa vụ giao nhà giữ nguyên; hóa đơn đến hạn → nghĩa vụ trả còn. Không chỉ cho tiêu đề bay vào rồi giữ 15 giây.

## Các lỗi mẫu không được sao chép

Khoảng 03:18, chữ phép tính một suất 35.000đ nhưng hình tiền nhìn thấy 20.000+10.000đ; không dùng hình minh họa để hợp thức hóa số sai. Khoảng 07:11, hướng mũi tên hai đầu địa lý cần kiểm lại trước khi học mô hình kiều hối. Cảnh in báo chỉ minh họa hoạt động in, không phải tài liệu xác nhận kết luận điều tra. Cảnh gốm nhìn như ảnh/khung giữ; không ghi thành footage chuyển động đã xác minh.

## Ràng buộc cho lần sửa hiện tại

Giữ đúng take OVA6, mix, phụ đề và thời lượng Vingroup 440,2s; không tạo TTS mới. Cú Đèn do người dùng cung cấp phải hiện xuyên suốt, khác tần suất cú của mẫu. Không logo/wordmark trong output; không xóa watermark người sáng tạo để tái sử dụng. Hình bối cảnh Vingroup đã xác minh khác footage kho minh họa, và cả hai khác nguồn số liệu báo cáo.

Thực hiện trước ba cảnh trọn vẹn đại diện: lệch ghi nhận/thanh toán, ứng trước/nghĩa vụ, thu chậm/hạn nợ. Kiểm tra khung trước–giữa–sau và đủ diễn biến theo câu, rồi mới nhân cách dựng sang toàn phim. Việc xuất MP4, số lượng ảnh, đo motion hoặc đọc được phụ đề không tự xác nhận chất lượng hay người dùng chấp nhận.

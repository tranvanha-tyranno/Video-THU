# Kiểm tra ba cảnh — 24/11/2026

Trạng thái: bản kiểm chứng sau nghiên cứu, chưa phải bản đầy đủ hoặc người dùng duyệt. File hiện tại và checksum ở `main-verification.json`.

## Quan sát và sửa thực tế

1. Stills đầu phát hiện stroke từ nhóm SVG áp lên chữ, khiến nhãn khó đọc. Đã cho text không nhận stroke; kiểm lại khung xuất.
2. Path giàn giáo có một tọa độ thiếu lệnhline, tạo đường dài ngoài cảnh. Đã sửa thành các đoạnLrõ ràng, rút chiều cao cần cẩu khỏi subtitle/heading.
3. Cảnh ứng trước bị chồng nhãn số dư với tên tài khoản. Đã dùng một nhãn thay trạng thái; mũi chuyển tiền bắt đầu gần tay người mua. Cảnh bàn giao thật nằm riêng phía phải, không đè lịch bàn giao hoặc hóa đơn.
4. Cảnh ghi nhận có hai câu trạng thái fade chồng nhau và đụng tên bên cho vay. Đã thay thành một câu đổi tức thời ở dòng riêng; còn hai tác nhân được gọi tên. Cuối đoạn trở về hai dòng báo cáo gốc đúng lời yêu cầu đối chiếu, không tự dựng phép hòa giải số liệu chưa biết.
5. Cảnh công trường lúc đầu bị trộn cả footage và giàn giáo vẽ nên rối. Đã cho footage hiện rõ2,5s, rồi hard cut sang cùng mô hình thời điểm; bỏ lớp hình chồng. Khi ngày thu tiền trượt, hạn nợ giữ nguyên. Dòng tiền dự phòng có đích là nghĩa vụ đến hạn; nhãn phương án được chuyển khỏi hộp tiền.
6. Ảnh Times City trở lại ở câu tài sản lớn, bên cạnh hai lịch còn giữ; không ngụ ý ảnh cho biết số dư hay lịch trả nợ thực.

Phạm vi quan sát: đã xem stills theo7mốc mỗi cảnh và một still vuông; xem các sheet motion xuất từ các vòngMP4, gồm01/03/05/08/11/14ở vòng trước sửa công trường. Với MP4cuối đã quan sát lại02/06/10/11/14/15: ghi chi phí, tiền ứng trước, cuối nghĩa vụ, footage→mô hình, dự phòng và ảnh thật cuối đoạn. Những sheet khác được trích nhưng không ghi thành đã xem. Không tuyên bố phát/nghe liên tục toàn bộAV. Ảnh phụ đề/dòng báo cáo nhỏ vẫn cần người xem mở kích thước thực; bản vuông chưa giao master.

## Kiểm tra bằng máy đã chạy

- TypeScriptstrict/noUnusedLocals: đạt sau mã sửa cuối.
- MP4cuối giải mã đủ1391khung,1920×1080/30fps,46,3667s.
- WAVnguồn và bản dùng trongrenderer cùng SHA256 `bfab8519334721372fc3084fd0b11689b06e1216b6b96ffc8abc96b2bb1a3dc8`. Ba khoảng437/476/478khung giữ đúng vị trí nguồn; không TTS/timestretch mới.
- Tương quanPCMdecodedAAC với ba khoảng nguồn:0,99257. Đây là kiểm nhận dạng/timing sau nén, không phải đánh giá chất giọng bằng nghe.
- Vùng trong mascot được so trên mọi khung: sai khácRGBtrung bình tối đa1,28mức/255, hỗ trợ việc cú giữ liên tục. Phép đo này không phát hiện logo và không chứng minh chất lượng mỹ thuật.
- JavaScript của hai viewer: kiểm cú pháp đạt; tài liệu và JSON trảHTTP200 trên máy chủ3120.

Nguồn thật: bốn clip hữu hạn và một ảnh đã crop trongmanifestr04; mọi clip kho được ghi minh họa, không gán giao dịch/cơ sở Vingroup. Không thấy logo trong các khung đã xem; không gọi kiểm pixel mascot là một chứng nhận tự động toàn bộ logo. Nguyên tắc không logo vẫn là yêu cầu bắt buộc của bản dựng.

Mã và bài học đã lưu trongsrc/operatingprompt/AGENTS; các bản lỗi trước sửa được giữ. Không dùng việc ghi tài liệu hoặc đo khung làm bằng chứng đã huấn luyện mô hình hay người dùng chấp nhận hướng mới.

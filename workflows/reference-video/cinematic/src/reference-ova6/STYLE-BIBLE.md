# OVA-6 — chuẩn tham chiếu bắt buộc từ 23/11/2026

**Cập nhật24/11/2026:** đọc [HYBRID-PRODUCTION.md](HYBRID-PRODUCTION.md) và `docs/video-references/2026-11-24-ova6-motion/TECHNICAL-PLAYBOOK.md` trước khi dựng. Nghiên cứu bổ sung phủ80trạng thái, đo16513khung và trích1064khung dày ở10cửa sổ. Không áp quota90%ảnh của r04; hướng đó đã bị bác trước khi hoàn tất. Cần cảnh thật và mô phỏng nối đúng cơ chế, cùng điểm neo; chi tiết đo được khác thông số tự chọn.

Người dùng trực tiếp chọn file **VIDEO ĐÚNG Ý NHẤT - 47-OVA-6 - Vì sao một nửa thợ nail ở Mỹ là người Việt？ (16x9).mp4** làm hướng làm video từ nay. Đây là ưu tiên mới so với những hướng cũ mâu thuẫn. Học cách kể, hình và diễn đạt; làm nội dung mới, không tự tái sử dụng watermark OVA hay câu giới thiệu thương hiệu trong mẫu.

## Bằng chứng và phạm vi

- Nguồn giữ nguyên tại `docs/video-references/2026-11-23-ova6-nail/source/reference.mp4`; checksum ở `source/receipt.json`.
- 1920×1080, 30 fps; thời lượng metadata 550,433 giây, 16.513 khung hình metadata.
- Đã kiểm tra trực quan 19 contact sheet chứa 550 ảnh mẫu 1 Hz từ đầu đến cuối. Đây là xem ảnh theo thời gian, **không phải xem/nghe liên tục toàn bộ phim**.
- OpenCV đo thay đổi hình ở 4 Hz: 73 ứng viên cắt, khoảng cách trung vị 5,625 giây, trung bình 7,438 giây. Không biến số này thành 73 shot đã xác minh: chữ hiện, cảnh tối, chuyển mờ và đồ vật chuyển động đều ảnh hưởng thuật toán.
- Toàn bộ mix được đo: **−14,62 LUFS integrated; −1,25 dBTP; LRA 2,40 LU**. Đây là mix của phim mẫu, không phải loudness riêng lời dẫn.
- Transcript là ASR, không phải văn bản gốc. Không lấy lỗi ASR làm cách phát âm chuẩn. Nội dung lịch sử/số liệu trong phim chưa được xác minh độc lập.

## Cấu trúc kể chuyện đã quan sát

| Mốc xấp xỉ | Vai trò | Cách làm có thể áp dụng |
|---|---|---|
| 0–3s | Cú giới thiệu, bầu trời đêm | Nhân vật dẫn chuyện ngắn, nhận diện rõ; không sao chép tên kênh |
| 3–12s | California 1975, nhóm phụ nữ tại trại | Mở bằng người + nơi + thời điểm + hành vi gây tò mò |
| 12–25s | Tỷ lệ gần một nửa; footage làm móng | Đưa kết quả lớn đối chiếu với khởi đầu nhỏ |
| 25–32s | Hai câu hỏi: vì sao và hôm nay còn dễ kiếm tiền? | Một câu hỏi nguồn gốc và một câu hỏi liên quan hiện tại |
| 32–44s | Sổ tay cú, phạm vi nguồn/sai số | Lời hứa nội dung rồi caveat ngắn phù hợp chủ đề |
| 44–108s | Tippi Hedren → người dạy → học/giấy phép/việc làm → 20/20/20 | Kể một chuỗi nhân quả cụ thể; payoff là ba kết quả nhìn thấy |
| 108–164s | Dễ vào nghề → giới thiệu người quen → vốn xã hội | Từ trường hợp nhỏ rút ra cơ chế; sơ đồ mạng phải phát triển theo lời |
| 164–221s | Dịch vụ xa xỉ thành nhỏ/nhanh/rẻ; ví dụ cơm; khách quay lại | Giải thích bằng tình huống quen thuộc, phép tính và trước/sau |
| 221–277s | Hệ sinh thái đào tạo, hàng, báo, sang tiệm; ví dụ làng nghề | Cho thấy quan hệ giữa các thành phần thay vì liệt kê tên ngành |
| 277–331s | Tỷ lệ, quy mô, khác biệt thống kê, cơ cấu lao động, thu nhập thấp | Trả lời “lớn cỡ nào”, sau đó chỉ ra giới hạn của con số |
| 331–387s | Dễ vào → nhiều tiệm → giành khách → giảm giá → chi phí còn nguyên | Đảo chiều chính lợi thế ban đầu thành áp lực; cùng một phố để so sánh |
| 387–413s | Tranh luận báo chí và điều tra; cân hai phía | Tránh kết luận một chiều từ một nguồn; hình minh họa không là chứng cứ |
| 413–445s | Gia đình, tiền luân chuyển, gửi về quê, bàn tay lao động | Đưa quy mô kinh tế về con người; nối lại hình ảnh móng tay |
| 445–483s | Đóng cửa 2020 → sản phẩm thay thế → cạnh tranh bằng trải nghiệm | Thay đổi điều kiện và phản ứng kinh doanh; không chỉ “khó khăn” chung chung |
| 483–524s | Liên hệ quán ở Việt Nam; ba câu hỏi trước khi mở | Biến phân tích thành công cụ tự xét, mỗi câu có lý do |
| 524–539s | Nghề bền; trở lại 20 người ở trại | Khép vòng hook bằng ý nghĩa đã được chứng minh qua câu chuyện |
| 539–550s | Đăng ký và mời kể trải nghiệm | CTA nội dung/cộng đồng, không lời mời mua hàng |

## Ngôn ngữ hình ảnh

**Mô hình:** mixed media, chủ đạo vector/cut-out 2D phẳng nét đậm, xen footage thật và infographics. Không có bằng chứng đây là phong cách 3D/PBR chủ đạo. Không áp baseline gallery 3D cũ lên mẫu này.

**Ba không gian:** (1) đêm xanh và phố/silhouette, trăng, sao cho cú dẫn chuyện; (2) nền kem nhẹ cho quan hệ, lời giải và so sánh; (3) nền xanh lưới ô cho tỷ lệ, quy mô, cơ chế và kết luận. Màu nhấn vàng ấm, cảnh báo hồng/đỏ, đối chiếu xanh nhạt. Mã màu chính xác đo trong `palette.json`; không gọi màu ước lượng là màu gốc thiết kế.

**Nhân vật:** đầu lớn, thân nhỏ, mắt đơn giản, viền sẫm, trang phục nhận diện. Các nhân vật là minh họa, không phải chân dung thật của nhân vật lịch sử. Cú mắt/miệng/cánh đổi trạng thái để đặt câu hỏi, nhấn “nhưng”, bình luận và hạ nhịp. Glow đèn vàng là điểm nhấn quanh cú; không phủ bloom lên mọi vật.

**Chữ:** tiêu đề chữ đậm tròn, thường viết hoa, đặt phía trên; vàng trên nền tối, sẫm trên nền kem; viền/bóng vừa đủ tách nền. Font chính xác chưa xác định. Dòng chú thích nhỏ màu trắng trên thanh tối sát dưới là đặc điểm quan sát được của mẫu, không phải bằng chứng người dùng đã yêu cầu mọi phim phải có phụ đề. Nếu dùng, phải tăng khả năng đọc so với những dòng rất nhỏ trong mẫu.

**Bố cục:** một ý chính mỗi cảnh, chừa vùng trống để đồ vật/số liệu xuất hiện. Ví dụ mạng người 124–137s, hệ sinh thái 237–251s, 20/20/20 ở 102–105s. Không lấp đầy khung chỉ để trông “nhiều thông tin”.

**Dựng và chuyển động:** có cảnh giữ bố cục khá lâu trong mẫu; không được tự suy ra phải cắt liên tục mỗi 1–2 giây. Dữ kiện/đối tượng xuất hiện ở câu tương ứng, chữ mở dần, mũi tên nối, phố thêm cửa hiệu, bảng giá thay đổi. Cú thường phủ trước nền được làm mờ để chuyển từ thông tin sang bình luận, ví dụ 157–164, 184–188, 319–325, 478–483s. Có fade ngắn nhưng các mốc 1 Hz không đủ xác nhận easing hay độ dài chuyển cảnh chính xác.

**Footage:** cảnh thao tác móng, mua sắm, món ăn, thủ công, đếm tiền, phố và biển đóng cửa. Phải chọn theo chủ thể/hành động thực thấy, không chỉ tag. Mẫu dùng footage máy bay hiện đại ở đoạn 1975: chỉ học chức năng minh họa, không coi là tư liệu đúng thời kỳ. Sơ đồ kiều hối khoảng 431–437s có hướng mũi tên cần kiểm tra lại với câu “gửi về”; không kế thừa lỗi hình chỉ vì thích phong cách.

## Quy tắc chuyển thành video mới

1. Viết câu hỏi trung tâm và đáp án, trường hợp mở, cơ chế, phản biện/giới hạn, ứng dụng và callback trước khi dựng.
2. Giữ cùng người/cửa tiệm/vật thể qua các biến đổi có liên hệ; đối tượng thay đổi vì điều vừa được kể.
3. Mỗi clause có chủ thể–hành động–đối tượng–trạng thái nhìn thấy; số liệu phải có nguồn, kỳ, đơn vị và phạm vi phù hợp.
4. Dùng ảnh/footage khi cần hành động thực hoặc bối cảnh; dùng 2D khi cần quan hệ, quy trình, dòng tiền và phép tính. Không ép tỷ lệ media theo cảm tính.
5. Cú chuẩn do người dùng cung cấp: `../assets/mascot-owl/mascot-owl-expression-sheet.png`. **Video hiện tại phải có cú từ đầu đến cuối**, kể cả cảnh footage và chuyển cảnh; dùng lớp xuyên suốt ngoài các sequence. Không nhận nhầm OVA watermark là tài sản thương hiệu cần sao chép.
6. Giọng mục tiêu mới là chất giọng trong mẫu này theo yêu cầu trực tiếp, ưu tiên hơn việc tự dùng lại Nhật Phong/Alloy. Đọc `VOICE-DIRECTION.md`; chưa có clone được kiểm chứng thì ghi rõ trạng thái, không gắn nhãn đã giống.
7. Kiểm tra cả một cảnh đang chạy: câu chuyện phải tiến triển ngoài động tác entrance/bobbing. Phong cách tham chiếu không xóa những phàn nàn cũ về ý nghèo hoặc hình sai lời.
8. Lưu bằng chứng, bản cũ và phản hồi; nghiên cứu/tạo preset không phải huấn luyện trọng số hay bảo đảm người dùng sẽ duyệt sản phẩm mới.

## Cách kiểm tra trước khi xuất dài

- Chọn ba cảnh đầu/giữa/cuối, so sánh song song với đúng nhóm cảnh mẫu: nét, màu, chữ, mật độ, nhân quả và hành vi cú.
- Kiểm tra ở tốc độ thật, với lời dẫn đã chốt; không dùng contact sheet để tuyên bố chuyển động/giọng đã đạt.
- So sánh giọng bằng cùng một câu mới, bên cạnh mẫu nguồn; kiểm tra nhịp, ngắt câu, nhấn, phát âm và mức lẫn nhạc riêng với độ giống màu giọng.
- Giữ nguyên tài sản và nguồn tham chiếu, không tái sử dụng nguyên soundtrack/footage của mẫu trong phim mới khi chưa có căn cứ sử dụng.

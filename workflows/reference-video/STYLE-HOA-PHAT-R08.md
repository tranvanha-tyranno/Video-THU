# Sự thật ẩn giấu: mẫu dựng Hòa Phát r08

Người dùng chọn ngày 25/11/2026 làm phong cách mặc định cho các tập tiếp theo. Mẫu để xem: [toàn tập 09:45](../../videos/2026-11-25-hoa-phat/r08-mo-kenh/Hoa-Phat-mo-kenh.mp4) và [riêng phần mở 21 giây](../../videos/2026-11-25-hoa-phat/r08-mo-kenh/Mo-dau-Su-that-an-giau.mp4).

## Mở kênh rồi mở chuyện

**Chỉ dẫn mới nhất, áp dụng cho mọi video:** Khung đầu phải giữ hai dòng chữ in hoa sáng vàng “SỰ THẬT” / “ẨN GIẤU” đúng [ảnh mẫu gốc](../../videos/2026-11-25-hoa-phat/r09-ova/opening-source.png), không tự dàn chữ thay. Giữ bảng treo, phố đêm, Cú Đèn lớn phía trái và logo OVA gốc phía phải. Dùng logo OVA xuyên tập, không thêm logo khác. Cho Cú Đèn đủ lớn và rõ khi xem trên điện thoại, nhưng không che ô số hoặc thao tác. Yêu cầu này thay quy tắc cũ cấm mọi logo.

Viết như nói với một người: vào thẳng tình huống, hỏi điều chưa rõ, trả lời bằng vật hoặc phép tính. Biến đổi độ dài câu, kết câu dứt ý; không lặp “nhé” hoặc thay bằng một từ đệm khác. Giữ giọng riêng OVA6. Khi lời chuyển từ kho sang giá vốn hoặc lịch giao, đổi sang hành động và bối cảnh tương ứng. Không giữ một toàn cảnh xe tải, chỉ thay tiêu đề.

- Khoảng 7 giây đầu: phố đêm xanh navy, ánh đèn vàng ấm, Cú Đèn xuất hiện cùng nhạc hiệu ngắn. Dùng giọng OVA6, xưng mình–bạn. Lời dẫn mẫu: “Sự thật ẩn giấu. Mình là Cú Đèn. Ở đây, mình cùng bạn lần theo những con số để hiểu chuyện tiền bạc hằng ngày.” Không để tên kênh đứng một mình, không chào lại giữa tập.
- Ngay sau đó, đưa ra một câu hỏi cụ thể. Trong tập mẫu, tờ tin hiện kỳ lợi nhuận 9 tháng rồi mới soi sang kỳ giá cổ phiếu 3 tháng; cuộn thép dẫn người xem vào dây chuyền thật. Ở tập mới, chọn vật, dữ kiện và hành động riêng. Mượn cách nối ý chứ không sao chép cảnh thép hoặc ép mọi đoạn mở dài đúng 21 giây.
- Mẫu triển khai: [cảnh Remotion](cinematic/src/hpg-complete/channel-open.tsx), [lời đọc](../../videos/2026-11-25-hoa-phat/r08-mo-kenh/rewrite.json), [mốc giọng và hiệu ứng](../../videos/2026-11-25-hoa-phat/r08-mo-kenh/qa/new-audio-cues.json).

## Dựng toàn tập

- Với mỗi cảnh quay thật, ghi trong phân cảnh: câu thoại kích hoạt, hành động thật, mô phỏng đặt ở đâu và điều gì thay đổi. Hai lớp phải xuất hiện cùng lúc. Ví dụ: khi cuộn thép thật được đặt xuống kho, một ô kệ minh họa ở khoảng trống nhận thêm một cuộn; ô “đã giao” vẫn trống. Chọn ví dụ mới theo chủ đề, không biến số minh họa thành số liệu của doanh nghiệp.
- Trên MP4 cuối, xem từng đoạn ghép ở cỡ điện thoại: còn nhận ra chủ thể thật, nhìn được sự thay đổi của mô phỏng, không che tay, máy, sản phẩm, logo OVA hoặc dữ liệu. Không dùng mô phỏng toàn màn hình để che footage rồi vẫn tính đoạn đó vào 20%.

- Xuất cả tập ngang 1920×1080, 30 fps, dưới 10 phút; phụ đề SRT rời. Bản cắt mở đầu chỉ để xem nhanh, không thay bản đầy đủ.
- Dành đúng 20% tổng số khung hình cho **video quay thật có hành động**. Chọn thời lượng toàn tập có số khung chia hết cho 5. Khi gọi tên doanh nghiệp, phải xác minh đúng doanh nghiệp, địa điểm nếu nêu và thao tác đang nói. Không tính ảnh, trang báo cáo, hoạt hình hay ảnh tĩnh được pan/zoom; không dùng cảnh không liên quan cho đủ tỷ lệ.
- Phần còn lại dùng thế giới thu nhỏ OVA để giải thích: nhân vật làm gì, vật thay đổi thế nào, kết quả ra sao. Giữ Cú Đèn theo mạch kể; đổi dáng và chiếu đèn đúng ý. Một nhịp một điểm nhìn, chữ ít, máy ổn định; lời nói về câu chuyện chứ không bình luận về bức ảnh. Giữ các quy tắc hiện hành về bằng chứng số liệu, âm thanh và không logo.
- Trước khi giao: đối chiếu từng đoạn quay với nguồn và câu thoại, đếm khung trên timeline cuối, kiểm mối nối hoạt hình sang cảnh thật và âm lượng trên MP4. Mẫu Hòa Phát là 3.510/17.550 khung = 01:57/09:45; đây là ví dụ, không phải thời lượng phải lặp lại. [Biên bản kiểm bản mẫu](../../videos/2026-11-25-hoa-phat/r08-mo-kenh/qa/verified.json).

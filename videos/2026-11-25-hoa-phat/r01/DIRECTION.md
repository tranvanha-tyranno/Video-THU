# Hòa Phát lãi gấp đôi, vì sao HPG giảm trong ba tháng?

Bản xem thử cục bộ. 1920 × 1080, 30 fps, 3.364 khung. Không phải nhận định về phiên 25/11. Không dự báo giá hoặc đưa khuyến nghị giao dịch.

## Bằng chứng

- [Hòa Phát, Tổng quan kinh doanh quý III/2026](https://file.hoaphat.com.vn/hoaphat-com-vn/2026/11/bcq3-2026-vn-3.pdf), trang PDF 3: hàng LNST, tỷ VNĐ, 9M-26 là 23.746, 9M-25 là 11.627. Cả tập đoàn, không phải riêng cổ đông công ty mẹ. Tỷ lệ tăng xấp xỉ 104%. Ảnh cảng dùng ảnh nhúng nguyên tỷ lệ của trang bìa, không khẳng định tàu chở một loại hàng cụ thể.
- [Hòa Phát, cùng kỳ 2021](https://www.hoaphat.com.vn/tin-tuc/hoa-phat-lot-top-5-cong-ty-niem-yet-dan-dau-ve-doanh-thu-loi-nhuan.html): 27.100 tỷ đồng LNST. Phản ví dụ cho chữ “kỷ lục”; không suy ra năm nào là đỉnh tuyệt đối.
- [ACBS, Cập nhật HPG, ngày in trên tài liệu 10/11/2026](https://acbs.com.vn/acbsmedia/2026/11/HPG_Cap-nhat-09112026-1.pdf), trang 1: hàng Tuyệt đối, 3T −5,8%, 1T +6,0%. Dùng số do báo cáo công bố, không tự tính chuỗi giá, không tính lại đến ngày dựng, không trình bày như tổng lợi suất. Không dùng mục Tương đối. Ngày tên tệp không phải ngày in báo cáo. Tăng dự báo LNST nhưng mục tiêu cuối 2027 thấp hơn mục tiêu 2026 vì tăng lãi suất chiết khấu. Đây không phải bằng chứng nhân quả của giao dịch đã qua.
- Mô hình giả định: 10 − 8 = 2; 10 − 9 = 1 đồng lãi gộp. Không nhầm ví dụ lãi gộp với LNST tập đoàn. Hiện giá sau một năm: 110/1,1 = 100; 110/1,2 ≈ 91,67. Không phải mô hình định giá thật của HPG.

## Phân cảnh

Đồng hồ chính và từng câu kích hoạt: timeline.json. Mỗi mục có tư thế và thời điểm tính từ đầu toàn tập; điểm neo chung dưới trái. cues.json ghi tiếng, câu, frame, biên độ và thời lượng. Lời gốc và lời phiên âm nằm ở hai tệp riêng, SRT theo thời lượng từng take.

| Beat | Hình trước → hành động → kết quả |
|---|---|
| hook, host | Ảnh cảng thật từ bìa báo cáo → câu hỏi đổi từ tăng lãi sang giá ba tháng → Cú Đèn giới thiệu. |
| profit, base | Giữ đủ trang 3 → khoanh đúng ô 9M-26 → chuyển sang ô cùng kỳ 9M-25. |
| three, one | Bảng ACBS đủ trang → ô ba tháng âm → ô một tháng dương trên cùng hàng; dải phóng đọc kèm toàn trang. |
| read | Tay lật và xem giấy tờ. Footage nghề nghiệp chung; không phải nhân viên, khách hàng hoặc tài liệu Hòa Phát. |
| sale, cost | Hai người, một bàn giao thép → lăn cuộn sang người nhận → chi phí tăng, phần lãi trên mười đồng co từ hai ô còn một. |
| discount, rate | Khoản nhận 110 đồng đứng nguyên ở mốc sau một năm → trở về hôm nay với hai mức yêu cầu → hiện giá giảm. |
| analyst | Quay về đúng báo cáo, phân biệt hai năm mục tiêu. |
| end, bye | Trở về cảng; câu hỏi về lô hàng kế tiếp và lời kết. |

## Tư liệu và kiểm tra

- Bản gốc hai PDF trong research/. Dẫn nguồn là để kiểm chứng; chưa xác lập quyền xuất bản lại trang báo cáo và ảnh cảng. Chỉ dùng ở bản duyệt cục bộ. Bản hiển thị xử lý riêng vùng nhận diện, giữ nguyên PDF gốc. Tọa độ trong hpg_assets.py và hpg-entry.tsx.
- Footage giấy tờ từ thư viện dự án: Pexels 7646681, bản document-closeup-7646681-12s.mp4; mô tả và đối chiếu trong batch Vingroup r02/assets. [Nguồn clip](https://www.pexels.com/video/7646681/) · [giấy phép nguồn](https://www.pexels.com/license/). Không thu âm tại xưởng; nhạc và hiệu ứng được tạo riêng bằng mã. Giọng OVA6 tạo cục bộ. Không sử dụng nhạc có thương hiệu.
- Đã render 14 khung đại diện 1080p, ghép qa/overview.jpg để rà bố cục; có ba đoạn thử có hình và tiếng trong qa/. Đã sửa phân biệt chỉ tiêu, kỳ định giá, quan hệ tay-vật và bổ sung phóng hàng số. Chưa nghe/xem liên tục toàn tập, chưa đo loudness trên MP4 master vì chưa tạo master. Không xem qua kỹ thuật là người dùng duyệt thẩm mỹ.
- Studio: entry workflows/reference-video/cinematic/src/hpg-entry.tsx, composition HoaPhat. Từ thư mục cinematic chạy node scripts/check-hpg.mjs để tái tạo public tối thiểu và các mẫu QA. Bản Studio dùng public/ của batch. Không đăng hoặc gửi media ra nền tảng ngoài.

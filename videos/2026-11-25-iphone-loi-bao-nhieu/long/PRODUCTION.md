# iPhone 30 triệu, Apple lời bao nhiêu?

Bản dựng đầy đủ theo thời lượng người dùng yêu cầu. 8 phút 50 giây, 30 cảnh, 1920×1080 30 fps. Dùng mở đầu Hòa Phát, logo OVA xuyên tập, giọng OVA6 và tạo hình Cú Đèn từ dự án. Trình tự đi từ hóa đơn đến giá vốn, báo cáo, kênh bán và chi phí chung. Mốc kể bám các đoạn giọng đọc ở tốc độ gốc.

## Căn cứ và phép tính

- Giá 30 triệu là giả định. Apple Việt Nam niêm yết giá đã gồm thuế GTGT. Dùng thuế suất 8% theo ví dụ giá niêm yết iPhone 18 Pro trên Apple Store Việt Nam lúc đối chiếu. Giá trước thuế khoảng 27.777.778 đồng và phần thuế khoảng 2.222.222 đồng. [Trợ giúp thanh toán Apple Việt Nam](https://www.apple.com/vn/shop/help/payments) · [Ví dụ một cấu hình iPhone bán tại Việt Nam](https://www.apple.com/vn/shop/buy-iphone/iphone-18-pro/m%C3%A0n-h%C3%ACnh-6%2C3-inch-256gb-b%E1%BA%A1c)
- Trang 2 của [Apple Form 10-K FY2026](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm) ghi khoảng 60% tổng doanh thu thuần của Apple đến từ kênh gián tiếp trên toàn cầu. Trang 26 ghi doanh thu thuần iPhone 254.098 triệu USD. Trang 27 ghi biên lãi gộp Products 39,3%, Services 76,2% và tổng chi phí hoạt động 75.539 triệu USD. Trang 38 mô tả phần cứng, phần mềm đi kèm được giao khi bán và việc ghi dần phần phân bổ cho một số dịch vụ đi kèm. Các đoạn bằng chứng dùng bản PDF được lưu kèm theo.
- 30.000.000 ÷ 1,08 × 39,3% ≈ 10.916.667 đồng lãi gộp trong phép tính minh họa. Giá vốn tương ứng khoảng 16.861.111 đồng. Số 30% và 45% trong hai phép thử độ nhạy do nhóm dựng chọn. Các ví dụ tại quầy, lô hàng và khoản giảm giá là tình huống giả định. Biên lãi riêng của iPhone và mức Apple ghi nhận theo từng giao dịch cần thêm dữ liệu.
- Hình tại quầy thanh toán, kho và bàn kỹ thuật ghi các thao tác thực của những nguồn minh họa. Địa điểm, hợp đồng và giá của các hoạt động đó chưa được xác nhận là của Apple. Đối chiếu vai trò, mã nguồn clip, tác giả và quyền trong `shot-plan.json` và `media/media.json`.

## Dựng lại

- `script.json` chứa lời gốc, lời phiên âm và định hướng bối cảnh. Tạo giọng bằng Python trong môi trường VieNeu của repo, gọi `voice.py`. Có thể chia giọng theo shard.
- Chạy `shot-plan.py`, rồi `prepare.py media audio`. Timeline lưu số khung, đoạn giọng, pose và các cửa sổ chèn hình. Tệp hiệu ứng `qa/audio-cues.json` lưu thời điểm, hành động, độ lớn và nguồn âm thanh.
- Từ gốc repo chạy `node workflows/reference-video/cinematic/scripts/render-iphone-long.mjs`. Có thể kèm mã cảnh hoặc `--proof` để kiểm khung trước khi dựng. Chạy tiếp `finish.py` để nối hình, ghép tiếng và lập biên bản.
- Hình Remotion nằm ở `workflows/reference-video/cinematic/src/iphone-long.tsx`. Tài liệu đọc số nằm ở `iphone-long-evidence.tsx`. Mỗi đoạn quay có đồ họa phản hồi theo mốc thao tác và bảng nguồn đính kèm.

